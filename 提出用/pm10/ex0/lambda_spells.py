#!/usr/bin/env python3
"""FuncMage ex0 - Lambda Sanctum.

Lambda-only transformations powering the apprentice's first spells:
sorting artifacts, filtering mages, decorating spell names, and
computing simple statistics. Top-level helpers are ``def`` functions,
but every sort key, filter predicate, and map transformer is a
``lambda``.
"""


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    """Return artifacts sorted by descending power via a lambda key."""
    return sorted(artifacts, key=lambda a: a["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    """Return mages whose power is >= ``min_power`` via filter+lambda."""
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    """Wrap each spell name with '* ... *' via map+lambda."""
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    """Compute max/min/avg power summary; avg rounded to 2 decimals."""
    return {
        "max_power": max(mages, key=lambda m: m["power"])["power"],
        "min_power": min(mages, key=lambda m: m["power"])["power"],
        "avg_power": round(
            sum(m["power"] for m in mages) / len(mages), 2
        ),
    }


if __name__ == "__main__":
    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
        {"name": "Iron Ring", "power": 40, "type": "ring"},
    ]
    mages = [
        {"name": "Merlin", "power": 95, "element": "arcane"},
        {"name": "Gandalf", "power": 80, "element": "light"},
        {"name": "Saruman", "power": 70, "element": "fire"},
        {"name": "Radagast", "power": 55, "element": "nature"},
    ]
    spells = ["fireball", "heal", "shield"]

    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    top, second = sorted_artifacts[0], sorted_artifacts[1]
    print(
        f"{top['name']} ({top['power']} power) comes before "
        f"{second['name']} ({second['power']} power)"
    )

    print("Testing power filter (min_power=75)...")
    strong = power_filter(mages, 75)
    for mage in strong:
        print(f"  {mage['name']} ({mage['power']} power)")

    print("Testing spell transformer...")
    print(" ".join(spell_transformer(spells)))

    print("Testing mage stats...")
    stats = mage_stats(mages)
    print(
        f"max={stats['max_power']} min={stats['min_power']} "
        f"avg={stats['avg_power']}"
    )
