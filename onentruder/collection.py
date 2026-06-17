from dataclasses import dataclass, field


@dataclass
class OneNtruderCollection:
    """Component name: 1ntruderCollection.

    This module is intentionally passive and should only aggregate data
    from authorized sources.
    """

    discovered_hosts: list[str] = field(default_factory=list)
    public_apps: list[str] = field(default_factory=list)
    public_contacts: list[str] = field(default_factory=list)
    component_name: str = "1ntruderCollection"

    def add_host(self, host: str) -> None:
        self.discovered_hosts.append(host)

    def add_app(self, app: str) -> None:
        self.public_apps.append(app)

    def add_contact(self, email: str) -> None:
        self.public_contacts.append(email)

    def to_dict(self) -> dict:
        return {
            "component": self.component_name,
            "hosts": self.discovered_hosts,
            "public_apps": self.public_apps,
            "public_contacts": self.public_contacts,
        }
