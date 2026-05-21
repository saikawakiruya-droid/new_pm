from alchemy.grimoire import light_spellbook


def ft_kaboom_0(genre: str, content: str) -> None:
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    result = light_spellbook.light_spell_record(genre, content)
    print(f"Testing record light spell: {result}")


if __name__ == "__main__":
    ft_kaboom_0("Fantasy", "Earth, wind and fire")
