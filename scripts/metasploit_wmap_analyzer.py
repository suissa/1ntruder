"""Analyze metasploit wmap plugin to extract reconnaissance-oriented checks.

This script does NOT execute exploits. It only parses public source code to
support defensive test planning.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

import requests

WMAP_URL = "https://raw.githubusercontent.com/rapid7/metasploit-framework/master/plugins/wmap.rb"


@dataclass
class WmapTechnique:
    module: str
    category: str


def fetch_wmap_source() -> str:
    response = requests.get(WMAP_URL, timeout=20)
    response.raise_for_status()
    return response.text


def extract_modules(source: str) -> list[WmapTechnique]:
    techniques: list[WmapTechnique] = []
    for line in source.splitlines():
        m = re.search(r"(auxiliary/[\w/]+)", line)
        if not m:
            continue
        module = m.group(1)
        category = "web_scan"
        if "/dir_" in module or "dir_" in module:
            category = "content_discovery"
        elif "sqli" in module or "sql" in module:
            category = "injection_check"
        elif "xss" in module:
            category = "xss_check"
        techniques.append(WmapTechnique(module=module, category=category))
    unique = {(t.module, t.category): t for t in techniques}
    return list(unique.values())


def main() -> None:
    source = fetch_wmap_source()
    techniques = extract_modules(source)
    print(f"Found {len(techniques)} unique metasploit wmap module references")
    for technique in sorted(techniques, key=lambda t: t.module)[:50]:
        print(f"- {technique.module} [{technique.category}]")


if __name__ == "__main__":
    main()
