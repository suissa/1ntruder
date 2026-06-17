from dataclasses import dataclass, field

from .sherlock import Sherlock1ntruder


@dataclass
class OneNtruderDB:
    """Component name: 1ntruderDB.

    Builds a defensive knowledge-base of database technologies and related CVEs.
    """

    component_name: str = "1ntruderDB"
    detective: Sherlock1ntruder = field(default_factory=Sherlock1ntruder)

    DB_TECHNOLOGIES = [
        "MySQL",
        "PostgreSQL",
        "MariaDB",
        "MongoDB",
        "Redis",
        "Microsoft SQL Server",
        "Oracle Database",
        "SQLite",
    ]

    def fetch_db_cves(self, max_results_per_db: int = 5) -> dict[str, list[dict[str, str]]]:
        catalog: dict[str, list[dict[str, str]]] = {}
        for db_name in self.DB_TECHNOLOGIES:
            payload = self.detective.search_cves(db_name, max_results=max_results_per_db)
            catalog[db_name] = self.detective.summarize(payload)
        return catalog
