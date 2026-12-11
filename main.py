"""Entry program: Baccarat Rouge 540 home recipe, for make.fun."""
from pathlib import Path

RECIPE = (
    "Baccarat Rouge 540, inspired-by, 20 ml at about 18%. "
    "Step 1, dissolve first: warm 16 ml perfumer's alcohol in a glass vial, "
    "stir in ethyl maltol 0.50 g (sugar-cane sweetness) and ambroxan 0.60 g "
    "until clear — it should smell like warm cotton candy. "
    "Step 2, build the spine: add cedramber/amberwood accord 0.40 g, "
    "fir balsam 0.20 ml, cedarwood 0.30 ml, oakmoss absolute 0.05 g; "
    "the sweetness turns dry and woody. "
    "Step 3, lift: hedione 1.20 ml, jasmine absolute 0.20 ml, "
    "saffron tincture 0.30 ml last, so the saffron stays bright on top. "
    "Top up to 20 ml with alcohol. Split into 3 test vials labelled "
    "001-003; macerate dark 14 days, shake daily: 001 at day 7 is sharp "
    "saffron, 002 at day 14 should read amber-sweet and airy, 003 is your "
    "keeper. Wear 1-2 sprays, patch-test first, keep away from flame; "
    "store cool and dark. Original blend from public notes, not the "
    "commercial formula."
)


def get_recipe():
    # Order matters: crystals, then resins and woods, then florals
    # with saffron last; each stage has a smell checkpoint.
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError("recipe must be 1-1000 characters")
    return RECIPE


def main():
    text = get_recipe()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
