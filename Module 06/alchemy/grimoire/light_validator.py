#!/usr/bin/env python3

import alchemy.grimoire as grim


def validate_ingredients(ingredients: str) -> str:
    for i in grim.light_spell_allowed_ingredients():
        if i in ingredients.lower():
            return (ingredients + " - VALID")
    return (ingredients + "- INVALID")
