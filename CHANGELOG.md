# Changelog

Notable changes to the Korea Tools MCP server (`https://korea-tools.tlschs10038.workers.dev/mcp`) and its companion Global Format Tools server (`https://global-format-tools.tlschs10038.workers.dev/mcp`). The live `GET /` metadata for each server reports the deployed version and tool list; the README is kept in sync with that output (checked by [`scripts/smoke.py`](scripts/smoke.py)).

## Korea Tools

### 0.8.0
- Current release (26 tools): added `korea_gift_tax` (증여세: relationship deductions, 10-year aggregation, marriage/childbirth deduction, generation-skipping surcharge, 3% filing credit) and `korea_date_calc` (만 나이, D-day and date difference, business days using the 2026–2027 holiday table, 100/200/1000-day and 1-year milestones).
- `korea_holidays` now includes the 2026-06-03 local election day (2026: 22 days, 2027: 24 days) to match the web holiday table.
- CORS support on the Worker: `OPTIONS` preflight returns 204 with `Access-Control-Allow-Origin: *` and `Access-Control-Allow-Headers` including `Mcp-Protocol-Version` and `Mcp-Session-Id`, so browser-based clients can call the server directly.

### 0.7.4
- Deadline, benefit, tax, wage, housing, loan/savings, social insurance, lease safety, and graduate student pay tools, with a receipt on every result.

### 0.7.3
- Per-result decision receipt (`receipt` `{id, as_of}`) with `note` and `source_page` for citation.

### 0.7.2
- Argument recovery improvements (full-width digits, `₩`/`KRW`, underscores, leading `+`, scientific notation, yes/y/1 booleans, Korean dates, comma-separated interests), clearer tool selection, and explicit nearest-deadline sorting for `korea_deadlines`.

### 0.7.1
- Argument recovery improvements and clearer tool descriptions.

### 0.7.0
- Expanded to 24 tools: added `korea_loan`, `korea_savings`, `korea_rent_conversion`, `korea_brokerage`, `korea_marriage_tax_credit`, `korea_capital_gains_tax`, `korea_social_insurance`, `korea_year_end_settlement`, `korea_lease_safety`, and `korea_grad_pay`.

### 0.6.1
- Hardened validation and AI-facing metadata: strict `YYYY-MM-DD` date validation for `korea_holidays` and `korea_severance` (nonexistent dates such as 2027-02-30 are rejected; business-day counts are limited to 2026–2027), schema `minimum`/`maximum`/`default` and `category` enum in `tools/list`, error messages with example calls, `initialize` protocol negotiation with server instructions, and a `closing_31_to_90d` bucket in `korea_deadline_digest`.

### 0.6.0
- Added `korea_severance` and `korea_annual_leave` (14 tools total).

### 0.5.0
- Added `korea_property_tax`, `korea_acquisition_tax`, `korea_unemployment`, and `korea_minimum_wage` (12 tools total).

### 0.4.0
- Added `korea_holidays` and `korea_vat` (8 tools total).

### 0.3.1
- KST date handling, deadline data deduplication (41 → 35 entries), and stricter input validation.

### 0.3.0
- Added `korea_deadline_digest` (6 tools total), examples in tool descriptions, and `days_left` / `next_action` in deadline results.

## Global Format Tools (companion)

### 0.1.6
- Current release (7 tools): `iban_format_validate`, `phone_format_validate`, `postal_format_validate`, `email_format_validate`, `identifier_checksum_validate`, `country_facts`, `business_days`. Format/checksum validation only; inputs are not stored and identifier responses are masked.
- CORS support on the Worker: `OPTIONS` preflight returns 204 with `Access-Control-Allow-Origin: *`, so browser-based clients can call the server directly. Tool list unchanged.

### 0.1.5
- Initial release (7 tools).
