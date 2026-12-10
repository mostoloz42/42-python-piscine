#!/usr/bin/env python3

from .dark_validator import validate_ingredients


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    val_result = validate_ingredients(ingredients)
    ing_list: list[str] = val_result.split(" - ")
    if (ing_list[len(ing_list) - 1] == "VALID"):
        return (f"Spell recorded: {spell_name} ({val_result})")
    else:
        return (f"Spell rejected: {spell_name} ({val_result})")


def dark_spell_allowed_ingredients() -> list[str]:
    return (["bats", "frogs", "arsenic", "eyeball"])
