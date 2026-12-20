"""Print totals from a CSV file with category and amount columns."""

import argparse
import csv
import re
from pathlib import Path


def read_totals(path):
    totals = {}
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.reader(file, strict=True)
        if next(rows, None) != ["category", "amount"]:
            raise ValueError("Expected the header category,amount.")

        for row in rows:
            if not row:
                continue
            line = rows.line_num
            if len(row) != 2:
                raise ValueError(f"Line {line}: expected a category and an amount.")

            category, amount = (value.strip() for value in row)
            if not category:
                raise ValueError(f"Line {line}: enter a category.")
            if not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", amount):
                raise ValueError(f"Line {line}: use an amount such as 12.50.")

            whole, _, fraction = amount.partition(".")
            # Store whole cents so additions are exact.
            cents = int(whole) * 100 + int(fraction.ljust(2, "0"))
            totals[category] = totals.get(category, 0) + cents

    return totals


def format_amount(cents):
    return f"{cents // 100}.{cents % 100:02d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="path to a UTF-8 CSV file")
    args = parser.parse_args()

    try:
        totals = read_totals(args.file)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    for category in sorted(totals, key=str.casefold):
        print(f"{category}: {format_amount(totals[category])}")
    print(f"Grand total: {format_amount(sum(totals.values()))}")


if __name__ == "__main__":
    main()
