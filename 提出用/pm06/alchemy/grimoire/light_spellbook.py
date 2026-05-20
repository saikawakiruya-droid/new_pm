from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    result = validate_ingredients(ingredients)
    verdict = "rejected" if "INVALID" in result else "recorded"
    return f"Spell {verdict}: {spell_name} ({result})"
