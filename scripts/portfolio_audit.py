#!/usr/bin/env python3
"""Static audit for the Abdullah portfolio repository.

Standard-library only. This tool checks source files and local asset references.
It does not replace browser, Lighthouse, axe-core, visual, or real-network tests.
"""
from __future__ import annotations

import argparse
import html
from html.parser import HTMLParser
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit


RESOURCE_LINK_RELS = {
    "stylesheet", "preload", "modulepreload", "icon", "apple-touch-icon",
    "manifest", "mask-icon", "prefetch", "preconnect", "dns-prefetch",
}
RESOURCE_TAGS = {
    "script": ("src",),
    "img": ("src", "srcset"),
    "source": ("src", "srcset"),
    "video": ("src", "poster"),
    "audio": ("src",),
    "track": ("src",),
    "iframe": ("src",),
    "object": ("data",),
    "embed": ("src",),
}
SKIP_SCHEMES = {"data", "blob", "mailto", "tel", "javascript"}
ALLOWED_HOST_SUFFIXES = (
    ".supabase.co",
    ".vercel.app",
    ".vercel-insights.com",
    ".vercel.com",
)
ALLOWED_EXACT_HOSTS = {"vercel.com", "supabase.co"}
LIVE_PROJECT_HOSTS = {
    "nexora-luxury.vercel.app",
    "al-azher-it-hub.vercel.app",
    "abdullah-portfolio-redesign.vercel.app",
}
GOOGLE_FONT_RE = re.compile(r"(?:fonts\.googleapis\.com|fonts\.gstatic\.com)", re.I)
GPA_RE = re.compile(r"\bGPA\b|grade\s+point\s+average|المعدل\s+التراكمي", re.I)
EMOJI_RE = re.compile(
    "[\U0001F1E6-\U0001F1FF\U0001F300-\U0001FAFF]"
)
CSS_URL_RE = re.compile(r"""url\(\s*(['"]?)(.*?)\1\s*\)""", re.I | re.S)
BROWSER_ADDRESS_RE = re.compile(
    r"""<[^>]*class\s*=\s*['"][^'"]*\bbrowser-address\b[^'"]*['"][^>]*>"""
    r"(.*?)</[^>]+>",
    re.I | re.S,
)
HOST_LABEL_RE = re.compile(r"^(?:[a-z0-9-]+\.)+[a-z]{2,63}$", re.I)


@dataclass
class Finding:
    level: str
    code: str
    message: str
    location: str | None = None


class AuditParser(HTMLParser):
    """Collect semantic controls, IDs, local references, and remote resources."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.label_for: set[str] = set()
        self.controls: list[dict[str, Any]] = []
        self.active_controls: list[dict[str, Any]] = []
        self.local_refs: list[tuple[str, str, bool]] = []
        self.remote_resources: list[tuple[str, str]] = []
        self.image_alt_errors: list[str] = []
        self.browser_addresses: list[dict[str, str]] = []
        self._active_address: dict[str, str] | None = None

    @staticmethod
    def _attrs(attrs: list[tuple[str, str | None]]) -> dict[str, str]:
        return {key.lower(): (value or "") for key, value in attrs}

    def _add_ref(self, raw: str, location: str, is_image: bool = False) -> None:
        value = html.unescape(raw).strip()
        if not value or value.startswith("#"):
            return
        parts = urlsplit(value)
        if parts.scheme.lower() in SKIP_SCHEMES:
            return
        if parts.scheme.lower() in {"http", "https"}:
            host = (parts.hostname or "").lower()
            if host:
                self.remote_resources.append((host, location))
            return
        if parts.scheme:
            return
        self.local_refs.append((parts.path, location, is_image))

    def _add_srcset(self, raw: str, location: str) -> None:
        for candidate in raw.split(","):
            item = candidate.strip().split()
            if item:
                self._add_ref(item[0], location)

    def handle_starttag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        attrs = self._attrs(attrs_list)
        location = f"<{tag}>"
        if attrs.get("id"):
            self.ids.append(attrs["id"])

        if tag == "label" and attrs.get("for"):
            self.label_for.add(attrs["for"])

        if tag == "img" and "alt" not in attrs:
            self.image_alt_errors.append(location)

        if tag in {"a", "button", "select", "textarea"} or attrs.get("role") in {
            "button", "link", "checkbox", "switch"
        }:
            control = {
                "tag": tag,
                "attrs": attrs,
                "text": [],
                "location": location,
            }
            self.active_controls.append(control)

        if tag == "input":
            self.controls.append({
                "tag": tag,
                "attrs": attrs,
                "text": [],
                "location": location,
            })

        if tag == "img":
            alt = attrs.get("alt", "").strip()
            if alt:
                for control in self.active_controls:
                    control["text"].append(alt)

        if tag in RESOURCE_TAGS:
            for attribute in RESOURCE_TAGS[tag]:
                raw = attrs.get(attribute, "")
                if not raw:
                    continue
                if attribute == "srcset":
                    self._add_srcset(raw, location)
                else:
                    self._add_ref(raw, location, is_image=(tag == "img"))

        if tag == "link":
            rels = set(attrs.get("rel", "").lower().split())
            if rels & RESOURCE_LINK_RELS and attrs.get("href"):
                self._add_ref(attrs["href"], "<link rel=resource>")

        if tag == "a" and attrs.get("href"):
            href = attrs["href"].strip()
            parts = urlsplit(href)
            if not parts.scheme and not href.startswith("#") and parts.path:
                # Check local navigation targets as well as local downloads.
                self._add_ref(href, "<a href>")

        if "browser-address" in attrs.get("class", "").split():
            self._active_address = {"text": ""}
            self.browser_addresses.append(self._active_address)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data: str) -> None:
        for control in self.active_controls:
            control["text"].append(data)
        if self._active_address is not None:
            self._active_address["text"] += data

    def handle_endtag(self, tag: str) -> None:
        for index in range(len(self.active_controls) - 1, -1, -1):
            if self.active_controls[index]["tag"] == tag:
                control = self.active_controls.pop(index)
                self.controls.append(control)
                break
        if tag == "span" and self._active_address is not None:
            self._active_address = None


class PortfolioAudit:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.findings: list[Finding] = []
        self.metrics: dict[str, Any] = {
            "overflowX": "NOT_RUN",
            "unnamed": 0,
            "brokenImgs": 0,
            "brokenLocalRefs": 0,
            "duplicateIds": 0,
            "imageCount": 0,
            "externalResourceOrigins": [],
        }

    def add(self, level: str, code: str, message: str, location: str | None = None) -> None:
        self.findings.append(Finding(level, code, message, location))

    def resolve_local(self, raw_path: str, source_file: Path) -> Path | None:
        path_text = unquote(raw_path.strip())
        if not path_text:
            return None
        path = Path(path_text)
        if path.is_absolute():
            candidate = self.root / path_text.lstrip("/\\")
        else:
            candidate = source_file.parent / path
        try:
            resolved = candidate.resolve()
            resolved.relative_to(self.root)
        except (OSError, ValueError):
            return None
        return resolved

    def check_local_ref(self, raw_path: str, source_file: Path, location: str, is_image: bool = False) -> None:
        parts = urlsplit(raw_path)
        if parts.scheme.lower() in SKIP_SCHEMES or parts.scheme or not parts.path:
            return
        # Vercel serverless routes are implemented as api/<route>.js files,
        # while their public URL intentionally omits the .js extension.
        normalized_path = parts.path.lstrip("/")
        if normalized_path.startswith("api/"):
            route_path = normalized_path[len("api/"):]
            function_file = self.root / "api" / (route_path + ".js")
            if function_file.is_file():
                return

        target = self.resolve_local(parts.path, source_file)
        if target is None or not (target.is_file() or target.is_dir()):
            code = "BROKEN_IMAGE" if is_image else "BROKEN_LOCAL_REF"
            self.add("FAIL", code, f"Local reference does not resolve: {raw_path}", location)
            self.metrics["brokenImgs" if is_image else "brokenLocalRefs"] += 1
            return
        if target.is_file() and target.stat().st_size == 0:
            self.add("FAIL", "EMPTY_ASSET", f"Referenced file is zero bytes: {raw_path}", location)
            if is_image:
                self.metrics["brokenImgs"] += 1

    def is_allowed_host(self, host: str) -> bool:
        host = host.lower().rstrip(".")
        return host in ALLOWED_EXACT_HOSTS or any(host.endswith(suffix) for suffix in ALLOWED_HOST_SUFFIXES)

    def audit_html(self, html_path: Path) -> tuple[str, AuditParser] | None:
        if not html_path.is_file():
            self.add("FAIL", "MISSING_HTML", "Required index.html was not found.", str(html_path))
            return None
        content = html_path.read_text(encoding="utf-8", errors="replace")
        parser = AuditParser()
        try:
            parser.feed(content)
            parser.close()
        except Exception as exc:  # HTMLParser is permissive; report parser errors rather than hiding them.
            self.add("FAIL", "HTML_PARSE", f"Could not parse index.html: {exc}", "index.html")

        self.metrics["imageCount"] = len(re.findall(r"<img\b", content, re.I))

        for location in parser.image_alt_errors:
            self.add("FAIL", "IMAGE_ALT_MISSING", "Image element has no alt attribute.", location)

        id_counts = Counter(parser.ids)
        duplicate_ids = sorted(identifier for identifier, count in id_counts.items() if count > 1)
        self.metrics["duplicateIds"] = len(duplicate_ids)
        for identifier in duplicate_ids:
            self.add("FAIL", "DUPLICATE_ID", f"Duplicate id attribute: {identifier}", "index.html")

        for control in parser.controls:
            tag = control["tag"]
            attrs = control["attrs"]
            if tag == "input" and attrs.get("type", "").lower() == "hidden":
                continue
            text_value = " ".join(control["text"]).strip() if tag in {"a", "button"} else ""
            has_name = bool(
                text_value
                or attrs.get("aria-label", "").strip()
                or attrs.get("aria-labelledby", "").strip()
                or attrs.get("title", "").strip()
            )
            if tag == "input":
                input_type = attrs.get("type", "text").lower()
                if input_type in {"submit", "button", "reset", "image"} and attrs.get("value", "").strip():
                    has_name = True
                if attrs.get("id") in parser.label_for:
                    has_name = True
            elif tag in {"select", "textarea"} and attrs.get("id") in parser.label_for:
                has_name = True
            if not has_name:
                self.metrics["unnamed"] += 1
                self.add("FAIL", "UNNAMED_CONTROL", f"Interactive {tag} has no accessible name.", control["location"])

        for raw_path, location, is_image in parser.local_refs:
            self.check_local_ref(raw_path, html_path, location, is_image)

        external_hosts = sorted({host for host, _ in parser.remote_resources})
        self.metrics["externalResourceOrigins"] = external_hosts
        for host, location in parser.remote_resources:
            if not self.is_allowed_host(host):
                self.add("FAIL", "EXTERNAL_RESOURCE", f"Unapproved external resource origin: {host}", location)

        for match in BROWSER_ADDRESS_RE.finditer(content):
            label = html.unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip()
            if not label:
                continue
            host = re.sub(r"^https?://", "", label.lower()).split("/", 1)[0].split(":", 1)[0].rstrip(".")
            # Neutral text such as "Project preview" is valid; hostname-like labels must be allowlisted.
            if HOST_LABEL_RE.fullmatch(host) and host not in LIVE_PROJECT_HOSTS:
                self.add("FAIL", "UNAPPROVED_PROJECT_HOST_LABEL", f"Project browser label is not an approved live domain: {label}", "index.html")

        if EMOJI_RE.search(content):
            count = len(EMOJI_RE.findall(content))
            self.add("FAIL", "EMOJI_IN_HTML", f"Found {count} emoji/symbol pictographs in index.html.", "index.html")

        if "2027" not in content:
            self.add("FAIL", "GRADUATION_YEAR_MISSING", "Expected graduation year 2027 was not found in index.html.", "index.html")

        script_path = self.root / "script.js"
        script_text = script_path.read_text(encoding="utf-8", errors="replace") if script_path.is_file() else ""
        if GPA_RE.search(content) or GPA_RE.search(script_text):
            self.add("FAIL", "UNSUPPORTED_GPA_TEXT", "A GPA label/value is present in public HTML or its main translations.", "index.html / script.js")

        return content, parser

    def audit_css(self, css_path: Path) -> None:
        if not css_path.is_file():
            self.add("FAIL", "MISSING_CSS", "Required styles.css was not found.", str(css_path))
            return
        content = css_path.read_text(encoding="utf-8", errors="replace")
        for match in CSS_URL_RE.finditer(content):
            raw_url = match.group(2).strip()
            if not raw_url or raw_url.startswith("#"):
                continue
            parts = urlsplit(raw_url)
            if parts.scheme.lower() in SKIP_SCHEMES:
                continue
            if parts.scheme.lower() in {"http", "https"}:
                host = (parts.hostname or "").lower()
                if host and not self.is_allowed_host(host):
                    self.add("FAIL", "EXTERNAL_CSS_RESOURCE", f"Unapproved external CSS resource origin: {host}", "styles.css")
            elif not parts.scheme:
                self.check_local_ref(raw_url, css_path, "styles.css url()")

    def audit_literal_assets(self) -> None:
        """Check quoted asset paths used by JavaScript, the service worker, and the manifest."""
        asset_pattern = re.compile(r"""["']((?:\./)?assets/[^"']+)["']""")
        image_suffixes = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif"}
        for name in ("script.js", "sw.js", "manifest.webmanifest"):
            source = self.root / name
            if not source.is_file():
                continue
            source_text = source.read_text(encoding="utf-8", errors="replace")
            seen: set[str] = set()
            for match in asset_pattern.finditer(source_text):
                asset = match.group(1)
                if asset in seen:
                    continue
                seen.add(asset)
                suffix = Path(urlsplit(asset).path).suffix.lower()
                self.check_local_ref(
                    asset,
                    source,
                    f"{name} asset literal",
                    is_image=suffix in image_suffixes,
                )

    def audit_security_headers(self) -> None:
        config_path = self.root / "vercel.json"
        if not config_path.is_file():
            self.add("WARN", "NO_VERCEL_CONFIG", "vercel.json was not found; CSP could not be checked.", None)
            return
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            self.add("FAIL", "VERCEL_JSON_INVALID", f"Could not parse vercel.json: {exc}", "vercel.json")
            return
        csp_values = []
        for rule in config.get("headers", []):
            for header in rule.get("headers", []):
                if header.get("key", "").lower() == "content-security-policy":
                    csp_values.append(header.get("value", ""))
        if not csp_values:
            self.add("WARN", "CSP_NOT_FOUND", "No Content-Security-Policy header was found in vercel.json.", "vercel.json")
            return
        csp = " ".join(csp_values)
        if not re.search(r"(?:^|;)\s*script-src\s+'self'(?:\s|;|$)", csp):
            self.add("FAIL", "CSP_SCRIPT_SRC", "CSP must include script-src 'self'.", "vercel.json")
        if not re.search(r"(?:^|;)\s*font-src\s+'self'(?:\s|;|$)", csp):
            self.add("FAIL", "CSP_FONT_SRC", "CSP must include font-src 'self'.", "vercel.json")

    def run(self) -> dict[str, Any]:
        required = ["index.html", "styles.css", "script.js"]
        for name in required:
            if not (self.root / name).is_file():
                self.add("FAIL", "REQUIRED_FILE_MISSING", f"Required project file is missing: {name}", name)

        html_result = self.audit_html(self.root / "index.html")
        self.audit_css(self.root / "styles.css")
        self.audit_literal_assets()
        self.audit_security_headers()

        for name in ("index.html", "styles.css", "sw.js", "vercel.json"):
            path = self.root / name
            if path.is_file():
                text = path.read_text(encoding="utf-8", errors="replace")
                if GOOGLE_FONT_RE.search(text):
                    self.add("FAIL", "REMOTE_GOOGLE_FONT", "Google Fonts endpoint reference remains in a project delivery/config file.", name)

        failures = sum(item.level == "FAIL" for item in self.findings)
        warnings = sum(item.level == "WARN" for item in self.findings)
        return {
            "root": str(self.root),
            "status": "FAIL" if failures else "PASS_WITH_WARNINGS" if warnings else "PASS",
            "metrics": self.metrics,
            "summary": {"failures": failures, "warnings": warnings, "findings": len(self.findings)},
            "findings": [asdict(item) for item in self.findings],
            "scope_note": (
                "Static source audit only. overflowX, Lighthouse, axe-core, visual contrast, "
                "interactive behavior, responsive screenshots, and actual browser network traffic "
                "are NOT_RUN and require browser-based verification."
            ),
        }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a standard-library static audit of the portfolio.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Portfolio repository root (defaults to the parent of scripts/).",
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format.",
    )
    args = parser.parse_args()

    if not args.root.exists() or not args.root.is_dir():
        print(f"Project root does not exist or is not a directory: {args.root}", file=sys.stderr)
        return 2

    result = PortfolioAudit(args.root).run()
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Portfolio audit: {result['status']}")
        print(f"Root: {result['root']}")
        metrics = result["metrics"]
        print(
            "Metrics: "
            f"overflowX={metrics['overflowX']}, "
            f"unnamed={metrics['unnamed']}, "
            f"brokenImgs={metrics['brokenImgs']}, "
            f"brokenLocalRefs={metrics['brokenLocalRefs']}, "
            f"duplicateIds={metrics['duplicateIds']}, "
            f"imageCount={metrics['imageCount']}"
        )
        print("External resource origins: " + (", ".join(metrics["externalResourceOrigins"]) or "none detected"))
        for item in result["findings"]:
            location = f" [{item['location']}]" if item["location"] else ""
            print(f"{item['level']} {item['code']}{location}: {item['message']}")
        print(result["scope_note"])

    return 1 if result["summary"]["failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
