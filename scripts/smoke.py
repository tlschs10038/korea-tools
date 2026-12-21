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

# --- AI-mistake regression tests (added in the 2026-12-21 AI audit) ---
# Inputs a model commonly sends by mistake that the servers are expected to normalize and answer.
KT_AI_OK = [
    ("korea_holidays", {"start_date": "20261221", "end_date": "20261231"}, "compact dates on start_date/end_date"),
    ("korea_holidays", {"start_date": "2026/12/21", "end_date": "2026/12/31"}, "slash dates"),
    ("korea_holidays", {"start_date": "2026년 12월 21일", "end_date": "2026년 12월 31일"}, "Korean dates"),
    ("korea_severance", {"start_date": "2019/03/02", "end_date": "20261231", "monthly_salary_krw": 3500000}, "slash and compact dates"),
    ("korea_date_calc", {"mode": "MAN_AGE", "birth_date": "19950515", "ref_date": "20261221"}, "uppercase enum + compact dates"),
    ("korea_date_calc", {"mode": "dday", "base_date": "2026/12/21", "target_date": "2026.12.31"}, "slash and dot dates"),
    ("korea_net_salary", {"monthly_gross_krw": "3,000,000"}, "comma numeric string"),
    ("korea_net_salary", {"monthly_gross_krw": "₩3,000,000"}, "won sign"),
    ("korea_net_salary", {"monthly_gross_krw": "3e6"}, "scientific notation string"),
    ("korea_net_salary", {"monthly_gross_krw": 3000000, "dependents": "2", "tax_free_meal_krw": "200,000"}, "numeric strings for integer and amount"),
    ("korea_net_salary", {"monthly-gross-krw": 3000000}, "kebab-case argument key"),
    ("korea_income_tax", {"mode": "YEAR_END", "annual_gross_krw": 40000000}, "uppercase enum"),
    ("korea_car_tax", {"vehicle_type": "EV"}, "uppercase enum"),
    ("korea_gift_tax", {"gift_amount_krw": "100,000,000", "relation": "ASCENDANT"}, "comma amount + uppercase enum"),
    ("korea_property_tax", {"official_price_krw": 500000000, "single_home": "yes"}, "yes as boolean"),
    ("korea_loan", {"principal_krw": 100000000, "annual_rate_percent": "4.5%", "months": "360"}, "percent sign and numeric string"),
    ("korea_benefit_match", {"interests": "AI,장학금"}, "comma-separated interests string"),
]
GF_AI_OK = [
    ("identifier_checksum_validate", {"kind": "ISBN", "value": "978-0-306-40615-7"}, "uppercase enum + hyphenated ISBN"),
    ("country_facts", {"country_code": "kr"}, "lowercase country code"),
    ("postal_format_validate", {"country_code": "KOR", "postal_code": "12000"}, "alpha-3 country code"),
    ("business_days", {"start_date": "20261221", "end_date": "20261231"}, "compact dates"),
    ("iban_format_validate", {"iban": "de89 3704 0044 0532 0130 00"}, "lowercase + spaces"),
]

# (tool, args, [required substrings], why) — errors an agent can fix itself in one retry.
# Every entry except unknown-tool must also carry an example marker (예:/Ex:/Example:).
KT_AI_ERRORS = [
    ("korea_net_salary", {"monthly_gross_krw": "300만원"}, ["숫자이어야 합니다", "예:"], "Korean-unit string gives type, example"),
    ("korea_net_salary", {"monthly_gross_krw": 3000000, "gross": 3000000}, ["쓸 수 있는 인자: monthly_gross_krw, dependents, tax_free_meal_krw"], "unknown argument lists allowed arguments"),
    ("korea_net_salary", {"monthly_gross_krw": -1}, ["허용 범위: 1~1000000000000000"], "range error shows allowed range"),
    ("korea_income_tax", {"mode": "연말정산", "annual_gross_krw": 40000000}, ["가능한 값: year_end | comprehensive"], "Korean enum label lists allowed values"),
    ("korea_car_tax", {"vehicle_type": "전기차"}, ["가능한 값: ice | ev"], "enum error lists values"),
    ("korea_gift_tax", {"gift_amount_krw": 100000000, "relation": "parent"}, ["spouse | ascendant | descendant | relative | other"], "enum error lists values"),
    ("korea_holidays", {"from": "20261221", "to": "20261231"}, ["YYYY-MM-DD"], "from/to reject compact dates with the expected format"),
    ("korea_date_calc", {"mode": "business_days", "start_date": "2026-12-24", "end_date": "2026-12-31", "add_days": 3}, ["하나만", "예:"], "end_date and add_days together is rejected"),
    ("korea_date_calc", {"mode": "man_age", "birth_date": "2030-01-01", "ref_date": "2026-12-21"}, ["미래", "예:"], "future birth_date is rejected with an example"),
    ("korea_brokerage", {}, ["거래금액이 0입니다", "예:"], "empty brokerage explains what to pass"),
    ("korea_grad_pay", {}, ["하나 이상이 필요합니다", "예:"], "empty grad_pay explains what to pass"),
]
GF_AI_ERRORS = [
    ("business_days", {"start_date": "2026-12-21"}, ["Provide end_date or add_days", "Ex:"], "missing end_date/add_days"),
    ("business_days", {"start_date": "2026-12-21", "add_days": 400}, ["-366 and 366"], "range error"),
    ("identifier_checksum_validate", {"kind": "iban", "value": "DE89370400440532013000"}, ["isin, lei, gtin, isbn"], "enum error lists values"),
    ("iban_format_validate", {"account": "DE89370400440532013000"}, ["Allowed: iban"], "unknown argument lists allowed"),
    ("country_facts", {"country_code": "South Korea"}, ["too long", "Ex:"], "country name explains the code format"),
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
        parsed = None
        if ok:
            try:
                parsed = json.loads(r["text"])
            except ValueError:
                ok = False
        receipt = parsed.get("receipt") if isinstance(parsed, dict) else None
        ok = ok and isinstance(receipt, dict) and str(receipt.get("id", "")).startswith("kt-") and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(receipt.get("as_of", "")))
        # every successful result carries note + source_page (response contract)
        ok = ok and isinstance(parsed, dict) and isinstance(parsed.get("note"), str) and bool(parsed.get("note")) and str(parsed.get("source_page", "")).startswith("https://")
        check(ok, f"{name} {json.dumps(args, ensure_ascii=False)} -> receipt, note, source_page", r["text"][:120].replace("\n", " "))
    for name, args in GF_CALLS:
        r = call(GF, name, args)
        ok = r["http"] == 200 and not r["is_error"] and bool(r["text"])
        parsed = None
        if ok:
            try:
                parsed = json.loads(r["text"])
            except ValueError:
                ok = False
        ok = ok and isinstance(parsed, dict) and parsed.get("status") in ("ok", "valid_format") and bool(parsed.get("data_version")) and bool(parsed.get("disclaimer"))
        if ok and name in ("iban_format_validate", "phone_format_validate", "postal_format_validate", "email_format_validate", "identifier_checksum_validate"):
            ok = ok and isinstance(parsed.get("valid_format"), bool)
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

    print("AI-mistake inputs normalized")
    for name, args, why in KT_AI_OK:
        r = call(KT, name, args)
        ok = r["http"] == 200 and not r["is_error"]
        try:
            parsed = json.loads(r["text"]) if ok else None
            ok = ok and isinstance(parsed, dict) and isinstance(parsed.get("note"), str) and isinstance(parsed.get("receipt"), dict)
        except ValueError:
            ok = False
        check(ok, f"{name} — {why}", r["text"][:120].replace("\n", " "))
    for name, args, why in GF_AI_OK:
        r = call(GF, name, args)
        ok = r["http"] == 200 and not r["is_error"]
        try:
            parsed = json.loads(r["text"]) if ok else None
            ok = ok and isinstance(parsed, dict) and parsed.get("status") in ("ok", "valid_format")
        except ValueError:
            ok = False
        check(ok, f"GF {name} — {why}", r["text"][:120].replace("\n", " "))

    print("AI-mistake errors are self-correcting")
    for label, url, cases in (("KT", KT, KT_AI_ERRORS), ("GF", GF, GF_AI_ERRORS)):
        for name, args, needles, why in cases:
            r = call(url, name, args)
            ok = r["http"] == 200 and r["is_error"]
            for needle in needles:
                if needle not in r["text"]:
                    ok = False
            example = ("예:" in r["text"]) or ("Ex:" in r["text"]) or ("Example:" in r["text"])
            ok = ok and example
            check(ok, f"{label} {name} — {why}", r["text"][:140].replace("\n", " "))
    missing_needles = [
        ("korea_net_salary", {}), ("korea_income_tax", {"mode": "bogus"}), ("korea_holidays", {"start_date": "2027-02-30", "end_date": "2027-03-02"}),
        ("korea_gift_tax", {"gift_amount_krw": 100000000, "relation": "bogus"}), ("korea_date_calc", {"mode": "business_days", "start_date": "2026-01-01", "add_days": 1001}),
    ]
    for name, args in missing_needles:
        r = call(KT, name, args)
        has_example = ("예:" in r["text"]) or ("Ex:" in r["text"]) or ("Example:" in r["text"])
        check(r["is_error"] and has_example, f"{name} error carries an example call")
    r = call(GF, "business_days", {"start_date": "2027-02-30", "end_date": "2027-03-02"})
    check(r["is_error"] and "Ex:" in r["text"], "GF error carries an example call")

    print("response contract and cross-tool conventions")
    a = call(KT, "korea_vat", {"amount_krw": 1000000})
    b = call(KT, "korea_vat", {"amount_krw": 1000000})
    ida = json.loads(a["text"]).get("receipt", {}).get("id") if not a["is_error"] else None
    idb = json.loads(b["text"]).get("receipt", {}).get("id") if not b["is_error"] else None
    check(ida and ida == idb, "same input returns the same receipt id", f"{ida} vs {idb}")
    r = call(KT, "korea_income_tax", {"mode": "comprehensive", "taxable_income_krw": 30000000})
    d = json.loads(r["text"]) if not r["is_error"] else {}
    check(d.get("balance_krw") is None and isinstance(d.get("warnings"), list) and len(d.get("warnings", [])) > 0, "income_tax without prepaid: balance null + warnings")
    r = call(KT, "korea_year_end_settlement", {"annual_gross_krw": 40000000})
    d = json.loads(r["text"]) if not r["is_error"] else {}
    check(d.get("balance_krw") is None and bool(d.get("balance_meaning")), "year_end without prepaid: balance null + balance_meaning")
    r = call(KT, "korea_deadlines", {})
    d = json.loads(r["text"]) if not r["is_error"] else {}
    check(isinstance(d.get("items"), list) and len(d["items"]) <= 20 and d.get("total_matched", 0) >= len(d["items"]), "deadlines default: items <= limit, total_matched >= items")
    r = call(KT, "korea_date_calc", {"mode": "business_days", "start_date": "2026-12-24", "end_date": "2026-12-31"})
    d = json.loads(r["text"]) if not r["is_error"] else {}
    check("시작일 제외" in str(d.get("note", "")), "date_calc business_days note documents start-date exclusion")
    r = call(KT, "korea_holidays", {"start_date": "2026-12-21", "end_date": "2026-12-31"})
    d = json.loads(r["text"]) if not r["is_error"] else {}
    check(d.get("total_days") == 11 and d.get("business_days") == 8, "holidays business_days includes both end dates (11 days -> 8)")
    r = call(GF, "email_format_validate", {"email": "not-an-email"})
    d = json.loads(r["text"]) if not r["is_error"] else {}
    check(not r["is_error"] and d.get("status") == "invalid_format" and d.get("valid_format") is False and bool(d.get("reason")), "GF invalid input is a normal result with valid_format false")
    r = call(GF, "iban_format_validate", {"iban": "DE89370400440532013000"})
    check(not r["is_error"] and "DE89370400440532013000" not in r["text"] and "********" in r["text"], "GF identifier responses are masked")
    r = call(GF, "country_facts", {"country_code": "ZZ"})
    d = json.loads(r["text"]) if not r["is_error"] else {}
    check(d.get("status") == "unsupported_country" and d.get("valid_format") is False, "GF unsupported country is reported in the result")
    r = rpc(KT, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "smoke", "version": "1"}}})[2]
    res = r.get("result") or {}
    check(res.get("protocolVersion") == "2025-06-18" and (res.get("serverInfo") or {}).get("version") == kt_meta.get("version"), "initialize negotiates protocol and matches server version")
    r = call(KT, "korea_nonexistent_tool", {})
    check(r["is_error"] and "Available:" in r["text"] and all(t in r["text"] for t in ("korea_deadlines", "korea_date_calc", "korea_gift_tax")), "unknown tool lists available tools")
    r = call(GF, "validate_iban", {"iban": "DE89370400440532013000"})
    check(r["is_error"] and "Available:" in r["text"] and "iban_format_validate" in r["text"], "GF unknown tool lists available tools")

    print("AI docs contract")
    for heading in ("## AI quick tool selection", "## AI calling conventions and recovery", "## Response fields and units", "## Cross-tool cautions"):
        check(heading in readme, f"README has section: {heading}")
    sel = readme.split("## AI quick tool selection", 1)[1].split("\n## ", 1)[0] if "## AI quick tool selection" in readme else ""
    missing = [name for name in list(kt_live) + list(gf_live) if f"`{name}`" not in sel]
    check(not missing, "quick selection table covers all live tools", ", ".join(missing[:5]))

    print()
    if failures:
        print(f"FAILED: {len(failures)} check(s)")
        return 1
    print(f"OK: {len(KT_CALLS)} Korea Tools calls, {len(GF_CALLS)} Global Format Tools calls, "
          f"{len(KT_ERRORS) + len(GF_ERRORS)} error cases, {len(KT_AI_OK) + len(GF_AI_OK)} normalized AI-mistake inputs, "
          f"{len(KT_AI_ERRORS) + len(GF_AI_ERRORS)} self-correcting error messages, "
          f"response-contract, protocol, schema and README checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
