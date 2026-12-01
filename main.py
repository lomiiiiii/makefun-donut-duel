import os

ENTRY = """1 kg High-Protein Brioche Donuts (~36)
Ingredients: 1000g high-protein flour (12-13%), 480g warm milk (35C), 200g eggs (4), 110g sugar, 120g soft butter, 14g instant yeast, 18g salt.
Method:
1. Mix flour, yeast, sugar, milk, eggs 4 min (low); rest 15 min (autolyse) to relax gluten.
2. Add salt; knead 6 min (medium). Add butter in 3 stages; knead 7 min to smooth windowpane (26C).
3. Proof 60-75 min at 27C until doubled. Roll 1.5 cm, cut 8 cm rounds, proof 45 min at 27C until puffy.
4. Fry at 175C for 75-90s/side to golden (90C core); drain on wire rack.
Glazes:
- Brown-Butter Vanilla: whisk 180g icing sugar, 45g browned butter, 35g milk, 1 tsp vanilla.
- Cardamom Espresso Sugar: toss warm donuts in 150g caster sugar, 1.5 tsp cardamom, 1 tsp espresso powder.
3 Fail-Proof Tips:
1. Hold oil at 175C; cooler oil soaks grease.
2. Autolyse before butter so strong gluten stretches without snapping back.
3. Fry when a finger dent springs back halfway."""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
