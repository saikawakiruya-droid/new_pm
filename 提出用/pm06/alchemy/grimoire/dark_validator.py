from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    lower = ingredients.lower()
    verdict = "VALID" if any(a in lower for a in allowed) else "INVALID"
    return f"{ingredients} - {verdict}"
