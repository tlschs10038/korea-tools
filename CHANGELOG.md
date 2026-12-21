# Changelog

Notable changes to the Korea Tools MCP server (`https://korea-tools.tlschs10038.workers.dev/mcp`) and its companion Global Format Tools server (`https://global-format-tools.tlschs10038.workers.dev/mcp`). The live `GET /` metadata for each server reports the deployed version and tool list; the README is kept in sync with that output (checked by [`scripts/smoke.py`](scripts/smoke.py)).

## Korea Tools

### 0.8.1
- Current release (26 tools). Fixes the three P0 findings of the 2026-12-21 AI audit (`docs/v0.8.1-ai-audit-proposal.md`), plus the P1/P2 items below. Tool names and required arguments are unchanged.
- **Business-day count unified (P0-1)** — `korea_date_calc` `mode: "business_days"` with `end_date` now includes both end dates, matching `korea_holidays` and `dday.business_days` (2026-12-21 to 2026-12-31 → 8, not 7); it returns `inclusive: true`, `counting: "both_endpoints_included"`, `total_days` (inclusive alias of `calendar_days`) and the note `시작일·종료일 모두 포함해 셉니다`. `korea_holidays` and `korea_date_calc` `dday` also return `inclusive`/`counting`. GF `business_days` states it counts both dates and excludes weekends only.
- **Capital gains residence requirement (P0-2)** — `korea_capital_gains_tax` with `houses: 1`, sale ≤ 1.2B KRW and holding ≥ 2 years now checks the residence requirement: with `regulated_area_at_acquisition: true` and `residence_years` < 2 the one-home exemption is not applied (`exemption_assumed: false`, `residence_requirement_required: true`, `residence_requirement_met: false`, `kind: "기본세율"`, taxed, with a warning). With the default `regulated_area_at_acquisition: false` the exemption is still assumed but a warning explains the regulated-area condition; `residence_years` ≥ 2 is tax-free with no warning.
- **Year-end settlement input caps are no longer silent (P0-3)** — `korea_year_end_settlement` echoes `children_9plus_input`, keeps the applied `children_9plus` capped at `dependents - 1`, and adds a warning when capped (`dependents: 1, children_9plus: 1` → `children_9plus: 0` + warning). `monthly_rent_krw` without `rent_months` and `homeless_householder: true` adds a warning that the rent credit was not applied.
- **Other P1/P2 fixes** — `korea_holidays` `from`/`to` now share the date parser (`YYYYMMDD`, `YYYY/MM/DD`, `YYYY.MM.DD`, Korean dates, non-padded dates); `korea_benefit_match` splits comma-joined array items (`["AI,장학금"]` → same 17 matches as the string form) and echoes normalized `interests`; `korea_gift_tax` adds `tax_basis` (`deduction_covers_all` / `below_threshold` / `taxable`), flags `skip_generation_waived_by_parent_deceased`, and warns on `marriage_gift` outside ascendants; `korea_brokerage` adds `statutory_max_fee_krw`, `agreed_rate_clamped`, `applied_reason`; `korea_lease_safety` fixes the non-apartment 126% note and warns on conflicting `region`/`capital_region`; `korea_date_calc` rejects `end_date` before `start_date` and `end_date` with `add_days`, and warns when `add_days` is ignored in `dday`; `korea_deadlines` adds `returned`, `has_more` and `compact: true`; `korea_annual_leave` returns `pay_note` in both directions; `korea_rent_conversion` rejects zero input and adds `direction`; error examples added for out-of-range `korea_holidays` ranges and unknown GF tools; tool descriptions gained cross-tool guidance (income tax ↔ year-end settlement, net salary ↔ grad pay, holidays ↔ date calc ↔ GF business days).
- Regression tests for all of the above are in `scripts/smoke.py` (120 checks).

### 0.8.0
- Added `korea_gift_tax` (증여세: relationship deductions, 10-year aggregation, marriage/childbirth deduction, generation-skipping surcharge, 3% filing credit) and `korea_date_calc` (만 나이, D-day and date difference, business days using the 2026–2027 holiday table, 100/200/1000-day and 1-year milestones).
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

### 0.1.7
- Current release (7 tools). P1/P2 fixes from the same AI audit; tool names and arguments are unchanged.
- Shorter `disclaimer` on validator responses: `Format/checksum only; does not verify existence, issuance, ownership or usability. Inputs are not stored; identifier responses are masked.`
- `hint` fields: `phone_format_validate` invalid inputs say to convert national numbers to E.164 (`KR 010-0000-0000 → +82100000000`); `email_format_validate` with `Name <a@example.com>` says to extract the bare address; unsupported countries on `country_facts` / `postal_format_validate` say to use ISO alpha-2 (`UK → GB`), and on `iban_format_validate` say to use ISO alpha-2 country codes (or `GB` instead of `UK`).
- `country_facts` and `postal_format_validate` accept `UK` and return `country_code: "GB"`; `business_days` returns `inclusive: true`, `counting: "both_endpoints_included"`, and accepts non-padded / dot / slash / compact dates (e.g. `2026-1-5`); `identifier_checksum_validate` `kind` descriptions list the expected lengths.
- Tool descriptions gained cross-tool guidance (`business_days` → Korea Tools `korea_holidays`) and the E.164 conversion note.

### 0.1.6
- 7 tools: `iban_format_validate`, `phone_format_validate`, `postal_format_validate`, `email_format_validate`, `identifier_checksum_validate`, `country_facts`, `business_days`. Format/checksum validation only; inputs are not stored and identifier responses are masked.
- CORS support on the Worker: `OPTIONS` preflight returns 204 with `Access-Control-Allow-Origin: *`, so browser-based clients can call the server directly. Tool list unchanged.

### 0.1.5
- Initial release (7 tools).
