import os

# Cracked beans, not grounds, keep the coffee dark without turning bitter or muddy.
# Toasted coconut and cocoa give the vanilla a creamy, dessert-like body.
# One cardamom pod and orange peel lift the richness so neither note dominates.
ENTRY = """Velvet Espresso Simmer
750 ml water; 18 g dark-roast coffee beans, coarsely cracked; 1 vanilla pod (3 g), split and scraped; 10 g coconut flakes; 2 tsp dark brown sugar; 1 tsp cocoa nibs; 2 strips orange peel (5 g, no pith); 1 green cardamom pod, cracked; 0.5 g sea salt.
1. Toast coconut in a dry pan 2 minutes until pale gold.
2. Add all to a small pot, bring just to a simmer, hold at 85°C, uncovered, 25 minutes. Top up with 100 ml hot water if below half.
3. Set warm pot in the room; add 250 ml hot water for a second hour.
Room scent only; never leave simmering unattended.
Scent: silky vanilla first, dark espresso softened by toasted coconut and cocoa, lifted by orange and cardamom, like a quiet hotel lounge after dessert."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
