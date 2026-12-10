from elements import create_water, create_fire
from .elements import create_air, create_earth


def strength_potion() -> str:
    str1: str = f"Strength potion brewed with '{create_fire()}'"
    str2: str = f" and '{create_water()}'"
    return (str1 + str2)


def healing_potion() -> str:
    str1: str = f"Healing potion brewed with '{create_earth()}'"
    str2: str = f" and '{create_air()}'"
    return (str1 + str2)
