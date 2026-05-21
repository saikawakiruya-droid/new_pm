#!/usr/bin/env python3
"""Cosmic Data ex2 - Space Crew Management with nested Pydantic models.

A SpaceMission embeds a list[CrewMember], so Pydantic recursively validates
every crew member before applying the mission-level safety rules wired into
@model_validator(mode="after").
"""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    """Individual crew member - validated independently."""

    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    """Mission with nested crew list and aggregate safety rules."""

    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def check_safety_rules(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        senior = [
            c for c in self.crew
            if c.rank in (Rank.CAPTAIN, Rank.COMMANDER)
        ]
        if not senior:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )
        if self.duration_days > 365:
            experienced = [
                c for c in self.crew if c.years_experience >= 5
            ]
            if len(experienced) < len(self.crew) * 0.5:
                raise ValueError(
                    "Long missions (>365 days) need 50% experienced "
                    "crew (5+ years)"
                )
        if not all(c.is_active for c in self.crew):
            raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=" * 41)

    commander = CrewMember(
        member_id="CR001",
        name="Sarah Connor",
        rank=Rank.COMMANDER,
        age=45,
        specialization="Mission Command",
        years_experience=20,
    )
    lieutenant = CrewMember(
        member_id="CR002",
        name="John Smith",
        rank=Rank.LIEUTENANT,
        age=38,
        specialization="Navigation",
        years_experience=12,
    )
    officer = CrewMember(
        member_id="CR003",
        name="Alice Johnson",
        rank=Rank.OFFICER,
        age=32,
        specialization="Engineering",
        years_experience=8,
    )

    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date=datetime(2024, 9, 1, 12, 0),
        duration_days=900,
        crew=[commander, lieutenant, officer],
        budget_millions=2500.0,
    )
    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(
            f"- {member.name} ({member.rank.value})"
            f" - {member.specialization}"
        )

    print("=" * 41)
    print("Expected validation error:")
    junior_lt = CrewMember(
        member_id="CR004",
        name="Bob Lee",
        rank=Rank.LIEUTENANT,
        age=35,
        specialization="Navigation",
        years_experience=10,
    )
    junior_off = CrewMember(
        member_id="CR005",
        name="Eve Park",
        rank=Rank.OFFICER,
        age=30,
        specialization="Engineering",
        years_experience=6,
    )
    try:
        SpaceMission(
            mission_id="M2024_LUNA",
            mission_name="Lunar Survey",
            destination="Moon",
            launch_date=datetime(2024, 11, 1, 9, 0),
            duration_days=30,
            crew=[junior_lt, junior_off],
            budget_millions=120.0,
        )
    except ValidationError as e:
        print(_extract_message(e))


def _extract_message(err: ValidationError) -> str:
    """Strip Pydantic's 'Value error, ' prefix from the first error msg."""
    raw = err.errors()[0]["msg"]
    prefix = "Value error, "
    return raw[len(prefix):] if raw.startswith(prefix) else raw


if __name__ == "__main__":
    main()
