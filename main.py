import os

TEXT = """Black Opium-inspired perfume — 30.0g batch, 20% concentrate. On a 0.1g kitchen scale, weigh into dark glass: perfumer's alcohol (96% ethanol) 24.0g. Concentrate 6.0g (all g): vanilla absolute 1.5, black coffee CO2 extract 1.2, jasmine absolute 0.9, orange blossom absolute 0.6, patchouli oil 0.6, cedarwood oil 0.5, pear accord 0.5, pink pepper oil 0.2.
Mix base first: patchouli, cedarwood, vanilla, coffee; stir 2 min, no dark streaks left. Stir in jasmine, orange blossom 1 min; pear, pink pepper last, 30 sec. Add alcohol 3x8.0g, shake 30 sec each pour — pale amber, coffee-sweet, not sharp.
Cap, label date. Macerate 14 days cool/dark, shake 10 sec daily; cure 7 days untouched. Cloudy: filter once, paper coffee filter. Check: coffee-vanilla first sniff, jasmine at 10 min on skin, patchouli-cedar dry-down at 2 hours. Coffee bites: +2.0g alcohol, rest 3 days.
Patch test: pea-size dab, inner elbow, wait 24h; stop if red/itchy. Away from flame/eyes; never apply absolutes undiluted."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
