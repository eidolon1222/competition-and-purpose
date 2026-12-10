"""Reproduce the four DSIT reporting-quarter calculations, optionally refreshing source rows."""
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import argparse
import csv
import io

HERE = Path(__file__).resolve().parent
QUARTERS = ("1st Quarter","2nd Quarter","3rd Quarter","4th Quarter")


def extract(raw,quarter):
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1252")
    rows = list(csv.reader(io.StringIO(text)))
    header = next(row for row in rows if row and "financial year" in row[0].lower())
    indices = [next(i for i,c in enumerate(header) if f"within {n} days" in c.lower()) for n in (5,30)]
    row, = [r for r in rows if r and r[0].strip().lower() == quarter.lower()]
    return tuple(Decimal(row[i].strip().rstrip("%")) for i in indices)


def main(refresh):
    with (HERE/"payment-timing.csv").open(newline="",encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    cached = (HERE/"dsit-jul-sep-2024.csv").read_bytes()
    assert sha256(cached).hexdigest() == "b96ed0f3a6acea56f2e8d5a3c9e96199ac0d966ea5f872c4ebe2187ad6aeb6ef"
    print("quarter,within_5_pct,days_6_to_30_pct,over_30_pct")
    for index,(row,quarter) in enumerate(zip(records,QUARTERS,strict=True)):
        five,thirty = (Decimal(row[k]) for k in ("within_5_pct","within_30_pct"))
        assert 0 <= five <= thirty <= 100
        if index < 2:
            assert extract(cached,quarter) == (five,thirty)
        if refresh:
            with urlopen(row["release"],timeout=30) as response:
                assert extract(response.read(),quarter) == (five,thirty)
        print(f"{row['period']},{five:.2f},{thirty-five:.2f},{100-thirty:.2f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh",action="store_true",help="verify the four current publisher CSVs")
    main(parser.parse_args().refresh)
