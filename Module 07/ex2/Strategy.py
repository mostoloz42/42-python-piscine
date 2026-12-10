#!/usr/bin/env python3

from abc import ABC, abstractmethod
from ex0.Creature import Creature
from ex1.Capability import TransformCapability, HealCapability


class BattleStrategy(ABC):
    name: str

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass


class NormalStrategy(BattleStrategy):
    name = "Normal"

    def is_valid(self, creature: Creature) -> bool:
        if (hasattr(creature, "attack")):
            return True
        else:
            return False

    def act(self, creature: Creature) -> None:
        if (not self.is_valid(creature)):
            exc1: str = f"{creature.name} isn't compatible"
            exc2: str = " with the normal strategy!"
            raise Exception(exc1 + exc2)
        else:
            print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    name: str = "Aggresive"

    def is_valid(self, creature: Creature) -> bool:
        if (hasattr(creature, "transform") and hasattr(creature, "revert")):
            return True
        else:
            return False

    def act(self, creature: Creature) -> None:
        if (not self.is_valid(creature)):
            exc1: str = f"{creature.name} isn't compatible"
            exc2: str = " with the aggresive strategy!"
            raise Exception(exc1 + exc2)
        else:
            if (isinstance(creature, TransformCapability)):
                print(creature.transform())
                print(creature.attack())
                print(creature.revert())


class DefensiveStrategy(BattleStrategy):
    name: str = "Defensive"

    def is_valid(self, creature: Creature) -> bool:
        if (hasattr(creature, "heal")):
            return True
        else:
            return False

    def act(self, creature: Creature) -> None:
        if (not self.is_valid(creature)):
            exc1: str = f"{creature.name} isn't compatible"
            exc2: str = " with the defensive strategy!"
            raise Exception(exc1 + exc2)
        else:
            if (isinstance(creature, HealCapability)):
                print(creature.attack())
                print(creature.heal())
