"""Kitchen Perfumery: inspired-by La Vie Est Belle recipe entry."""

ENTRY = """Inspired-by La Vie Est Belle — Kitchen Perfumery (not the original formula)
A sweet floral-gourmand blend for beginners. Weigh with a 0.01g scale.
Top: blackcurrant 0.6g, pear 0.8g. Heart: iris 0.7g, jasmine 0.6g, orange blossom 0.5g. Base: praline 0.8g, vanilla 0.7g, patchouli 0.4g, tonka bean 0.5g. Add perfumer's alcohol (ethanol) 14.4g to reach 20g total.
Mix base in a clean glass bottle, add heart, then top, swirling after each layer. Pour in alcohol slowly, shake gently 30 seconds, cap tightly and label with the date. Macerate in a cool dark place 2-3 weeks, shaking briefly every 2-3 days. Rest 2 days, then decant into a spray bottle and let it settle overnight.
Patch-test on inner elbow and wait 24 hours before wider use; stop if irritation occurs."""


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
