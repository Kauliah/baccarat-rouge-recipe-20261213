import os

TEXT = """BR540-inspired home blend (original, 15ml)
Materials: buy dilutions below, perfumer's alcohol and glass spray from Perfumer's Apprentice, Pell Wall or Hermitage Oils.
Concentrate (ml): Iso E Super 1.00 (amberwood), ambroxan 10% in DPG 0.60 (ambergris), Hedione 0.40, ethyl maltol 10% 0.30 (sugar cane), safranal 1% 0.20 (saffron), jasmine sambac absolute 10% 0.20, Atlas cedarwood 0.15, fir balsam absolute 10% 0.10, Evernyl 10% 0.05 (oakmoss substitute). Total 3.00ml.
Blend base first-Evernyl, fir, cedar, ethyl maltol, ambroxan-then Iso E/Hedione, safranal/jasmine last. Swirl, cap, rest 24h. Add 12.00ml alcohol: 15ml at 20% extrait strength.
Macerate 3-4 weeks cool/dark, shake every few days; harsh saffron softens into amber-sugar. If cloudy, chill 24h, coffee-filter.
Wear/store: patch-test inner elbow 24h; 2 sprays max, it projects hard. Store away from heat/light, best from week 3, use within a year. Follow IFRA/SDS limits; never ingest, avoid eyes/broken skin."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "read-back mismatch"
    assert 1 <= len(written) <= 1000, f"entry length {len(written)} out of gate"
    print(path, len(written))


if __name__ == "__main__":
    main()
