"""Save the Oversalted Soup - writes the 97-word rescue plan to /output/entry.txt.

Design: dilution first (3 cups out, 3 cups hot water in), frozen-broth
jug so nothing is wasted, potato and peas for unsalted bulk, lemon and
sugar to mellow perceived saltiness, repeat rule if still salty.
Total about 13 minutes, inside the 20-minute guest window.
"""
import os

PLAN = """1. Ladle 3 cups broth into a jug; freeze later as salty stock - nothing wasted.
2. Add 3 cups hot water; stir well. Two minutes in, salt is already cut.
3. Add 1 diced potato and a handful of frozen peas; simmer 10 minutes.
4. Stir in 1 teaspoon lemon juice and half a teaspoon sugar; taste.
5. Still salty? Repeat steps 1-2 with 1 cup. Ready in about 13 minutes.
Why it works: only dilution truly lowers salt; potato and peas add unsalted bulk that absorbs salty broth, and lemon makes remaining salt taste milder."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)

if __name__ == "__main__":
    main()
