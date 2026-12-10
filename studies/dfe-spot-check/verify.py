"""Reproduce the exact public DfE contract-check projection, not invoice records."""
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
DIGEST = "d5ec910f754496261b840e09e46dd13aadfb5062938d7a665bbdc17cdba1bf14"
NS = {"t": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
      "o": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
      "x": "urn:oasis:names:tc:opendocument:xmlns:text:1.0"}


def q(prefix, tag):
    return f"{{{NS[prefix]}}}{tag}"


def project(body):
    if sha256(body).hexdigest() != DIGEST:
        raise ValueError("Unrecognized workbook bytes")
    with ZipFile(BytesIO(body)) as z:
        xml = ET.fromstring(z.read("content.xml"))
    tables = xml.findall("./o:body/o:spreadsheet/t:table", NS)
    if len(tables) != 1 or tables[0].get(q("t", "name")) != "Outcomes":
        raise ValueError("Expected the single Outcomes sheet")
    data = []
    position = 1
    for row in tables[0].iter(q("t", "table-row")):
        cells = {}
        col = 1
        for c in row:
            if c.tag not in (q("t", "table-cell"), q("t", "covered-table-cell")):
                continue
            repeat = int(c.get(q("t", "number-columns-repeated"), "1"))
            text = "\n".join("".join(p.itertext()) for p in c.findall("./x:p", NS))
            kind = c.get(q("o", "value-type"))
            if text or kind:
                if repeat != 1 or c.get(q("t", "formula")) is not None:
                    raise ValueError("Unexpected populated repeated or formula cell")
                cells[col] = {"type": kind, "display": text, "raw":
                              c.get(q("o", "date-value")) if kind == "date" else c.get(q("o", "value"))}
            col += repeat
        repeat = int(row.get(q("t", "number-rows-repeated"), "1"))
        if cells:
            if repeat != 1 or max(cells) > 13:
                raise ValueError("Unexpected populated repeat or column")
            data.append((position, [cells.get(i) for i in range(1, 14)]))
        position += repeat
    if [n for n, _ in data] != [1, 2, 3, 4] or any(c is None for c in data[0][1]):
        raise ValueError("Unexpected populated row locations or header")
    rows = []
    for pos, cells in data[1:]:
        denominator = int(cells[8]["raw"])
        rate = cells[9]
        if rate["type"] == "percentage" and denominator > 0:
            numerator = denominator * Fraction(rate["raw"])
            if numerator.denominator != 1 or not 0 <= numerator <= denominator:
                raise ValueError("Stored rate not a valid exact proportion of reviewed invoices")
            numerator = int(numerator)
        elif denominator == 0 and rate["type"] == "string" and rate["display"] == "Nil":
            numerator = None
        else:
            raise ValueError("Unsupported denominator and rate combination")
        rows.append({"excel_row": pos, "cells": cells, "reviewed": denominator,
                     "implied_within_agreed_terms": numerator})
    ocids = [r["cells"][4]["display"] for r in rows]
    if any(not x for x in ocids) or len(ocids) != len(set(ocids)):
        raise ValueError("Missing or repeated source OCID")
    return {"workbook_sha256": DIGEST, "sheet": "Outcomes",
            "header": [c["display"] for c in data[0][1]], "rows": rows,
            "invoice_rows_published": 0,
            "sample_only": {"reviewed": sum(r["reviewed"] for r in rows),
                            "implied_within_agreed_terms": sum(r["implied_within_agreed_terms"]
                                for r in rows if r["implied_within_agreed_terms"] is not None)}}


def projection_bytes(body):
    return (json.dumps(project(body), ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()


if __name__ == "__main__":
    result = projection_bytes((HERE / "outcomes.ods").read_bytes())
    if result != (HERE / "observed.json").read_bytes():
        raise SystemExit("DfE frozen projection differs")
    try:
        project(b"changed")
    except ValueError as err:
        if str(err) != "Unrecognized workbook bytes":
            raise
    else:
        raise SystemExit("Changed bytes must not pass")
    print("DfE contract outcomes: pinned original and exact 3-row projection passed")
