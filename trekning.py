"""Trekker quizlag til julebordet.

Bruk:
    python trekning.py                       # 4 lag, alle i ansatte.txt
    python trekning.py --ikke "Tom" "Liv"    # utelat de som ikke kommer
    python trekning.py --lag 3 --sakte       # 3 lag, avslør ett navn om gangen
    python trekning.py --seed 2026           # samme seed gir samme trekning
"""
import argparse
import random
import time
from pathlib import Path


def les_navn(fil: Path) -> list[str]:
    linjer = fil.read_text(encoding="utf-8").splitlines()
    return [l.strip() for l in linjer if l.strip() and not l.lstrip().startswith("#")]


def trekk_lag(navn: list[str], antall_lag: int, seed: int | None) -> list[list[str]]:
    rng = random.Random(seed) if seed is not None else random.SystemRandom()
    stokket = navn[:]
    rng.shuffle(stokket)
    lag = [[] for _ in range(antall_lag)]
    for i, person in enumerate(stokket):  # fordeles på rundgang -> lagstørrelser differ maks 1
        lag[i % antall_lag].append(person)
    return lag


def main() -> None:
    p = argparse.ArgumentParser(description="Trekk quizlag til julebordet")
    p.add_argument("--fil", type=Path, default=Path(__file__).with_name("ansatte.txt"))
    p.add_argument("--lag", type=int, default=4)
    p.add_argument("--ikke", nargs="*", default=[], help="Navn som ikke er med")
    p.add_argument("--seed", type=int, help="Gjør trekningen reproduserbar")
    p.add_argument("--sakte", action="store_true", help="Avslør ett navn om gangen")
    a = p.parse_args()

    alle = les_navn(a.fil)
    ukjente = set(a.ikke) - set(alle)
    if ukjente:
        raise SystemExit(f"Finner ikke i lista: {', '.join(sorted(ukjente))}")
    deltakere = [n for n in alle if n not in a.ikke]
    if len(deltakere) < a.lag:
        raise SystemExit("Færre deltakere enn lag.")

    lag = trekk_lag(deltakere, a.lag, a.seed)
    print(f"{len(deltakere)} deltakere fordelt på {a.lag} lag\n")
    for nr, medlemmer in enumerate(lag, start=1):
        print(f"Lag {nr} ({len(medlemmer)})")
        for person in medlemmer:
            if a.sakte:
                time.sleep(1.5)
            print(f"  - {person}", flush=True)
        print()


if __name__ == "__main__":
    main()
