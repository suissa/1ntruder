from dataclasses import dataclass, field
from typing import Literal

TestType = Literal["black_box", "white_box", "gray_box"]


@dataclass
class OneNtruderPlans:
    """Component name: 1ntruderPlans."""

    targets: list[str]
    test_type: TestType
    objective: str
    rules_of_engagement: list[str] = field(default_factory=list)
    component_name: str = "1ntruderPlans"

    def validate(self) -> None:
        if not self.targets:
            raise ValueError("At least one target must be defined.")
        if not self.objective.strip():
            raise ValueError("Objective cannot be empty.")

    def to_dict(self) -> dict:
        self.validate()
        return {
            "component": self.component_name,
            "targets": self.targets,
            "test_type": self.test_type,
            "objective": self.objective,
            "rules_of_engagement": self.rules_of_engagement,
        }
