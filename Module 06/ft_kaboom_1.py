#!/usr/bin/env python3

import alchemy.grimoire.dark_spellbook as dark_book


if __name__ == "__main__":
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    print("Testing record dark spell:",
          dark_book.dark_spell_record("Fantasy", "Earth, wind and fire"))
