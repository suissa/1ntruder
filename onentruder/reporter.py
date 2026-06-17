from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass
class Reporter1ntruder:
    """Component name: Reporter1ntruder."""

    component_name: str = "Reporter1ntruder"

    def write_markdown_report(self, destination: str, sections: dict[str, str]) -> Path:
        report = Path(destination)
        report.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(timezone.utc).isoformat()
        lines = [
            "# 1ntruder Assessment Report",
            "",
            f"- Generated at (UTC): {timestamp}",
            f"- Reporter: {self.component_name}",
            "",
        ]
        for title, body in sections.items():
            lines.append(f"## {title}")
            lines.append(body.strip())
            lines.append("")
        report.write_text("\n".join(lines), encoding="utf-8")
        return report
