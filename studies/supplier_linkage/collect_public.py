"""Read the registered public supplier pilot on a hosted runner, with no credentials."""
import argparse
from collections import defaultdict
from datetime import date
import hashlib
import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HOST = "https://www.datos.gov.co"
PAY = "uymx-8p3j"
CONTRACT = "jbjy-vk9h"
DELIVERY = "mfmm-jqmq"
ORDER = "fecha_de_emision,id_del_contrato,id_de_pago,numero_de_factura"
WHERE = "fecha_de_emision >= '2025-11-01T00:00:00' AND fecha_de_emision < '2025-12-01T00:00:00'"

def get(url):
    request = Request(url, headers={"User-Agent": "Competition-and-Purpose/1.0 public research", "Accept": "application/json"})
    with urlopen(request, timeout=30) as reply:
        raw = reply.read(5_000_001)
    if len(raw) > 5_000_000:
        raise ValueError("Public query exceeded the registered size limit")
    return json.loads(raw), hashlib.sha256(raw).hexdigest()

def query(dataset, **args):
    return get(f"{HOST}/resource/{dataset}.json?" + urlencode({"$"+k: v for k,v in args.items()}))

def catalog(dataset):
    info, _ = get(f"{HOST}/api/views/{dataset}")
    return {"updated": info.get("rowsUpdatedAt"), "fields": {
        c["fieldName"]: [c["name"], c["dataTypeName"], c.get("description", "")]
        for c in info["columns"] if not c["fieldName"].startswith(":")}}

def lookup(dataset, key, values, fields):
    if not values:
        return [], None
    quoted = ",".join("'" + s.replace("'", "''") + "'" for s in sorted(values))
    rows, digest = query(dataset, select=",".join(fields), where=f"{key} in ({quoted})", order=key, limit=5000)
    if len(rows) == 5000:
        raise ValueError("Linkage result reached its bound")
    return rows, digest

def day(value):
    if not value:
        return None
    return date.fromisoformat(value[:10]).isoformat()

def public_key(value):
    if value is None or str(value).strip().upper() in {"", "0", "N/A", "NO DEFINIDO", "NO DEFINIDA", "SIN DEFINIR"}:
        return None
    return str(value).strip()

def pilot():
    schema = {src: catalog(src) for src in (PAY, CONTRACT, DELIVERY)}
    fields = schema[PAY]["fields"]
    print("PAY_SCHEMA", json.dumps(fields, ensure_ascii=True), flush=True)
    print("DELIVERY_SCHEMA", json.dumps(schema[DELIVERY]["fields"], ensure_ascii=True), flush=True)
    payment_date = next((f for f in ("fecha_real_de_pago","fecha_de_pago","fecha_pago","fecha_real_pago") if f in fields), None)
    if payment_date is None:
        candidates = [f for f,v in fields.items() if "fecha" in f and "pago" in f and "date" in v[1]]
        if len(candidates) == 1:
            payment_date = candidates[0]
    pfields = ["fecha_de_emision","id_del_contrato","id_de_pago","numero_de_factura","fecha_de_recepcion","fecha_de_vencimiento","estado"]
    if payment_date:
        pfields.append(payment_date)
    rows, pay_hash = query(PAY, select=",".join(pfields), where=WHERE, order=ORDER, limit=61)
    key = lambda a: tuple(a.get(f) for f in ORDER.split(","))
    tied = len(rows)>60 and key(rows[59])==key(rows[60])
    if tied:
        raise ValueError("The sampling boundary cuts a tied primary sort key; review the registration")
    cohort = rows[:60]
    ids = {x["id_del_contrato"] for x in cohort if x.get("id_del_contrato")}
    cfields = ["id_contrato","documento_proveedor","tipodocproveedor"]
    contracts, contract_hash = lookup(CONTRACT,"id_contrato",ids,cfields)
    dfields = ["identificadorcontrato","fechadeentregareal","cantidadrecibida","tipoejecucion"]
    dfields = [f for f in dfields if f in schema[DELIVERY]["fields"]]
    if "identificadorcontrato" not in dfields or "fechadeentregareal" not in dfields:
        raise ValueError("Published delivery linkage schema has changed")
    deliveries, delivery_hash = lookup(DELIVERY,"identificadorcontrato",ids,dfields)
    by_contract, by_delivery = defaultdict(list), defaultdict(list)
    for c in contracts:
        by_contract[c["id_contrato"]].append(c)
    for item in deliveries:
        by_delivery[item["identificadorcontrato"]].append(item)
    codes = defaultdict(dict)
    def code(column,value):
        if value is None:
            return None
        return codes[column].setdefault(value,len(codes[column])+1)
    safe = []
    for row in cohort:
        cid = row.get("id_del_contrato")
        matches = by_contract[cid]
        supplier = None
        if len(matches)==1:
            doc = public_key(matches[0].get("documento_proveedor"))
            dtype = public_key(matches[0].get("tipodocproveedor"))
            if doc and dtype:
                supplier = (dtype,doc)
        safe.append({
            "contract":code("contract",cid), "payment":code("payment",public_key(row.get("id_de_pago"))),
            "invoice":code("invoice",public_key(row.get("numero_de_factura"))),
            "supplier":code("supplier",supplier), "contract_matches":len(matches),
            "issue":day(row.get("fecha_de_emision")), "lodged":day(row.get("fecha_de_recepcion")),
            "due":day(row.get("fecha_de_vencimiento")), "buyer_payment":day(row.get(payment_date)),
            "status":row.get("estado"), "execution_row_count":len(by_delivery[cid]),
            "reported_delivery_dates":sorted({v for d in by_delivery[cid] if (v:=day(d.get("fechadeentregareal")))})
        })
    return {"source":"Colombia Compra Eficiente / SECOP II", "cohort_order":ORDER, "cohort_filter":WHERE,
            "right_boundary_tied":tied, "fields":[pfields,cfields,dfields],"buyer_payment_field":payment_date,
            "updates_unix":{k:x["updated"] for k,x in schema.items()}, "hashes":{"payments_including_next":pay_hash,"contracts":contract_hash,"execution":delivery_hash},
            "rows":safe}

def brazil():
    params = {"dataInicial":"20251103","dataFinal":"20251103","pagina":1,"tamanhoPagina":10}
    url = "https://pncp.gov.br/api/consulta/v1/contratos?"+urlencode(params)
    page, digest = get(url)
    rows = page.get("data") or []
    if not rows:
        raise ValueError("No PNCP records returned")
    first = rows[0]
    return {"query":url, "sha256":digest,"returned":len(rows),"fields":sorted(first),
            "control":first.get("numeroControlePNCP"),"supplier_id_present":bool(first.get("niFornecedor")),
            "signed":first.get("dataAssinatura"),"published":first.get("dataPublicacaoPncp")}

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source",choices=["colombia","brazil"])
    source=cli.parse_args().source
    result=pilot() if source=="colombia" else brazil()
    print("SUPPLIER_PROJECTION "+json.dumps(result,ensure_ascii=True,separators=(",",":")))
