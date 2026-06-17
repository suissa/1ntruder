from dataclasses import dataclass, field
from typing import Any

import requests


@dataclass
class Sherlock1ntruder:
    """Component name: Sherlock1ntruder.

    CVE retrieval only. No exploit execution support is included.
    """

    nvd_base_url: str = "https://services.nvd.nist.gov/rest/json/cves/2.0"
    timeout_seconds: int = 20
    component_name: str = "Sherlock1ntruder"
    user_agent: str = "1ntruder-security-audit/0.1"
    last_query: dict[str, Any] = field(default_factory=dict)

    def search_cves(self, technology: str, max_results: int = 20) -> dict[str, Any]:
        params = {"keywordSearch": technology, "resultsPerPage": max_results}
        headers = {"User-Agent": self.user_agent}
        response = requests.get(
            self.nvd_base_url,
            params=params,
            headers=headers,
            timeout=self.timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        self.last_query = {
            "technology": technology,
            "total": payload.get("totalResults", 0),
            "returned": len(payload.get("vulnerabilities", [])),
        }
        return payload

    @staticmethod
    def summarize(payload: dict[str, Any]) -> list[dict[str, Any]]:
        summarized: list[dict[str, Any]] = []
        for item in payload.get("vulnerabilities", []):
            cve = item.get("cve", {})
            cve_id = cve.get("id", "unknown")
            descriptions = cve.get("descriptions", [])
            description = ""
            for d in descriptions:
                if d.get("lang") == "en":
                    description = d.get("value", "")
                    break
            summarized.append({"cve_id": cve_id, "description": description[:300]})
        return summarized
