#!/usr/bin/env python3
"""Live smoke test for the Korea Tools MCP server and its companion Global Format Tools.

Checks that the public README (version, tool lists, parameter tables) still matches the
deployed servers, that every tool answers a basic valid call, and that the most common
error paths are reported as MCP tool errors rather than crashes.

Usage:
    python3 scripts/smoke.py

Requires only the Python 3 standard library and network access to the two endpoints.
Exit code 0 means every check passed.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

KT = "https://korea-tools.tlschs10038.workers.dev/mcp"
GF = "https://global-format-tools.tlschs10038.workers.dev/mcp"
HEADERS = {
    "User-Agent": "korea-tools-smoke/1.0",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
}

# At least one valid call per tool (korea_holidays, korea_car_tax, korea_income_tax, korea_gift_tax, korea_date_calc and business_days get two or more).
KT_CALLS = [
    ("korea_deadlines", {}),
    ("korea_deadlines", {"keyword": "장학금", "within_days": 60, "limit": 5}),
    ("korea_net_salary", {"monthly_gross_krw": 3000000}),
    ("korea_income_tax", {"mode": "year_end", "annual_gross_krw": 40000000}),
    ("korea_income_tax", {"mode": "comprehensive", "taxable_income_krw": 30000000, "tax_credit_krw": 500000, "prepaid_tax_krw": 1000000}),
    ("korea_benefit_match", {"profile": "대학원생", "age": 28, "interests": ["AI", "장학금"]}),
    ("korea_car_tax", {"vehicle_type": "ice", "displacement_cc": 1998, "first_registered_year": 2021}),
    ("korea_car_tax", {"vehicle_type": "ev"}),
    ("korea_deadline_digest", {"days": 30}),
    ("korea_holidays", {"year": 2027}),
    ("korea_holidays", {"start_date": "2026-12-21", "end_date": "2026-12-31"}),
    ("korea_vat", {"amount_krw": 1000000}),
    ("korea_property_tax", {"official_price_krw": 500000000, "single_home": True}),
    ("korea_acquisition_tax", {"acquisition_price_krw": 500000000}),
    ("korea_unemployment", {"monthly_wage_krw": 3000000, "age": 30, "insured_years": 3}),
    ("korea_minimum_wage", {"year": 2027}),
    ("korea_severance", {"start_date": "2019-03-02", "end_date": "2026-12-31", "monthly_salary_krw": 3500000}),
    ("korea_annual_leave", {"service_years": 5, "monthly_ordinary_wage_krw": 3000000, "unused_days": 5}),
    ("korea_loan", {"principal_krw": 100000000, "annual_rate_percent": 4.5, "months": 360}),
    ("korea_savings", {"amount_krw": 10000000, "months": 12, "annual_rate_percent": 3.5}),
    ("korea_rent_conversion", {"deposit_krw": 300000000}),
    ("korea_brokerage", {"kind": "lease", "deposit_krw": 300000000}),
    ("korea_marriage_tax_credit", {"marriage_report_year": 2026}),
    ("korea_capital_gains_tax", {"sale_price_krw": 800000000, "acquisition_price_krw": 500000000, "holding_years": 5}),
    ("korea_social_insurance", {"monthly_pay_krw": 3000000}),
    ("korea_year_end_settlement", {"annual_gross_krw": 40000000}),
    ("korea_lease_safety", {"deposit_krw": 300000000, "market_price_krw": 400000000}),
    ("korea_grad_pay", {"monthly_work_krw": 1500000}),
    ("korea_gift_tax", {"gift_amount_krw": 100000000, "relation": "ascendant"}),
    ("korea_gift_tax", {"gift_amount_krw": 300000000, "relation": "ascendant", "skip_generation": True}),
    ("korea_date_calc", {"mode": "man_age", "birth_date": "1995-05-15", "ref_date": "2026-12-21"}),
    ("korea_date_calc", {"mode": "dday", "base_date": "2026-12-21", "target_date": "2026-12-31"}),
    ("korea_date_calc", {"mode": "business_days", "start_date": "2026-12-24", "add_days": 3}),
]
GF_CALLS = [
    ("iban_format_validate", {"iban": "DE89370400440532013000"}),
    ("phone_format_validate", {"phone": "+821081046155"}),
    ("postal_format_validate", {"country_code": "KR", "postal_code": "12000"}),
    ("email_format_validate", {"email": "test@example.com"}),
    ("identifier_checksum_validate", {"kind": "isbn", "value": "9780306406157"}),
    ("country_facts", {"country_code": "KR"}),
    ("business_days", {"start_date": "2026-12-21", "end_date": "2026-12-31"}),
    ("business_days", {"start_date": "2026-12-21", "add_days": 5}),
]
# (tool, arguments, why) — each must come back as an MCP tool error (isError), not an HTTP failure.
KT_ERRORS = [
    ("korea_net_salary", {}, "missing required argument"),
    ("korea_income_tax", {"mode": "bogus"}, "unknown enum value"),
    ("korea_holidays", {"start_date": "2027-02-30", "end_date": "2027-03-02"}, "nonexistent date"),
    ("korea_nonexistent_tool", {}, "unknown tool"),
    ("korea_gift_tax", {"gift_amount_krw": 100000000, "relation": "bogus"}, "unknown enum value"),
    ("korea_date_calc", {"mode": "business_days", "start_date": "2026-01-01", "add_days": 1001}, "range exceeded"),
]
GF_ERRORS = [
    ("business_days", {"start_date": "2027-02-30", "end_date": "2027-03-02"}, "nonexistent date"),
]

failures = []


def check(cond, label, detail=""):
    if cond:
        print("  ok   " + label)
    else:
        print("  FAIL " + label + (" — " + detail if detail else ""))
        failures.append(label + (" — " + detail if detail else ""))
    return cond


def parse_body(body):
    body = body.strip()
    if body.startswith("event:") or body.startswith("data:"):
        for line in body.splitlines():
            if line.startswith("data:"):
                try:
                    return json.loads(line[5:].strip())
                except ValueError:
                    pass
    return json.loads(body)


def rpc(url, payload, timeout=40):
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=HEADERS, method="POST")
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, int((time.time() - t0) * 1000), parse_body(r.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        return e.code, int((time.time() - t0) * 1000), parse_body(e.read().decode("utf-8", "replace"))


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": HEADERS["User-Agent"]})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def call(url, name, args):
    http, ms, j = rpc(url, {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": args}})
    result = j.get("result") or {}
    text = ""
    if isinstance(result.get("content"), list) and result["content"]:
        text = result["content"][0].get("text", "")
    is_error = bool(result.get("isError")) or ("error" in j)
    return {"http": http, "ms": ms, "is_error": is_error, "text": text, "raw": j}


def top_params(cell):
    """Backticked top-level parameter names in a README table cell (outside parentheses)."""
    out, depth, i = [], 0, 0
    while i < len(cell):
        ch = cell[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == "`" and depth == 0:
            j = cell.find("`", i + 1)
            if j == -1:
                break
            tok = cell[i + 1:j]
            if re.fullmatch(r"[a-z0-9_]+", tok):
                out.append(tok)
            i = j + 1
            continue
        i += 1
    return out


def table_rows(text, heading):
    sec = text.split(heading, 1)[1]
    rows = []
    for line in sec.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\s\|\s", line.strip().strip("|"))]
            m = re.match(r"`([a-z0-9_]+)`", cells[0]) if cells else None
            if m and len(cells) >= 2:
                rows.append((m.group(1), cells))
        elif rows and not line.strip():
            break
    return rows


def live_tools(url):
    http, _, j = rpc(url, {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}})
    if http != 200:
        return http, {}
    tools = ((j.get("result") or {}).get("tools")) or []
    return http, {t["name"]: t for t in tools}


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    readme = open(os.path.join(root, "README.md"), encoding="utf-8").read()

    print("README vs server metadata")
    m = re.search(r"^- Version: (\S+) \((\d+) tools\)", readme, re.M)
    kt_ver = m.group(1) if m else None
    kt_num = int(m.group(2)) if m else None
    gf_sec = readme.split("## Companion MCP: Global Format Tools", 1)[1]
    mg = re.search(r"^- Version: (\S+) \((\d+) tools\)", gf_sec, re.M)
    gf_ver = mg.group(1) if mg else None
    gf_num = int(mg.group(2)) if mg else None
    kt_rows = table_rows(readme, "## Tools (")
    gf_rows = table_rows(readme, "## Companion MCP: Global Format Tools")
    kt_meta = get_json(KT.replace("/mcp", "/"))
    gf_meta = get_json(GF.replace("/mcp", "/"))
    check(kt_ver == kt_meta.get("version"), "README Korea Tools version matches server", f"{kt_ver} vs {kt_meta.get('version')}")
    check(gf_ver == gf_meta.get("version"), "README Global Format Tools version matches server", f"{gf_ver} vs {gf_meta.get('version')}")
    check(len(kt_rows) == kt_num and sorted(r[0] for r in kt_rows) == sorted(kt_meta.get("tools", [])), "README Korea Tools list matches metadata")
    check(len(gf_rows) == gf_num and sorted(r[0] for r in gf_rows) == sorted(gf_meta.get("tools", [])), "README Global Format Tools list matches metadata")

    print("tools/list schema vs README parameter table")
    _, kt_live = live_tools(KT)
    _, gf_live = live_tools(GF)
    check(len(kt_live) == kt_num, f"Korea Tools tools/list count = {kt_num}", str(len(kt_live)))
    check(len(gf_live) == gf_num, f"Global Format Tools tools/list count = {gf_num}", str(len(gf_live)))
    check(sorted(kt_live) == sorted(r[0] for r in kt_rows), "Korea Tools names match README")
    check(sorted(gf_live) == sorted(r[0] for r in gf_rows), "Global Format Tools names match README")

    param_sec = readme.split("## Parameters", 1)[1].split("## Notes", 1)[0]
    rows = {}
    for line in param_sec.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\s\|\s", line.strip().strip("|"))]
            mm = re.match(r"`([a-z0-9_]+)`", cells[0]) if cells else None
            if mm and len(cells) == 3:
                rows[mm.group(1)] = (cells[1], cells[2])
    schema_bad = []
    for name, t in kt_live.items():
        if name not in rows:
            schema_bad.append(name + ": no parameter row")
            continue
        req_s, opt_s = rows[name]
        props = (t.get("inputSchema") or {}).get("properties") or {}
        req = (t.get("inputSchema") or {}).get("required") or []
        doc_req = [] if req_s == "—" else top_params(req_s)
        doc_opt = [] if opt_s == "—" else top_params(opt_s)
        if set(doc_req) != set(req):
            schema_bad.append(f"{name}: required doc={doc_req} live={req}")
        if set(props) != set(doc_req) | set(doc_opt):
            schema_bad.append(f"{name}: parameter set differs")
        rowtext = req_s + " " + opt_s
        for p, sp in props.items():
            for v in sp.get("enum", []):
                if f"`{v}`" not in rowtext:
                    schema_bad.append(f"{name}.{p}: enum {v} not documented")
            if "default" in sp:
                dv = sp["default"]
                dvs = "true" if dv is True else "false" if dv is False else str(dv)
                if not re.search(r"(default|def)\s*`?" + re.escape(dvs) + r"`?", rowtext, re.I):
                    schema_bad.append(f"{name}.{p}: default {dvs} not documented")
    check(not schema_bad, "Korea Tools schema matches README parameter table", "; ".join(schema_bad[:5]))
    gf_missing = [name for name in gf_live if f"`{name}`" not in gf_sec]
    check(not gf_missing, "Global Format Tools tools documented in README", ", ".join(gf_missing))

    print("valid calls")
    for name, args in KT_CALLS:
        r = call(KT, name, args)
        ok = r["http"] == 200 and not r["is_error"]
        receipt = None
        if ok:
            try:
                receipt = json.loads(r["text"]).get("receipt")
            except ValueError:
                ok = False
        ok = ok and isinstance(receipt, dict) and str(receipt.get("id", "")).startswith("kt-") and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(receipt.get("as_of", "")))
        check(ok, f"{name} {json.dumps(args, ensure_ascii=False)} -> receipt", r["text"][:120].replace("\n", " "))
    for name, args in GF_CALLS:
        r = call(GF, name, args)
        ok = r["http"] == 200 and not r["is_error"] and bool(r["text"])
        check(ok, f"{name} {json.dumps(args, ensure_ascii=False)}", r["text"][:120].replace("\n", " "))

    print("error handling")
    for name, args, why in KT_ERRORS:
        r = call(KT, name, args)
        check(r["http"] == 200 and r["is_error"] and "Error" in r["text"], f"{name} — {why} returns a tool error", r["text"][:120].replace("\n", " "))
    for name, args, why in GF_ERRORS:
        r = call(GF, name, args)
        check(r["http"] == 200 and r["is_error"] and "Error" in r["text"], f"{name} — {why} returns a tool error", r["text"][:120].replace("\n", " "))
    recovery = call(KT, "korea_vat", {"amount_krw": 1000000})
    check(recovery["http"] == 200 and not recovery["is_error"], "server still answers after an error")

    print()
    if failures:
        print(f"FAILED: {len(failures)} check(s)")
        return 1
    print(f"OK: {len(KT_CALLS)} Korea Tools calls, {len(GF_CALLS)} Global Format Tools calls, "
          f"{len(KT_ERRORS) + len(GF_ERRORS)} error cases, schema and README checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
