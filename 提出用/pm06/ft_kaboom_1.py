def ft_kaboom_1(genre: str, content: str) -> None:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    from alchemy.grimoire.dark_spellbook import dark_spell_record
    _ = dark_spell_record(genre, content)


if __name__ == "__main__":
    ft_kaboom_1("Cursed", "bats and frogs")
