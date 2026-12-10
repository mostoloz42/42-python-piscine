#!/usr/bin/env python3

from ex1 import HealingCreatureFactory as H_Fact
from ex1 import TransformCreatureFactory as T_Fact
from ex0.Creature import Creature
from ex1.Capability import HealCapability, TransformCapability


if __name__ == "__main__":
    print("Testing Creature with healing capability:")

    print(" base:")
    H_base: Creature = H_Fact().create_base()
    if (isinstance(H_base, HealCapability)):
        print(H_base.describe())
        print(H_base.attack())
        print(H_base.heal())

    print(" evol:")
    H_evol: Creature = H_Fact().create_evolved()
    if (isinstance(H_evol, HealCapability)):
        print(H_evol.describe())
        print(H_evol.attack())
        print(H_evol.heal())

    print("\nTesting Creature with transform capability:")

    print(" base:")
    T_base: Creature = T_Fact().create_base()
    if (isinstance(T_base, TransformCapability)):
        print(T_base.describe())
        print(T_base.attack())
        print(T_base.transform())
        print(T_base.attack())
        print(T_base.revert())

    print(" evol:")
    T_evol: Creature = T_Fact().create_evolved()
    if (isinstance(T_evol, TransformCapability)):
        print(T_evol.describe())
        print(T_evol.attack())
        print(T_evol.transform())
        print(T_evol.attack())
        print(T_evol.revert())
