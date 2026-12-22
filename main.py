"""Kitchen Perfumery: an original inspired-by J'adore DIY recipe."""

BASE = [("vanilla extract", "10 drops"), ("cedarwood oil", "4 drops"),
        ("blackberry fragrance oil", "3 drops"), ("musk fragrance oil", "2 drops")]
HEART = [("jasmine oil", "8 drops"), ("rose oil", "5 drops"),
         ("lily-of-the-valley oil", "4 drops"), ("tuberose oil", "3 drops"),
         ("freesia oil", "3 drops"), ("violet oil", "2 drops"),
         ("orchid oil", "2 drops"), ("plum fragrance oil", "2 drops")]
TOP = [("pear fragrance oil", "5 drops"), ("bergamot oil", "4 drops"),
       ("mandarin oil", "4 drops"), ("melon fragrance oil", "3 drops"),
       ("magnolia oil", "3 drops"), ("peach fragrance oil", "3 drops")]
CARRIER = ("perfumer's alcohol (or 190-proof vodka)", "25 ml")


def section(title, items):
    return title + ": " + ", ".join(f"{name} {amount}" for name, amount in items) + "."


def build_recipe() -> str:
    lines = [
        "Golden Hour in a Jam Jar - an inspired-by J'adore kitchen perfume (30 ml bottle)",
        section("Base", BASE),
        section("Heart", HEART),
        section("Top", TOP),
        f"Carrier: {CARRIER[0]} {CARRIER[1]}.",
        "Method: Pour the carrier into a clean dark-glass bottle, add the base "
        "drops first and swirl until the vanilla turns the alcohol faintly "
        "gold, then stir in the heart florals with a clean coffee stirrer. "
        "Finish with the bright top drops, cap tightly, and roll the bottle "
        "between your palms for ten seconds instead of shaking it into foam.",
        "Maceration: Rest in a cool dark cupboard for 14 days, rolling the "
        "bottle once a day; the sharp alcohol edge softens, the pear and "
        "melon settle down, and the jasmine starts to glow.",
        "Safety: Patch-test one drop on your inner wrist and wait 24 hours "
        "before wearing; stop use if it itches or reddens.",
    ]
    recipe = "\n".join(lines)
    for note in ["pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
                 "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
                 "orchid", "plum", "violet", "musk", "vanilla", "cedar", "blackberry"]:
        assert note in recipe, f"missing note: {note}"
    return recipe


if __name__ == "__main__":
    print(build_recipe())
