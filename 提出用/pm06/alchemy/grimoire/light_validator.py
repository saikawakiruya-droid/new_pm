def validate_ingredients(ingredients: str) -> str:
    # Lazy import breaks the spellbook<->validator circular dependency:
    # both modules can be fully initialised before either calls the other.
    from .light_spellbook import light_spell_allowed_ingredients

    allowed = light_spell_allowed_ingredients()
    lower = ingredients.lower()
    verdict = "VALID" if any(a in lower for a in allowed) else "INVALID"
    return f"{ingredients} - {verdict}"
