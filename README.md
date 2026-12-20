# Korea Tools

Korea Tools MCP server — a remote Model Context Protocol (MCP) server providing practical Korean deadline, net salary, income tax, benefit-matching, car/housing tax, unemployment benefit, minimum wage, severance pay, annual leave, holiday, and VAT tools for AI assistants.

- Version: 0.6.1 (14 tools)
- Remote MCP endpoint: https://korea-tools.tlschs10038.workers.dev/mcp
- Transport: Streamable HTTP (stateless JSON-RPC 2.0)
- Auth: none — free, no sign-up
- MCP Registry: `io.github.tlschs10038/korea-tools`
- Data source: https://tlschs10038.github.io/ (deadline feed last verified: 2026-12-20)
- License: [MIT](LICENSE)
- Repository: https://github.com/tlschs10038/korea-tools

## Tools (14)

| Tool | Description |
| --- | --- |
| `korea_deadlines` | Find upcoming Korean contest, grant, and developer-benefit deadlines with source links (`days_left`, `next_action`). Past deadlines are excluded; rolling items can be included. |
| `korea_net_salary` | Calculate 2026 Korean monthly net (take-home) salary from gross pay (four social insurances and income tax). |
| `korea_income_tax` | Estimate Korean income tax: year-end settlement (`year_end`) or comprehensive income tax (`comprehensive`, with local income tax and prepaid tax deduction). |
| `korea_benefit_match` | Match a profile (student, graduate student, developer, founder, youth; interests; age) to Korean grants, contests, and developer benefits as candidates, not an eligibility decision. |
| `korea_car_tax` | Calculate annual Korean automobile tax for a private passenger car (displacement brackets, vehicle-age reduction, local education tax, January prepayment discount, EV flat rate). |
| `korea_deadline_digest` | Weekly/monthly digest of Korean contest, grant, and developer-benefit deadlines grouped by urgency (`closing_within_7d`, `closing_8_to_14d`, `closing_15_to_30d`, `closing_31_to_90d`, `rolling_no_deadline`), with counts and top items per bucket. The window runs from 1 to 90 days (`days`, default 30). |
| `korea_holidays` | List Korean public holidays for 2026–2027 (including substitute holidays) or count business days between two dates. Dates must be real calendar dates, and business-day counts are limited to the 2026-01-01–2027-12-31 range. Temporary holidays and election days are not included. |
| `korea_vat` | Calculate Korean VAT (10%) from a supply amount or reverse-calculate it from a total (general taxation simple calculation). |
| `korea_property_tax` | Estimate 2026 Korean housing property tax (재산세) from the official assessed price (공시가격), with the single-home ratio/rate special case, urban-area tax, local education tax, and July/September installments. |
| `korea_acquisition_tax` | Estimate Korean housing acquisition tax (주택 취득세) for an individual purchase: 1–3% basic rate formula, 8%/12% multi-home heavy rates, local education tax, and rural special tax over 85 m². |
| `korea_unemployment` | Estimate 2026 Korean unemployment benefit (실업급여 구직급여): daily amount with cap/floor, benefit days by age and insured years, and total. Eligibility itself is not judged. |
| `korea_minimum_wage` | Korean minimum wage for 2026 (10,320 KRW) and 2027 (10,700 KRW) and weekly holiday pay (최저임금·주휴수당) with monthly conversion. |
| `korea_severance` | Estimate Korean statutory severance pay (퇴직금) and retirement income tax (퇴직소득세, net after tax) from hire date, last working day, and monthly salary. |
| `korea_annual_leave` | Calculate Korean statutory annual leave days (연차, 근로기준법 제60조) from years of service and attendance rate, plus unused-leave pay (연차수당) when ordinary wage and unused days are given. |

## Parameters

All date calculations use Asia/Seoul (KST).

| Tool | Required | Optional |
| --- | --- | --- |
| `korea_deadlines` | — | `keyword` (string), `category` (enum: `ai-credits` \| `cloud` \| `credits` \| `dev-tools` \| `grants` \| `research`), `within_days` (integer 0–365), `include_rolling` (boolean, default `true`; ignored when `within_days` is set), `limit` (integer 1–50, default 20) |
| `korea_net_salary` | `monthly_gross_krw` (number, minimum 1) | `dependents` (integer 1–20, default 1, includes self), `tax_free_meal_krw` (number 0–200000, default 0) |
| `korea_income_tax` | `mode` (`year_end` \| `comprehensive`) | `annual_gross_krw` (number, minimum 1, `year_end`), `dependents` (integer 1–20, default 1, `year_end`), `taxable_income_krw` (number, minimum 0, `comprehensive`; tax base after deductions, not total income), `tax_credit_krw` (number, minimum 0, default 0, `comprehensive`), `prepaid_tax_krw` (number, minimum 0; `balance_krw` is `null` if omitted) |
| `korea_benefit_match` | — | `profile` (string), `interests` (string[], max 20 items), `age` (integer 0–150), `within_days` (integer 0–365), `limit` (integer 1–30, default 10) |
| `korea_car_tax` | `displacement_cc` (number 1–20000, for `ice`) | `vehicle_type` (`ice` \| `ev`, default `ice`), `first_registered_year` (integer 1950–2100), `basis_year` (integer 2000–2100, default current year KST) |
| `korea_deadline_digest` | — | `days` (integer 1–90, default 30), `keyword` (string), `limit_per_bucket` (integer 1–20, default 5) |
| `korea_holidays` | — | `year` (integer 2026 or 2027, default current year KST), `from` (string `YYYY-MM-DD`, real date), `to` (string `YYYY-MM-DD`, real date), `start_date` (string `YYYY-MM-DD`, real date, with `end_date`), `end_date` (string `YYYY-MM-DD`, real date, after `start_date`; business-day range limited to 2026–2027) |
| `korea_vat` | `amount_krw` (number, minimum 0) | `amount_type` (`supply` \| `total`, default `supply`) |
| `korea_property_tax` | `official_price_krw` (number, minimum 1, official assessed price, not market value) | `single_home` (boolean, default `false`), `urban_area` (boolean, default `true`), `prev_official_price_krw` (number, minimum 1, tax-base cap) |
| `korea_acquisition_tax` | `acquisition_price_krw` (number, minimum 1) | `homes_after` (integer 1–20, default 1), `regulated_area` (boolean, default `false`), `area_over_85_sqm` (boolean, default `false`, rural special tax), `corporation` (boolean, default `false`, 12%) |
| `korea_unemployment` | `monthly_wage_krw` (number, minimum 1, average monthly gross wage for the 3 months before leaving) | `daily_hours` (number 1–8, default 8), `age` (integer 15–100, default 30), `insured_years` (number 0–60, default 0) |
| `korea_minimum_wage` | — | `year` (integer 2026 or 2027, default current year KST), `hourly_wage_krw` (number, minimum 0, defaults to the minimum wage), `weekly_hours` (number 0–52, default 40) |
| `korea_severance` | `start_date` (string `YYYY-MM-DD`, real date, hire date), `end_date` (string `YYYY-MM-DD`, real date, last working day, after `start_date`), `monthly_salary_krw` (number, minimum 1, monthly gross salary) | `annual_bonus_krw` (number, minimum 0, default 0) |
| `korea_annual_leave` | `service_years` (integer 0–60; 0 if under 1 year) | `attendance_rate_percent` (number 0–100, default 100), `full_attendance_months` (integer 0–11; required when under 1 year or attendance below 80%), `monthly_ordinary_wage_krw` (number, minimum 1, monthly ordinary wage for unused-leave pay), `unused_days` (number 0–366), `daily_hours` (number 1–12, default 8) |

## Notes and limitations

- **Input validation** — Tool schemas declare `minimum`, `maximum`, and `default` where applicable. Out-of-range arguments, unknown `category` values, and nonexistent dates (for example 2027-02-30) are rejected with an error message that includes an example valid call.
- **`korea_deadlines`, `korea_benefit_match`, `korea_deadline_digest`** — Deadline and benefit lists come from the curated data at https://tlschs10038.github.io/ (feed last verified 2026-12-20). Always re-check the deadline, amount, and eligibility at the original source URL before applying. `korea_benefit_match` is keyword-based candidate matching, not an eligibility determination. `korea_deadline_digest` covers a 1–90 day window (default 30) and groups results into `closing_within_7d`, `closing_8_to_14d`, `closing_15_to_30d`, `closing_31_to_90d`, and `rolling_no_deadline`.
- **`korea_net_salary`** — Annualized simulation, not the Korean simplified withholding tax table (간이세액표); actual withholding may differ.
- **`korea_income_tax`** — Simplified estimate that does not include special deductions (credit card, medical, pension savings, etc.). If `prepaid_tax_krw` is omitted, `balance_krw` is `null` and is not treated as zero.
- **`korea_car_tax`** — Private non-commercial passenger car only. Installments in June and December; January prepayment discount is about 4.58%; EV/hydrogen vehicles are a flat 130,000 KRW per year. Check the actual bill on WETAX (위택스).
- **`korea_holidays`** — Fact data based on the Regulations on Public Holidays of Government Offices (관공서의 공휴일에 관한 규정) and the calendar (월력요항). Temporary holidays (임시공휴일) and election days are not included; business-day counts exclude weekends and 2026–2027 public holidays. Date arguments must be real calendar dates, and business-day counts are supported only within 2026-01-01–2027-12-31.
- **`korea_vat`** — General 10% VAT simple calculation; simplified taxation (간이과세), exemptions, zero-rate, and deemed input tax (의제매입) are not reflected. Confirm on Hometax before filing.
- **`korea_property_tax`** — 2026 housing property tax estimate only. Fire-service local resource tax (소방분 지역자원시설세), municipal ordinance adjustments, and reliefs are not reflected. The single-home ratio/rate special case (1세대1주택 특례) is not confirmed to be extended beyond 2026, so do not use it for 2027 bills. Check the actual bill on WETAX.
- **`korea_acquisition_tax`** — Simple calculation for an individual's paid purchase of a house. Temporary two-home, inheritance, gift, and first-time-homebuyer reductions/exceptions, high-value home surcharges, and officetels are not reflected. Rural special tax applies only when the exclusive area exceeds 85 m² (the eup/myeon 100 m² exception is not reflected). Check with WETAX or the local government before filing.
- **`korea_unemployment`** — 2026 estimate only (average monthly gross wage for the last 3 months, converted at 92 days). Eligibility itself (involuntary separation, 180+ insured days, etc.), benefit days for persons with disabilities, waiting period, and early reemployment reductions are not judged. Confirm on Work24 (고용24).
- **`korea_minimum_wage`** — Weekly holiday pay assumes 15+ hours per week and full attendance. Probation reductions, industry exceptions, and bonus/welfare inclusion rules are not reflected. Minimum wage figures are published fact data; confirm with the Ministry of Employment and Labor.
- **`korea_severance`** — Simplified statutory severance pay (DB / severance-pay system): daily average wage (or the ordinary wage if higher) × 30 × service days / 365, with retirement income tax per the Income Tax Act Article 48 deduction table. Annual bonus is reflected as 3/12 of the annual amount in the last 3 months' wages. Annual-leave pay and performance-bonus payment timing, interim settlements, DC-plan investment returns, and IRP tax deferral are not reflected. Confirm the actual payout with the company rules and retirement pension contract.
- **`korea_annual_leave`** — Simplified calculation under the Labor Standards Act Article 60 on a hire-date basis, assuming a workplace with 5+ employees and 15+ hours per week. Fiscal-year-based operation, proportional reduction for leave of absence or reduced hours, exemption of unused-leave pay under the leave-use promotion rule (Article 61), and the statute of limitations are not reflected; check the employment rules and the Ministry of Employment and Labor. Unused-leave pay (pre-tax) = daily ordinary wage (monthly ordinary wage / 209 × daily scheduled hours) × unused days; it may differ if the employment rules use the average wage.

## Connect

### Claude Desktop

Open **Settings → Connectors → Add custom connector** and enter:

- Name: `Korea Tools`
- URL: `https://korea-tools.tlschs10038.workers.dev/mcp`

### Cursor

Add the server to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project):

```json
{
  "mcpServers": {
    "korea-tools": {
      "url": "https://korea-tools.tlschs10038.workers.dev/mcp"
    }
  }
}
```

### Any Streamable HTTP MCP client

The endpoint speaks JSON-RPC 2.0 over Streamable HTTP and is stateless. No authentication, API key, or local installation is required.

```bash
curl -s https://korea-tools.tlschs10038.workers.dev/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

## Endpoint

The server is hosted on Cloudflare Workers and is accessible as a remote MCP server over HTTPS. `GET https://korea-tools.tlschs10038.workers.dev/` returns service metadata (name, version, tool names, data source, and feed last-verified date). It is stateless and requires no authentication or local installation.

## Privacy

- Do not send personal information in tool inputs. Inputs are used only to compute the response and are not stored on the server.
- Usage statistics count only the tool name, not arguments or personal data.
- No account, sign-up, or login is required.

## Version history

- **0.6.1** — Hardened validation and AI-facing metadata: strict `YYYY-MM-DD` date validation for `korea_holidays` and `korea_severance` (nonexistent dates such as 2027-02-30 are rejected; business-day counts are limited to 2026–2027), schema `minimum`/`maximum`/`default` and `category` enum in `tools/list`, error messages with example calls, `initialize` protocol negotiation with server instructions, and a `closing_31_to_90d` bucket in `korea_deadline_digest`.
- **0.6.0** — Added `korea_severance` and `korea_annual_leave` (14 tools total).
- **0.5.0** — Added `korea_property_tax`, `korea_acquisition_tax`, `korea_unemployment`, and `korea_minimum_wage` (12 tools total).
- **0.4.0** — Added `korea_holidays` and `korea_vat` (8 tools total).
- **0.3.1** — KST date handling, deadline data deduplication (41 → 35 entries), and stricter input validation.
- **0.3.0** — Added `korea_deadline_digest` (6 tools total), examples in tool descriptions, and `days_left` / `next_action` in deadline results.

## Disclaimer

This project provides general informational estimates only and is not legal, tax, or financial advice. Figures are reference values based on the inputs and published rules; verify amounts, eligibility, and deadlines against official Korean government sources (for example WETAX, Hometax, Work24, and the Ministry of Employment and Labor) or, for severance pay and annual leave, your employer's rules and retirement pension contract before applying, filing, or paying. This is an unofficial project and is not affiliated with or endorsed by any government agency. When citing results, include the source (Korea Tools MCP server or https://tlschs10038.github.io/) and the date checked.
