# Korea Tools

Korea Tools MCP server — a remote Model Context Protocol (MCP) server providing practical Korean calculators and data tools for AI assistants: contest/grant deadlines, benefit matching, net salary, income/year-end/capital-gains/marriage tax, car/property/acquisition tax, unemployment benefit, minimum wage, severance pay, annual leave, holidays/business days, VAT, loan, savings, rent conversion, brokerage fee, social insurance, jeonse lease safety, graduate student pay, gift tax, and age/D-day/business-day date calculations.

- Version: 0.8.18 (26 tools)
- Remote MCP endpoint: https://korea-tools.tlschs10038.workers.dev/mcp
- Companion MCP: Global Format Tools — https://global-format-tools.tlschs10038.workers.dev/mcp (v0.1.22, 7 tools)
- Transport: Streamable HTTP (stateless JSON-RPC 2.0)
- Auth: none — free, no sign-up
- MCP Registry: `io.github.tlschs10038/korea-tools` (latest published entry: 0.8.17; the live endpoint is 0.8.18)
- Data source: https://tlschs10038.github.io/ (deadline feed last verified: 2026-12-24)
- License: [MIT](LICENSE)
- Repository: https://github.com/tlschs10038/korea-tools
- Changelog: [CHANGELOG.md](CHANGELOG.md)
- Live smoke test: `python3 scripts/smoke.py` (checks this README against both live servers)

## Tools (26)

| Tool | Description |
| --- | --- |
| `korea_deadlines` | Find upcoming Korean contest, grant, and developer-benefit deadlines with source links (`days_left`, `next_action`), sorted by nearest deadline. Past deadlines are excluded; rolling items can be included. `returned` and `has_more` show whether `limit` cut the list; `compact: true` returns only `title`, `deadline`, and `url`. |
| `korea_net_salary` | Calculate 2026 Korean monthly net (take-home) salary from gross pay (four social insurances and income tax). |
| `korea_income_tax` | Estimate Korean income tax: year-end settlement (`year_end`) or comprehensive income tax (`comprehensive`, with local income tax and prepaid tax deduction). No special credits — for card/rent/child credits and refunds use `korea_year_end_settlement`. |
| `korea_benefit_match` | Match a profile (student, graduate student, developer, founder, youth, small business owner, researcher; interests; age) to Korean grants, contests, and developer benefits as keyword-based candidates, not an eligibility decision. `interests` accepts an array, a comma-separated string, or comma-joined array items (split and echoed as `interests`). |
| `korea_car_tax` | Calculate annual Korean automobile tax for a private passenger car (displacement brackets, vehicle-age reduction, local education tax, January prepayment discount, EV/hydrogen flat rate). |
| `korea_deadline_digest` | Weekly/monthly digest of Korean contest, grant, and developer-benefit deadlines grouped by urgency (`closing_within_7d`, `closing_8_to_14d`, `closing_15_to_30d`, `closing_31_to_90d`, `rolling_no_deadline`), with counts and top items per bucket. The window runs from 1 to 90 days (`days`, default 30). |
| `korea_holidays` | List Korean public holidays for 2026–2027 (including substitute holidays and the 2026-06-03 local election day) or count business days between two dates. Business-day counts include both the start and end dates (`inclusive: true`, `counting: "both_endpoints_included"`), and are limited to the 2026-01-01–2027-12-31 range. Dates must be real calendar dates; `from`/`to` and `start_date`/`end_date` share the same date normalization. Temporary holidays are not included. |
| `korea_vat` | Calculate Korean VAT (10%) from a supply amount or reverse-calculate it from a total (general taxation simple calculation). |
| `korea_property_tax` | Estimate 2026 Korean housing property tax (재산세) from the official assessed price (공시가격), with the single-home ratio/rate special case, urban-area tax, local education tax, and July/September installments. |
| `korea_acquisition_tax` | Estimate Korean housing acquisition tax (주택 취득세) for an individual or corporate purchase: 1–3% basic rate formula, 8%/12% multi-home heavy rates, local education tax, rural special tax over 85 m², and a 12% corporation rate. |
| `korea_unemployment` | Estimate 2026 Korean unemployment benefit (실업급여 구직급여): daily amount with cap/floor, benefit days by age and insured years, and total. Eligibility itself is not judged. |
| `korea_minimum_wage` | Korean minimum wage for 2026 (10,320 KRW) and 2027 (10,700 KRW) and weekly holiday pay (최저임금·주휴수당) with monthly conversion. |
| `korea_severance` | Estimate Korean statutory severance pay (퇴직금) and retirement income tax (퇴직소득세, net after tax) from hire date, last working day, and monthly salary. |
| `korea_annual_leave` | Calculate Korean statutory annual leave days (연차, 근로기준법 제60조) from years of service and attendance rate, plus unused-leave pay (연차수당) when ordinary wage and unused days are given. `pay_note` explains what is missing in either direction. |
| `korea_loan` | Loan repayment schedule (대출 상환): equal payment (`equal`), equal principal (`principal`), or bullet (`bullet`), with monthly payment, total interest, and yearly schedule. |
| `korea_savings` | Estimate deposit or installment savings maturity after 15.4% interest income tax (예금·적금 만기), with simple or monthly compound interest and an optional pre-tax view. |
| `korea_rent_conversion` | Convert a Korean jeonse deposit to monthly rent and back (전월세 전환율·법정 상한), with a legal cap check. `direction` names the conversion; a zero deposit with no monthly rent is an error. |
| `korea_brokerage` | Calculate the Korean housing brokerage fee cap (부동산 중개보수 상한) for a sale or lease, with an optional agreed rate within the cap and VAT. `statutory_max_fee_krw` is the bracket ceiling (alias `fee_cap_krw`), and `agreed_rate_clamped` / `applied_reason` show when an agreed rate was cut to the cap. |
| `korea_marriage_tax_credit` | Estimate the Korean marriage tax credit (혼인세액공제, 2024–2026 filings, up to 500,000 KRW per spouse, one-time per lifetime). |
| `korea_capital_gains_tax` | Simplified Korean housing capital gains tax estimate (양도소득세 간이, not tax advice). With one house, sale ≤ 1.2B KRW and holding ≥ 2 years, the one-home exemption is applied only when the residence requirement is met or not required (regulated area at acquisition); `exemption_assumed`, `residence_requirement_required`, `residence_requirement_met`, `kind` and `warnings[]` state which assumption was used. |
| `korea_social_insurance` | Korean four major insurance premiums only, worker + employer (4대보험료만, 산재 제외). Take-home pay: `korea_net_salary`. |
| `korea_year_end_settlement` | Detailed simplified Korean year-end settlement with credit card, debit/cash receipt, traditional market, public transit, pension/IRP, rent, child, and housing-subscription credits (연말정산 간이 상세·환급). `children_9plus` is capped at `dependents - 1` and echoed as `children_9plus_input`, with a warning when capped; the rent credit needs `rent_months` and `homeless_householder: true` (a warning says so otherwise). |
| `korea_lease_safety` | Simplified jeonse safety ratios and HUG numeric criteria, including the official-price 126% rule for non-apartments (전세 보증금 위험·안전진단 간이, not a guarantee). The 126% note names the missing input when `official_price_krw` is not given; a conflicting `region` and `capital_region` adds a warning. |
| `korea_grad_pay` | Simplified Korean graduate student pay: work, other (8.8% withholding), and exempt scholarship income, withholding, May settlement, and EITC estimate (대학원생 인건비·연구비 간이). |
| `korea_gift_tax` | Estimate Korean gift tax (증여세) from the gift amount and relationship: relationship deductions, 10-year aggregation, marriage/childbirth deduction, generation-skipping surcharge, and 3% on-time filing credit. `tax_basis` (`deduction_covers_all`, `below_threshold`, `taxable`) explains `no_tax`; ignored flags such as `marriage_gift` on a non-ascendant or a deceased parent add `warnings[]`. |
| `korea_date_calc` | Korean age (만 나이), D-day and date difference, and business days using the 2026–2027 Korean public holiday table (including the 2026-06-03 local election day), with 100/200/1000-day and 1-year milestones. `business_days` with `end_date` now includes both dates like `korea_holidays`; `end_date` and `add_days` are alternatives, and `end_date` before `start_date` is an error. |

## AI quick tool selection

If an agent only sees `tools/list` names, descriptions, and schemas, use this table to pick the tool from the user's question. Every tool is listed once. Names with `GF` are on the companion Global Format Tools server.

| Ask | Use | Not | Why |
| --- | --- | --- | --- |
| Contest/grant deadline list (공모전·지원금 마감 목록) | `korea_deadlines` | `korea_deadline_digest`, `korea_benefit_match` | plain list sorted by nearest deadline |
| This week/month deadline briefing (마감 브리핑·요약) | `korea_deadline_digest` | `korea_deadlines` | urgency buckets with counts |
| Grants/contests that fit a profile (프로필 맞춤 후보) | `korea_benefit_match` | `korea_deadlines` | keyword candidates, not an eligibility decision |
| Monthly take-home pay (월 실수령액) | `korea_net_salary` | `korea_social_insurance`, `korea_income_tax` | salary after insurance and income tax in one call |
| Four major insurance premiums only (4대보험료만) | `korea_social_insurance` | `korea_net_salary` | worker + employer, no income tax, industrial accident excluded |
| Year-end settlement refund with card/rent/child credits (연말정산 간이 상세·환급) | `korea_year_end_settlement` | `korea_income_tax` | detailed credits and balance |
| Simple year-end or comprehensive income tax (연말정산·종합소득세 세액) | `korea_income_tax` | `korea_year_end_settlement` | `mode` `year_end` or `comprehensive` |
| Graduate student stipend / 인건비 withholding | `korea_grad_pay` | `korea_net_salary` | work / other income / exempt scholarship split |
| Car tax (자동차세) | `korea_car_tax` | — | displacement brackets, EV flat rate, January prepayment |
| Housing property tax (재산세) | `korea_property_tax` | `korea_acquisition_tax` | annual holding tax from official price |
| Home purchase tax (취득세) | `korea_acquisition_tax` | `korea_property_tax` | one-time tax on purchase |
| VAT (부가가치세) | `korea_vat` | — | 10% supply or reverse from total |
| Capital gains tax (양도소득세) | `korea_capital_gains_tax` | `korea_acquisition_tax` | simplified housing sale estimate |
| Gift tax (증여세) | `korea_gift_tax` | — | relationship deductions, aggregation, surcharge |
| Marriage tax credit (혼인세액공제) | `korea_marriage_tax_credit` | — | 2024–2026 marriages, up to 500,000 KRW per spouse |
| Severance pay + retirement tax (퇴직금·퇴직소득세) | `korea_severance` | `korea_annual_leave` | pay and after-tax amount |
| Annual leave days / unused-leave pay (연차·연차수당) | `korea_annual_leave` | `korea_severance` | leave days and pay |
| Unemployment benefit (실업급여) | `korea_unemployment` | `korea_net_salary` | daily amount, benefit days, total |
| Minimum wage / weekly holiday pay (최저임금·주휴수당) | `korea_minimum_wage` | `korea_net_salary` | 2026/2027 rates and monthly conversion |
| Loan repayment schedule (대출 상환) | `korea_loan` | `korea_savings` | equal / equal principal / bullet |
| Deposit or installment savings maturity (예금·적금) | `korea_savings` | `korea_loan` | after 15.4% interest tax |
| Jeonse ↔ monthly rent conversion (전월세 전환) | `korea_rent_conversion` | `korea_brokerage` | conversion amount and legal cap |
| Brokerage fee cap (중개보수 상한) | `korea_brokerage` | `korea_rent_conversion` | fee cap, not conversion |
| Jeonse safety check (전세 안전진단) | `korea_lease_safety` | `korea_rent_conversion` | ratios and HUG numeric criteria |
| Korean public holidays / inclusive business-day count (공휴일·영업일) | `korea_holidays` | `korea_date_calc`, GF `business_days` | holidays 2026–2027; counts both end dates |
| Korean age, D-day, milestones, add business days (만 나이·D-day) | `korea_date_calc` | `korea_holidays` | `mode` `man_age` / `dday` / `business_days`; `business_days` includes both dates |
| IBAN format and checksum | GF `iban_format_validate` | — | format only, masked |
| International phone E.164 shape | GF `phone_format_validate` | — | format and calling code only |
| Postal code pattern | GF `postal_format_validate` | — | supported countries only |
| Email syntax | GF `email_format_validate` | — | syntax only |
| ISIN / LEI / GTIN / ISBN checksum | GF `identifier_checksum_validate` | — | `kind` + `value`, masked |
| Country ISO codes, currency, calling code | GF `country_facts` | — | static table |
| Weekdays only, public holidays ignored | GF `business_days` | `korea_holidays` | weekends only, both dates included (`inclusive: true`) |

## AI calling conventions and recovery

- **Dates** — Pass `YYYY-MM-DD` (a real calendar date, Asia/Seoul). For `korea_severance`, `korea_date_calc`, and `korea_holidays` (`start_date`/`end_date` and `from`/`to`), the server also accepts `YYYYMMDD`, `YYYY/MM/DD`, `YYYY.MM.DD`, Korean dates such as `2026년 12월 21일`, and non-zero-padded dates such as `2026-1-5`; they are normalized to `YYYY-MM-DD` in the response. For `korea_date_calc` `mode: "business_days"`, pass either `end_date` or `add_days`, not both. GF `business_days` accepts `YYYY-MM-DD`, `YYYYMMDD`, `YYYY/MM/DD`, `YYYY.MM.DD`, and non-padded dates (not Korean dates; field length is capped at 10).
- **Money and numbers** — Send a plain number in KRW with no commas: `3000000`. Strings such as `"3,000,000"`, `"₩3,000,000"`, `"3000000 KRW"`, `"3e6"`, full-width digits, underscores, and a leading `+` are normalized; `"300만원"` is rejected with the expected type and an example. Rates accept `"4.5"` and `"4.5%"`; `months`, `year`, and `dependents` accept numeric strings like `"360"`.
- **Enums** — Values are case-insensitive (`EV`, `Year_End` work, and hyphens are tolerated). Korean labels such as `전기차` or `연말정산` are rejected with the list of allowed values; map them to the enum yourself.
- **Booleans** — `true`/`false`, `"yes"`, `"y"`, `"1"`, and `1` are accepted.
- **Unknown or missing arguments** — Errors name the argument, its allowed range or values, and include an example valid call: for example `Error: 필수 인자 누락: monthly_gross_krw (number). 월 세전급여 원 예: {monthly_gross_krw:4000000}`. Unknown arguments list every argument the tool accepts; kebab-case keys (`monthly-gross-krw`) are normalized to snake_case.
- **Arrays** — `interests` takes an array (`["AI", "장학금"]`), a comma-separated string (`"AI,장학금"`), or one comma-joined array item (`["AI,장학금"]`); all are split on commas, trimmed, and echoed as `interests: ["AI", "장학금"]` in the response.
- **Protocol** — One JSON-RPC 2.0 `POST` to `/mcp` with `Accept: application/json, text/event-stream`; `initialize` is optional for a single call, and protocol versions `2025-06-18` and `2024-11-05` are negotiated. An unknown tool error lists all 26 tool names.

## Response fields and units

- **Universal keys (all 26 tools)** — `note` (caveat), `source_page` (verification page), `receipt` `{id, as_of}` with `as_of` in `YYYY-MM-DD` (Asia/Seoul), and `human_page` (link for the human user; see **Human handoff: `human_page`**). Cite as `Korea Tools <tool> <as_of> <receipt.id> <source_page>`; the same input returns the same `receipt.id` while rates and data are unchanged.
- **Units** — KRW fields end with `_krw` (integer won, no commas); rates end with `_percent`; dates are `YYYY-MM-DD` or ISO timestamps; counts have no suffix (`total_days`, `benefit_days`, `total_matched`).
- **Basis year** — Tax and wage tools return `basis_year` (or `year`) and state the basis in `note`; `korea_minimum_wage` and `korea_social_insurance` default to the current KST year, so pass `year: 2027` explicitly for 2027 figures.
- **Actionable caveats** — `warnings[]` appears only where the caller must act (for example `korea_income_tax` when `prepaid_tax_krw` is omitted: `balance_krw` is `null`, not zero). `covered: false` on `korea_date_calc` or `dday` means the range leaves the 2026–2027 holiday table. `balance_meaning` explains a `null` balance. Since v0.8.1, warnings also state capped inputs (`children_9plus_input`), credit components that were not applied (e.g. `monthly_rent_krw` without `rent_months` and `homeless_householder: true`), ignored arguments (`add_days` in `dday`), and exemption assumptions (`korea_capital_gains_tax` `exemption_assumed`, `residence_requirement_required`, `residence_requirement_met`).
- **Dates and counting** — `korea_holidays`, `korea_date_calc` (`business_days` with `end_date`, and `dday.business_days`), and GF `business_days` all count both end dates and return `inclusive: true` / `counting: "both_endpoints_included"`. `korea_date_calc` `business_days` with `add_days` returns `result_date` instead; `korea_holidays` and `korea_date_calc` exclude Korean public holidays, GF excludes weekends only. `korea_holidays` `total_days` and `korea_date_calc` `calendar_days`/`total_days` now all count both end dates.
- **Companion GF** — Responses use `status` (`ok`, `valid_format`, `invalid_format`, `unsupported_country`, `not_applicable`), `valid_format`, `data_version`, and `disclaimer`. Validators also mask the input (`masked`); GF has no `receipt` or `source_page`. An invalid value is a normal result with `valid_format: false` and a `reason`, not a tool error; `hint` explains the usual fix (e.g. convert national numbers to E.164, extract the bare address from `Name <a@b.com>`). `country_code` accepts ISO alpha-2 and alpha-3 and maps `UK` to `GB` in `country_facts` and `postal_format_validate` (IBAN reports `UK` as unsupported with a hint to use `GB`). `business_days` has no `valid_format` and returns `business_days_inclusive` (with `inclusive: true`, `counting`, `excludes`) or `result_date` (with `excludes`).

## Cross-tool cautions (measured on v0.8.1 / GF v0.1.7, 2026-12-22)

These are behaviors measured on 2026-12-22 against v0.8.1 and GF v0.1.7. Read them before summarizing a result for a user. The v0.8.1 P0/P1/P2 fixes from `docs/v0.8.1-ai-audit-proposal.md` are live; the items below are the remaining conventions and caveats to state.

- **Business days are now inclusive everywhere** — For 2026-12-21 to 2026-12-31, `korea_holidays` returns `business_days: 8`, `korea_date_calc` `mode: "business_days"` with `end_date` returns `8` (its `note` says `시작일·종료일 모두 포함해 셉니다`), `korea_date_calc` `dday.business_days` returns `8`, and GF `business_days` returns `9` (weekends only; public holidays not excluded). All four return `inclusive: true` and `counting: "both_endpoints_included"`. `korea_date_calc` `business_days` with `add_days` returns `result_date` (no count). Say whether Korean holidays were excluded.
- **`korea_year_end_settlement`** — `children_9plus` is capped at `dependents - 1` (dependents includes the employee): `{dependents: 1, children_9plus: 1}` returns `children_9plus: 0`, `children_9plus_input: 1`, and a warning. `monthly_rent_krw` produces a rent credit only with `rent_months` and `homeless_householder: true` (40000000 + rent 500000 × 12 + homeless → `rent_credit_krw: 1020000`); otherwise `rent_credit_krw` is 0 and a warning says so.
- **`korea_capital_gains_tax`** — with `houses: 1`, sale price ≤ 1.2B, and `holding_years` ≥ 2: when `regulated_area_at_acquisition: true` and `residence_years` < 2, the exemption is **not** applied (`exemption_assumed: false`, `residence_requirement_required: true`, `residence_requirement_met: false`, `kind: "기본세율"`, taxed, with a warning). With `regulated_area_at_acquisition` left at its default `false`, the exemption is assumed and `warnings[]` notes that a regulated-area purchase would need 2 years of residence. With `residence_years: 2` the result is tax-free with no warning. Always read `kind`, the three flags, and `warnings[]` before saying "tax-free".
- **`korea_gift_tax`** — `tax_basis` explains `no_tax`: `deduction_covers_all` (taxable base 0, e.g. 50,000,000 KRW to an ascendant), `below_threshold` (base under the 500,000 KRW tax minimum: 50,000,001 KRW → `taxable_krw: 1`, `no_tax: true`, `final_tax_krw: 0`), or `taxable`. `marriage_gift: true` on a non-ascendant adds a warning (`marriage_applied: false`); `skip_generation: true` with `parent_deceased: true` sets `skip_generation_waived_by_parent_deceased: true` with a warning.
- **`korea_brokerage`** — `fee_cap_krw` / `statutory_max_fee_krw` is the bracket's flat ceiling in KRW (null when the bracket has none), not the fee; `brokerage_fee_krw` is the applied fee. An `agreed_rate_percent` above the cap is clamped and flagged: `agreed_rate_percent: 0.5` on a 500,000,000 KRW sale returns `applied_rate_percent: 0.4`, `agreed_rate_clamped: true`, `applied_reason: "agreed_above_cap_clamped"`.
- **`korea_lease_safety`** — if both are given, `region` wins over `capital_region` and a conflicting pair adds a warning (`capital_region_input` preserves the input). For `housing_type: "non_apartment"` with no `official_price_krw`, `official_price_126pct.note` now says that `official_price_krw` is required (not the apartment wording).
- **`korea_date_calc`** — `business_days` with `end_date` earlier than `start_date` is a tool error with an example call; `add_days` together with `end_date` is rejected; `add_days` in `mode: "dday"` is ignored with a warning.
- **`korea_deadlines`** — `total_matched` counts all matches, `returned` is the length of `items`, and `has_more` is true when `limit` (default 20) cut the list: the default call returns `total_matched: 35, returned: 20, has_more: true`. Do not say "all 35 are listed". `compact: true` returns only `title`, `deadline`, and `url`.
- **`korea_annual_leave`** — `pay_note` is present in both directions: with `monthly_ordinary_wage_krw` but no `unused_days` it says to pass `unused_days` for the unused-leave pay (`unused_leave_pay_krw: null`); with `unused_days` but no wage it explains why the pay is not computed.
- **`korea_rent_conversion`** — `deposit_krw: 0` with no `monthly_rent_krw` is a tool error with an example; `direction` is `jeonse_to_monthly`, `monthly_to_jeonse`, or `both`.
- **`korea_benefit_match`** — `interests` is normalized: `["AI,장학금"]`, `["AI", "장학금"]`, and `"AI,장학금"` all return `total_matched: 17` with `interests: ["AI", "장학금"]`.
- **GF `phone_format_validate`** — a local number such as `010-0000-0000` returns `invalid_format` with `hint: "E.164 needs + and country code; convert national numbers first (e.g., KR 010-0000-0000 → +82100000000)."`. `country_facts` and `postal_format_validate` accept `UK` and return `country_code: "GB"`; `iban_format_validate` keeps `UK` as `unsupported_country` with the hint `Use ISO alpha-2 GB instead of UK.`.
- **GF `email_format_validate`** — `Name <a@example.com>` returns `invalid_format` with `hint: "Extract the bare address before validating."` (the hint appears when the input contains both `<` and `>`).

## Parameters

All date calculations use Asia/Seoul (KST).

Limits: KRW amount arguments are capped at 1,000,000,000,000,000 (10^15) and text arguments at 500 characters. Out-of-range, unknown, or wrongly typed arguments are rejected with the allowed range and an example valid call (see **Input validation** below).

| Tool | Required | Optional |
| --- | --- | --- |
| `korea_deadlines` | — | `keyword` (string), `category` (enum: `ai-credits` \| `cloud` \| `credits` \| `dev-tools` \| `grants` \| `research`), `within_days` (integer 0–365), `include_rolling` (boolean, default `true`; ignored when `within_days` is set), `limit` (integer 1–50, default 20), `compact` (boolean, default `false`; true returns only `title`, `deadline`, `url`) |
| `korea_net_salary` | `monthly_gross_krw` (number, minimum 1) | `dependents` (integer 1–20, default 1, includes self), `tax_free_meal_krw` (number 0–200000, default 0) |
| `korea_income_tax` | `mode` (`year_end` \| `comprehensive`) | `annual_gross_krw` (number, minimum 1, `year_end`), `dependents` (integer 1–20, default 1, `year_end`), `taxable_income_krw` (number, minimum 0, `comprehensive`; tax base after deductions, not total income), `tax_credit_krw` (number, minimum 0, default 0, `comprehensive`), `prepaid_tax_krw` (number, minimum 0; `balance_krw` is `null` if omitted) |
| `korea_benefit_match` | — | `profile` (string), `interests` (string[], max 20 items; comma-separated strings and comma-joined array items are split), `age` (integer 0–150), `within_days` (integer 0–365), `limit` (integer 1–30, default 10) |
| `korea_car_tax` | — | `vehicle_type` (`ice` \| `ev`, default `ice`), `displacement_cc` (number 1–20000, required for `ice`), `first_registered_year` (integer 1950–2100), `basis_year` (integer 2000–2100, default current year KST) |
| `korea_deadline_digest` | — | `days` (integer 1–90, default 30), `keyword` (string), `limit_per_bucket` (integer 1–20, default 5) |
| `korea_holidays` | — | `year` (integer 2026 or 2027, default current year KST), `from` (string `YYYY-MM-DD`, real date; `YYYYMMDD`, `YYYY/MM/DD`, `YYYY.MM.DD`, Korean dates and non-padded dates are normalized), `to` (string `YYYY-MM-DD`, real date; same normalization), `start_date` (string `YYYY-MM-DD`, real date, with `end_date`), `end_date` (string `YYYY-MM-DD`, real date, after `start_date`; business-day range limited to 2026–2027) |
| `korea_vat` | `amount_krw` (number, minimum 0) | `amount_type` (`supply` \| `total`, default `supply`) |
| `korea_property_tax` | `official_price_krw` (number, minimum 1, official assessed price, not market value) | `single_home` (boolean, default `false`), `urban_area` (boolean, default `true`), `prev_official_price_krw` (number, minimum 1, tax-base cap) |
| `korea_acquisition_tax` | `acquisition_price_krw` (number, minimum 1) | `homes_after` (integer 1–20, default 1), `regulated_area` (boolean, default `false`), `area_over_85_sqm` (boolean, default `false`, rural special tax), `corporation` (boolean, default `false`, 12%) |
| `korea_unemployment` | `monthly_wage_krw` (number, minimum 1, average monthly gross wage for the 3 months before leaving) | `daily_hours` (number 1–8, default 8), `age` (integer 15–100, default 30), `insured_years` (number 0–60, default 0) |
| `korea_minimum_wage` | — | `year` (integer 2026 or 2027, default current year KST), `hourly_wage_krw` (number, minimum 0, defaults to the minimum wage), `weekly_hours` (number 0–52, default 40) |
| `korea_severance` | `start_date` (string `YYYY-MM-DD`, real date, hire date), `end_date` (string `YYYY-MM-DD`, real date, last working day, after `start_date`), `monthly_salary_krw` (number, minimum 1, monthly gross salary) | `annual_bonus_krw` (number, minimum 0, default 0) |
| `korea_annual_leave` | `service_years` (integer 0–60; 0 if under 1 year) | `attendance_rate_percent` (number 0–100, default 100), `full_attendance_months` (integer 0–11; required when under 1 year or attendance below 80%), `monthly_ordinary_wage_krw` (number, minimum 1, monthly ordinary wage for unused-leave pay), `unused_days` (number 0–366), `daily_hours` (number 1–12, default 8) |
| `korea_loan` | `principal_krw` (number, minimum 1), `annual_rate_percent` (number 0–100), `months` (integer 1–600) | `repayment_type` (`equal` \| `principal` \| `bullet`, default `equal`) |
| `korea_savings` | `amount_krw` (number, minimum 1), `months` (integer 1–600), `annual_rate_percent` (number 0–100) | `product` (`deposit` \| `installment`, default `deposit`), `compound` (boolean, default `false`), `taxable` (boolean, default `true`, applies 15.4% interest income tax) |
| `korea_rent_conversion` | `deposit_krw` (number, minimum 0) | `keep_deposit_krw` (number, minimum 0, default 0), `monthly_rent_krw` (number, minimum 0, default 0, for converting to jeonse), `conversion_rate_percent` (number 0–100, default legal cap), `base_rate_percent` (number 0–20, default 3.25, Bank of Korea base rate as of 2026-11-26) |
| `korea_brokerage` | — | `kind` (`sale` \| `lease`, default `sale`), `price_krw` (number, minimum 0, `sale`), `deposit_krw` (number, minimum 0, `lease`), `monthly_rent_krw` (number, minimum 0, default 0, `lease`), `agreed_rate_percent` (number 0–10, applied only within the cap), `include_vat` (boolean, default `true`) |
| `korea_marriage_tax_credit` | `marriage_report_year` (integer 1900–2100) | `self_determined_tax_krw` (number, minimum 0, default 0), `spouse_determined_tax_krw` (number, minimum 0, default 0), `already_used` (`none` \| `self` \| `spouse` \| `both`, default `none`) |
| `korea_capital_gains_tax` | `sale_price_krw` (number, minimum 1), `acquisition_price_krw` (number, minimum 0), `holding_years` (number 0–100) | `expenses_krw` (number, minimum 0, default 0), `residence_years` (number 0–100, default 0; 2+ years needed for the one-home exemption when acquired in a regulated area), `houses` (integer 1–20, default 1), `regulated_area_at_sale` (boolean, default `false`), `regulated_area_at_acquisition` (boolean, default `false`; with residence < 2 years, check the assumptions in `warnings[]`) |
| `korea_social_insurance` | `monthly_pay_krw` (number, minimum 1) | `year` (integer 2026 or 2027, default current year KST), `employer_size` (`under_150` \| `priority_over_150` \| `from_150_to_1000` \| `over_1000`, default `under_150`) |
| `korea_year_end_settlement` | `annual_gross_krw` (number, minimum 1) | `dependents` (integer 1–20, default 1), `children_9plus` (integer 0–10, default 0; included in `dependents`, capped at `dependents - 1` with a warning), `credit_card_krw`, `debit_card_cash_krw`, `traditional_market_krw`, `public_transit_krw`, `pension_savings_krw`, `irp_krw`, `monthly_rent_krw`, `housing_subscription_krw` (numbers, minimum 0, default 0), `rent_months` (integer 0–12, default 0; required with `monthly_rent_krw`), `homeless_householder` (boolean, default `false`), `prepaid_tax_krw` (number, minimum 0; `balance_krw` is `null` if omitted) |
| `korea_lease_safety` | `deposit_krw` (number, minimum 1), `market_price_krw` (number, minimum 1) | `senior_claim_krw` (number, minimum 0, default 0), `official_price_krw` (number, minimum 0, default 0; used for the 126% rule on non-apartments), `housing_type` (`apartment` \| `non_apartment`, default `apartment`), `capital_region` (boolean, default `true`), `region` (`seoul` \| `metro` \| `city` \| `etc`, default `seoul`) |
| `korea_grad_pay` | — | `monthly_work_krw`, `monthly_other_krw` (8.8% withholding), `monthly_exempt_scholarship_krw` (numbers, minimum 0, default 0), `dependents` (integer 1–20, default 1), `employment_insurance` (boolean, default `true`), `household` (`single` \| `single_earner` \| `dual`, default `single`), `assets_under_240m_krw` (boolean, default `true`) |
| `korea_gift_tax` | `gift_amount_krw` (number 0–10^15), `relation` (`spouse` \| `ascendant` \| `descendant` \| `relative` \| `other`) | `minor` (boolean, default `false`, minor recipient), `skip_generation` (boolean, default `false`, generation-skipping surcharge), `parent_deceased` (boolean, default `false`, no surcharge when inherited by substitution), `prior_gift_krw` (number 0–10^15, default 0, gifts from the same donor within 10 years; under 10,000,000 is not aggregated), `prior_deduction_krw` (number 0–10^15, default 0, deduction already used), `marriage_gift` (boolean, default `false`, ascendant only), `marriage_used_krw` (number 0–100000000, default 0), `filed` (boolean, default `true`, 3% on-time filing credit) |
| `korea_date_calc` | `mode` (`man_age` \| `dday` \| `business_days`) | `birth_date` (string `YYYY-MM-DD`, `man_age`), `ref_date` (string `YYYY-MM-DD`, default today KST, `man_age`), `base_date` (string `YYYY-MM-DD`, `dday`), `target_date` (string `YYYY-MM-DD`, `dday`), `start_date` (string `YYYY-MM-DD`, `business_days`), `end_date` (string `YYYY-MM-DD`, `business_days`; with `start_date`, one of `end_date` or `add_days`), `add_days` (integer -1000–1000, `business_days`; business days to add from `start_date`, one of `end_date` or `add_days`) |

## Notes and limitations

- **Input validation** — Tool schemas declare `minimum`, `maximum`, and `default` where applicable. Out-of-range arguments, unknown enum values, and nonexistent dates (for example 2027-02-30) are rejected with an error message that includes the allowed values and an example valid call. Common formatting variants (full-width digits, `₩`/`KRW`, underscores in numbers, a leading `+`, yes/y/1 booleans, Korean dates, comma-separated interests) are normalized.
- **`korea_deadlines`, `korea_benefit_match`, `korea_deadline_digest`** — Deadline and benefit lists come from the curated data at https://tlschs10038.github.io/ (feed last verified 2026-12-24). Always re-check the deadline, amount, and eligibility at the original source URL before applying. `korea_deadlines` returns a plain list sorted by nearest deadline; `korea_benefit_match` is keyword-based candidate matching, not an eligibility determination. `korea_deadline_digest` covers a 1–90 day window (default 30) and groups results into `closing_within_7d`, `closing_8_to_14d`, `closing_15_to_30d`, `closing_31_to_90d`, and `rolling_no_deadline`.
- **`korea_net_salary`** — Annualized simulation, not the Korean simplified withholding tax table (간이세액표); actual withholding may differ.
- **`korea_income_tax`** — Simplified estimate that does not include special deductions (credit card, medical, pension savings, etc.). If `prepaid_tax_krw` is omitted, `balance_krw` is `null` and is not treated as zero.
- **`korea_car_tax`** — Private non-commercial passenger car only. Installments in June and December; January prepayment discount is about 4.58%; EV/hydrogen vehicles are a flat 130,000 KRW per year. Check the actual bill on WETAX (위택스).
- **`korea_holidays`** — Fact data based on the Regulations on Public Holidays of Government Offices (관공서의 공휴일에 관한 규정) and the calendar (월력요항). The 2026-06-03 local election day is included (2026: 22 days, 2027: 24 days). Temporary holidays (임시공휴일) are not included and may be added if the government designates one; business-day counts exclude weekends and 2026–2027 public holidays and include both end dates (`inclusive: true`). Date arguments must be real calendar dates; `from`/`to` accept the same normalized forms as `start_date`/`end_date`, and business-day counts are supported only within 2026-01-01–2027-12-31.
- **`korea_vat`** — General 10% VAT simple calculation; simplified taxation (간이과세), exemptions, zero-rate, and deemed input tax (의제매입) are not reflected. Confirm on Hometax before filing.
- **`korea_property_tax`** — 2026 housing property tax estimate only. Fire-service local resource tax (소방분 지역자원시설세), municipal ordinance adjustments, and reliefs are not reflected. The single-home ratio/rate special case (1세대1주택 특례) is not confirmed to be extended beyond 2026, so do not use it for 2027 bills. Check the actual bill on WETAX.
- **`korea_acquisition_tax`** — Simple calculation for a purchase of a house. Temporary two-home, inheritance, gift, and first-time-homebuyer reductions/exceptions, high-value home surcharges, and officetels are not reflected. Rural special tax applies only when the exclusive area exceeds 85 m² (the eup/myeon 100 m² exception is not reflected). Check with WETAX or the local government before filing.
- **`korea_unemployment`** — 2026 estimate only (average monthly gross wage for the last 3 months, converted at 92 days). Eligibility itself (involuntary separation, 180+ insured days, etc.), benefit days for persons with disabilities, waiting period, and early reemployment reductions are not judged. Confirm on Work24 (고용24).
- **`korea_minimum_wage`** — Weekly holiday pay assumes 15+ hours per week and full attendance. Probation reductions, industry exceptions, and bonus/welfare inclusion rules are not reflected. Minimum wage figures are published fact data; confirm with the Ministry of Employment and Labor.
- **`korea_severance`** — Simplified statutory severance pay (DB / severance-pay system): daily average wage (or the ordinary wage if higher) × 30 × service days / 365, with retirement income tax per the Income Tax Act Article 48 deduction table. Annual bonus is reflected as 3/12 of the annual amount in the last 3 months' wages. Annual-leave pay and performance-bonus payment timing, interim settlements, DC-plan investment returns, and IRP tax deferral are not reflected. Confirm the actual payout with the company rules and retirement pension contract.
- **`korea_annual_leave`** — Simplified calculation under the Labor Standards Act Article 60 on a hire-date basis, assuming a workplace with 5+ employees and 15+ hours per week. Fiscal-year-based operation, proportional reduction for leave of absence or reduced hours, exemption of unused-leave pay under the leave-use promotion rule (Article 61), and the statute of limitations are not reflected; check the employment rules and the Ministry of Employment and Labor. Unused-leave pay (pre-tax) = daily ordinary wage (monthly ordinary wage / 209 × daily scheduled hours) × unused days; it may differ if the employment rules use the average wage. `pay_note` explains what is missing when only one of `monthly_ordinary_wage_krw` and `unused_days` is given.
- **`korea_loan`** — Simple repayment math for a fixed-rate loan over the full term; fees, prepayment penalties, rate changes, and taxes are not reflected. Check the lender's actual repayment schedule.
- **`korea_savings`** — Simple deposit/installment maturity calculation; 15.4% interest income tax is applied by default (`taxable: false` shows the pre-tax amount). Preferential rates and early-withdrawal penalties are not reflected. Confirm the product terms with the financial institution.
- **`korea_rent_conversion`** — Uses the statutory conversion cap unless `conversion_rate_percent` is given; the default base rate is the Bank of Korea base rate of 3.25% (as of 2026-11-26). `direction` is `jeonse_to_monthly`, `monthly_to_jeonse`, or `both`; a zero deposit with no monthly rent is an error. Check the current base rate and regional rules before relying on the cap.
- **`korea_brokerage`** — Caps only; `agreed_rate_percent` is applied only within the cap (`agreed_rate_clamped: true`, `applied_reason: "agreed_above_cap_clamped"` when cut). `statutory_max_fee_krw` (alias `fee_cap_krw`) is the bracket's flat ceiling, null when the bracket has none. Check local ordinances and the actual brokerage contract.
- **`korea_marriage_tax_credit`** — For marriages reported in 2024–2026, one-time per lifetime, up to 500,000 KRW per spouse; `already_used` reflects prior use. Confirm the National Tax Service guidance before filing.
- **`korea_capital_gains_tax`** — Simplified estimate only, not tax advice; deductions, exemptions, surcharges, and special cases are not fully reflected. The one-home exemption (houses 1, sale ≤ 1.2B KRW, holding ≥ 2 years) is applied when `residence_years` ≥ 2 or when the acquisition is assumed not to be in a regulated area; otherwise the result is taxed and flagged (`exemption_assumed`, `residence_requirement_required`, `residence_requirement_met`, `warnings[]`). Check Hometax or a tax professional.
- **`korea_social_insurance`** — Four major insurances only (industrial accident insurance excluded). Rates vary by year and workplace size; confirm with the National Pension Service and the Health Insurance Service.
- **`korea_year_end_settlement`** — Simplified estimate covering credit card, debit/cash receipt, traditional market, public transit, pension/IRP, rent, child, and housing-subscription credits; other deductions and credits (medical, education, insurance, etc.) are not included. `children_9plus` is counted inside `dependents` (capped at `dependents - 1`, echoed as `children_9plus_input`, warning when capped); the rent credit needs `rent_months` and `homeless_householder: true` (warning otherwise). Confirm on Hometax.
- **`korea_lease_safety`** — Simplified ratio and HUG numerical criteria check, not a guarantee decision. The 126% official-price rule applies to non-apartments and needs `official_price_krw`; a conflicting `region`/`capital_region` adds a warning (`region` wins). Check HUG and the actual register before signing.
- **`korea_grad_pay`** — Simplified estimate of graduate student income (work, other income at 8.8% withholding, exempt scholarship), withholding, May settlement, and EITC; actual withholding and eligibility depend on the payer and household circumstances. Confirm on Hometax.
- **`korea_gift_tax`** — 2026 Inheritance and Gift Tax Act simplified estimate only. Relationship deductions (spouse 600M, ascendant 50M — 20M if minor, descendant 50M, other relatives 10M), 10-year aggregation of prior gifts from the same donor (prior gifts under 10,000,000 are not aggregated), marriage/childbirth deduction (ascendant only, up to 100,000,000 lifetime), generation-skipping surcharge (30%, or 40% for a minor when the gift base exceeds 2,000,000,000; waived when the parent is deceased), and the 3% on-time filing credit. `tax_basis` (`deduction_covers_all`, `below_threshold`, `taxable`) explains `no_tax` (which means the taxable base is under the 500,000 KRW tax minimum); ignored flags add `warnings[]`. Prepaid tax credit, start-up/family-business special cases, disaster-loss deduction, appraisal fees, nominee (명의신탁) and non-resident cases, and gifts with assumed debt (부담부증여) are not reflected. Confirm on Hometax or with a tax professional before filing.
- **`korea_date_calc`** — `man_age` uses the birthday-reached rule (Administrative Basic Act Art. 7-2; Feb 29 birthdays use Feb 28 in non-leap years) and also returns year age, zodiac, weekday, days lived, next birthday, and days to next birthday. `dday` returns the D-N/D+N/D-DAY label, diff days, inclusive days, weekend/holiday/business-day counts, 100/200/1000-day and 1-year milestones, and `covered`; `add_days` is ignored with a warning. `business_days` counts (both end dates included, `inclusive: true`, `total_days`/`calendar_days` also inclusive) or adds (`result_date`) business days using the 2026–2027 holiday table (including 2026-06-03 election day; temporary holidays excluded); pass either `end_date` or `add_days`, and an `end_date` before `start_date` is an error. Dates must be real calendar dates; ranges outside 2026–2027 return `covered: false`.

## Response receipts

Every successful result includes:

- `note` — plain-language caveat for the result
- `source_page` — official or reference page to verify
- `receipt` — `{id, as_of}` where `as_of` is the Asia/Seoul date

Cite a result as a footnote with the tool name, date checked, receipt id, and source page, for example:

`Korea Tools korea_net_salary 2026-12-21 kt-1a2b3c4d <source_page>`

Re-calling with the same input returns the same `id` while the data and rates are unchanged; a different `id` means the result changed. The `id` is a short fingerprint of the result — it encodes no input, and nothing is stored.

## Human handoff: `human_page`

Every tool declares `human_page` (string) in its `outputSchema`, described as: "Link for the human user: share it so they can verify/recalculate on the original page; do not fetch it yourself."

- Every successful result carries `human_page` in `structuredContent` (and in the JSON text): the original page on https://tlschs10038.github.io/ where a person can verify or recalculate the result themselves.
- The link carries three UTM parameters: `utm_source=mcp`, `utm_medium=ai_agent`, and `utm_campaign=<tool name>`. For example, `korea_net_salary` returns `https://tlschs10038.github.io/calc/salary-net/?utm_source=mcp&utm_medium=ai_agent&utm_campaign=korea_net_salary`.
- The server's `initialize` instructions ask agents to share the link with the human user and not to fetch or open `human_page` themselves.
- The companion Global Format Tools server declares `human_page` on all 7 tools as well (for example, `country_facts` returns `https://tlschs10038.github.io/global-format-web/?utm_source=mcp&utm_medium=ai_agent&utm_campaign=country_facts`).

Checked against the live servers on 2026-12-26: `human_page` is declared in 26/26 Korea Tools and 7/7 Global Format Tools `outputSchema` entries, and all 26 Korea Tools calls returned it with the three UTM parameters.

## Companion MCP: Global Format Tools

A separate free, no-auth MCP server for global format/checksum validation and basic country facts.

- Endpoint: https://global-format-tools.tlschs10038.workers.dev/mcp
- Version: 0.1.22 (7 tools)
- Transport: Streamable HTTP (stateless JSON-RPC 2.0)
- Root metadata: https://global-format-tools.tlschs10038.workers.dev/

| Tool | Description |
| --- | --- |
| `iban_format_validate` | Validate IBAN format, country length, and mod-97 checksum only (`iban`). |
| `phone_format_validate` | Validate international phone number E.164 shape and recognize the calling code only (`phone`). Convert national numbers to E.164 first (drop the leading 0, prepend +country code); invalid inputs carry a `hint`. |
| `postal_format_validate` | Validate postal code pattern for supported countries only (`country_code`, `postal_code`). |
| `email_format_validate` | Validate email address syntax only (`email`). |
| `identifier_checksum_validate` | Validate format/checksum for ISIN, LEI, GTIN (8/12/13/14), or ISBN (10/13) only (`kind`, `value`). |
| `country_facts` | Basic static facts for supported countries: ISO codes, currency, and calling code (`country_code`). |
| `business_days` | Count weekdays between dates or add business days, excluding weekends only — public holidays are **not** included; both dates are included (`start_date`, `end_date` or `add_days` -366..366). Returns `business_days_inclusive` with `inclusive: true`, `counting`, and `excludes`, or `result_date`. For Korean public holidays use `korea_holidays`. |

Format/checksum validation only: results never prove existence, issuance, ownership, or usability. Inputs are not stored; identifier responses are masked. The `disclaimer` field is `Format/checksum only; does not verify existence, issuance, ownership or usability. Inputs are not stored; identifier responses are masked.` Responses carry `hint` when the input has a common fix: phone → convert to E.164, email `Name <a@b.com>` → extract the bare address, unsupported country → ISO alpha-2 (`UK` → `GB`). `country_facts` and `postal_format_validate` accept `UK` and return `GB`; `iban_format_validate` reports `UK` as `unsupported_country` with the hint `Use ISO alpha-2 GB instead of UK.` `identifier_checksum_validate` `kind` values: `isin` 12 characters, `lei` 20, `gtin` 8/12/13/14 digits, `isbn` 10/13. Do not send secrets or full payment credentials.

## Connect

### Claude Desktop

Open **Settings → Connectors → Add custom connector** and enter:

- Name: `Korea Tools`
- URL: `https://korea-tools.tlschs10038.workers.dev/mcp`

For the companion server, add a second custom connector:

- Name: `Global Format Tools`
- URL: `https://global-format-tools.tlschs10038.workers.dev/mcp`

### Cursor

Add the servers to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project):

```json
{
  "mcpServers": {
    "korea-tools": {
      "url": "https://korea-tools.tlschs10038.workers.dev/mcp"
    },
    "global-format-tools": {
      "url": "https://global-format-tools.tlschs10038.workers.dev/mcp"
    }
  }
}
```

### Claude Code

Add both servers from the terminal:

```bash
claude mcp add --transport http korea-tools https://korea-tools.tlschs10038.workers.dev/mcp
claude mcp add --transport http global-format-tools https://global-format-tools.tlschs10038.workers.dev/mcp
```

Or add the same entries to a project `.mcp.json`:

```json
{
  "mcpServers": {
    "korea-tools": {
      "type": "http",
      "url": "https://korea-tools.tlschs10038.workers.dev/mcp"
    },
    "global-format-tools": {
      "type": "http",
      "url": "https://global-format-tools.tlschs10038.workers.dev/mcp"
    }
  }
}
```

### VS Code

Add the servers to `.vscode/mcp.json`:

```json
{
  "servers": {
    "korea-tools": {
      "type": "http",
      "url": "https://korea-tools.tlschs10038.workers.dev/mcp"
    },
    "global-format-tools": {
      "type": "http",
      "url": "https://global-format-tools.tlschs10038.workers.dev/mcp"
    }
  }
}
```

### Any Streamable HTTP MCP client

The endpoints speak JSON-RPC 2.0 over Streamable HTTP and are stateless. No authentication, API key, or local installation is required.

```bash
curl -s https://korea-tools.tlschs10038.workers.dev/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

## Endpoint

The servers are hosted on Cloudflare Workers and are accessible as remote MCP servers over HTTPS. `GET https://korea-tools.tlschs10038.workers.dev/` returns service metadata (name, version, tool names, data source, feed last-verified date, and receipt format). `GET https://global-format-tools.tlschs10038.workers.dev/` returns the companion server's metadata. Both are stateless and require no authentication or local installation.

## Related web calculators

The same domain also hosts browser-only calculators that read no server-side data (inputs stay in the browser). These pages do **not** have dedicated MCP tools; the table lists the closest MCP tool where one exists.

| Web page | Covers | Closest MCP tool |
| --- | --- | --- |
| [증여세 계산기](https://tlschs10038.github.io/calc/gift-tax.html) | Gift tax (증여세): 2026 rates, relationship deductions, 10-year aggregation, marriage/childbirth deduction, generation-skipping surcharge, filing deadline | `korea_gift_tax` |
| [날짜 계산기](https://tlschs10038.github.io/tools/date-calc/) | Korean age (만 나이), D-day and date differences, business days using 2026–2027 public holidays | `korea_date_calc` (also `korea_holidays` for holiday lists) |
| [생활 계산기 18종](https://tlschs10038.github.io/calc/) | Salary, year-end tax, income/capital gains/car/property/acquisition tax, VAT, loan, savings, severance, hourly pay, unemployment, social insurance and more | matching `korea_*` tools where listed above |
| [생활 도구 16종](https://tlschs10038.github.io/tools/) | Date calculator, invoice, GPA, timecard, announcement checker and more | — |

The full page index for AI assistants is https://tlschs10038.github.io/llms.txt.

## Privacy

- Do not send personal information (names, resident/business numbers, account numbers) in tool inputs. Inputs are used only to compute the response and are not stored by either server.
- Usage statistics count only the tool name, not arguments or personal data.
- No account, sign-up, or login is required.
- Platform connection metadata is subject to Cloudflare policy.
- Questions or correction requests: https://github.com/tlschs10038/korea-tools/issues (public tracker — never post personal information there).

## Version history

See [CHANGELOG.md](CHANGELOG.md) for the release notes of Korea Tools (0.3.0–0.8.1) and the companion Global Format Tools (0.1.7); release notes after those versions are not yet in the changelog.

## Disclaimer

This project provides general informational estimates only and is not legal, tax, or financial advice. Figures are reference values based on the inputs and published rules; verify amounts, eligibility, and deadlines against official Korean government sources (for example WETAX, Hometax, Work24, and the Ministry of Employment and Labor) or, for severance pay and annual leave, your employer's rules and retirement pension contract before applying, filing, or paying. This is an unofficial project and is not affiliated with or endorsed by any government agency. When citing results, include the source (Korea Tools MCP server or https://tlschs10038.github.io/) and the date checked.
