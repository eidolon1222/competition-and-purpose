"""Check company-report coverage using only exact, typed Colombian NITs.

The hosted process discards identifiers. The published output contains counts,
source versions and query hashes only. Annual balance sheets are a coverage
check and cannot date an investment between two transactions.
"""

from collections import Counter
import json
import re

from collect_public import CONTRACT, ORDER, PAY, WHERE, catalog, lookup, query


ACCOUNTS = "pfdp-zks5"
PAYMENT_HASH = "0f634430db626285a465e5d5d89f0606597e6c388e367df32fe1fc7b28aeb0ce"
PAY_FIELDS = (
    "fecha_de_emision,id_del_contrato,id_de_pago,numero_de_factura,"
    "fecha_de_recepcion,fecha_de_vencimiento,estado,fecha_real_de_pago"
)


def coverage():
    payments, digest = query(PAY, select=PAY_FIELDS, where=WHERE, order=ORDER, limit=61)
    if digest != PAYMENT_HASH:
        raise ValueError("The live invoice response differs from the frozen cohort")
    contract_ids = {row["id_del_contrato"] for row in payments[:60]}
    contracts, contract_digest = lookup(
        CONTRACT, "id_contrato", contract_ids,
        ["id_contrato", "documento_proveedor", "tipodocproveedor"],
    )
    keys = [row["id_contrato"] for row in contracts]
    if set(keys) != contract_ids or len(keys) != len(contract_ids):
        raise ValueError("The contract join differs from the one-to-one frozen sample")
    # Restrict to explicitly labelled tax identifiers. No names, fuzzy joins,
    # check-digit removal or conversion of holder identity cards to NITs.
    types = Counter()
    usable = set()
    for row in contracts:
        kind = str(row.get("tipodocproveedor", "")).strip().upper()
        number = str(row.get("documento_proveedor", "")).strip()
        if kind != "NIT":
            types["other_document_type"] += 1
        elif not re.fullmatch(r"[1-9][0-9]{8}", number):
            types["NIT_without_exact_nine_digit_form"] += 1
        else:
            types["exact_NIT"] += 1
            usable.add(number)
    meta = catalog(ACCOUNTS)
    if meta["fields"]["nit"][1] != "number":
        raise ValueError("Financial registry has changed its numeric NIT field")
    matches, accounts_digest = [], None
    if usable:
        values = ",".join(sorted(usable))
        matches, accounts_digest = query(
            ACCOUNTS, select="nit,count(*) as report_lines", where=f"nit in ({values})",
            group="nit", order="nit", limit=100,
        )
        if any(str(row["nit"]) not in usable for row in matches):
            raise ValueError("Registry returned a nonmatching key")
    return {
        "cohort_n": len(payments[:60]), "contract_n": len(contracts),
        "document_types": dict(types), "distinct_exact_nits": len(usable),
        "with_a_financial_statement": len(matches),
        "financial_statement_lines": sum(int(row["report_lines"]) for row in matches),
        "catalog_update": meta["updated"], "field_names": sorted(meta["fields"]),
        "source_hashes": {"payments": digest, "contracts": contract_digest,
                          "financial_response": accounts_digest},
    }


if __name__ == "__main__":
    print("FINANCIAL_COVERAGE", json.dumps(coverage(), ensure_ascii=True))
