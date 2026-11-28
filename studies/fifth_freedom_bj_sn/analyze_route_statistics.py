"""Reproduce the ANACIM comparisons and screen the December 2022 OpenSky archive.

Run with Python 3.9+ and optionally pass the original OpenSky .csv.gz file.
Only aggregate results are printed. The source archive is not part of this repository.
"""

import argparse
from collections import Counter
import csv
from datetime import date, timedelta
import gzip
import hashlib
from pathlib import Path


EXPECTED_MD5 = "bb46c39482999a8359daa09ec4344431"
START = date(2022, 12, 11)
END = date(2022, 12, 31)
SECTORS = {"KQA514": ("DGAA", "GOBD"), "KQA515": ("GOBD", "DGAA")}
AIRPORTS = {airport for pair in SECTORS.values() for airport in pair}
SECTOR_PAIRS = set(SECTORS.values())
COMMERCIAL_NUMBERS = {"KQ514", "KQ515"}
MEASURES = ("movements", "passengers", "freight_kg")


def report_carrier_totals():
    path = Path(__file__).with_name("ROUTE_STATISTICS.csv")
    with path.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    assert [int(row["year"]) for row in rows] == [2022, 2023, 2024]
    previous = None
    for row in rows:
        print(row["year"])
        for measure in MEASURES:
            count = int(row[f"kq_{measure}"])
            total = int(row[f"all_{measure}"])
            assert 0 <= count <= total and total > 0
            changes = ""
            if previous is not None:
                carrier_growth = 100 * (count / int(previous[f"kq_{measure}"]) - 1)
                overall_growth = 100 * (total / int(previous[f"all_{measure}"]) - 1)
                changes = f", year-over-year KQ {carrier_growth:+.2f}%, all {overall_growth:+.2f}%"
            print(f"  {measure}: {count:,} / {total:,}, share {100 * count / total:.3f}%{changes}")
        previous = row


def screen_archive(path):
    digest = hashlib.md5()
    with path.open("rb") as compressed:
        for chunk in iter(lambda: compressed.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != EXPECTED_MD5:
        raise ValueError("The archive does not match the Zenodo v23.00 checksum")

    days = (START + timedelta(days=i) for i in range((END - START).days + 1))
    advertised = {day for day in days if day.weekday() in (0, 2)}
    counts = Counter()
    observed_slots = set()
    with gzip.open(path, "rt", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        required = {"callsign", "number", "origin", "destination", "firstseen"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Unexpected archive schema")
        for row in reader:
            counts["archive_rows"] += 1
            call = row["callsign"].strip().upper()
            number = row["number"].strip().upper().replace(" ", "")
            origin, destination = row["origin"], row["destination"]
            relevant_airport = origin in AIRPORTS or destination in AIRPORTS
            if call not in SECTORS and number not in COMMERCIAL_NUMBERS and not relevant_airport:
                continue
            timestamp = row["firstseen"]
            if not timestamp:
                counts[(call, "missing_firstseen")] += 1
                continue
            day = date.fromisoformat(timestamp[:10])
            if not START <= day <= END:
                continue
            if origin in AIRPORTS:
                counts[(origin, "origin")] += 1
            if destination in AIRPORTS:
                counts[(destination, "destination")] += 1
            if (origin, destination) in SECTOR_PAIRS:
                counts[(origin, destination)] += 1
            if number in COMMERCIAL_NUMBERS and call not in SECTORS:
                counts[(number, "additional_number_rows")] += 1
                if (origin, destination) in SECTOR_PAIRS:
                    counts[(number, "additional_number_sector_rows")] += 1
            if call not in SECTORS:
                continue
            counts[(call, "all_rows_in_window")] += 1
            if (origin, destination) == SECTORS[call]:
                counts[(call, "exact_sector_rows")] += 1
                observed_slots.add((call, day))
            elif not origin or not destination:
                counts[(call, "rows_missing_an_endpoint")] += 1

    print(f"OpenSky archive rows: {counts['archive_rows']:,}")
    print(f"Advertised slots: {len(advertised)} per direction ({', '.join(map(str, sorted(advertised)))})")
    for airport in sorted(AIRPORTS):
        print(f"{airport}, all callsigns: {counts[(airport, 'origin')]} inferred origins, "
              f"{counts[(airport, 'destination')]} inferred destinations")
    for origin, destination in sorted(SECTOR_PAIRS):
        print(f"{origin}–{destination}, all callsigns: {counts[(origin, destination)]} exact sector rows")
    for number in sorted(COMMERCIAL_NUMBERS):
        print(f"{number}: {counts[(number, 'additional_number_rows')]} additional number-only rows, "
              f"{counts[(number, 'additional_number_sector_rows')]} with the airport pair")
    for call in SECTORS:
        print(f"{call}: {counts[(call, 'all_rows_in_window')]} callsign rows in window, "
              f"{counts[(call, 'rows_missing_an_endpoint')]} missing an endpoint, "
              f"{counts[(call, 'exact_sector_rows')]} exact sector rows, "
              f"{sum((call, day) in observed_slots for day in advertised)} distinct advertised slots matched, "
              f"{sum(seen == call and day not in advertised for seen, day in observed_slots)} other date slots matched")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?", help="Optional original December 2022 OpenSky archive")
    args = parser.parse_args()
    report_carrier_totals()
    if args.archive:
        screen_archive(args.archive)


if __name__ == "__main__":
    main()
