# Korea Tools

Korea Tools MCP server — a remote Model Context Protocol (MCP) server providing practical Korean deadline, net salary, income tax, benefit-matching, and car-tax tools for AI assistants.

- Version: 0.3.1
- Remote MCP endpoint: https://korea-tools.tlschs10038.workers.dev/mcp
- Transport: Streamable HTTP (stateless JSON-RPC 2.0)
- Auth: none — free, no sign-up
- MCP Registry: `io.github.tlschs10038/korea-tools`
- Repository: https://github.com/tlschs10038/korea-tools

## Tools (6)

| Tool | Description |
| --- | --- |
| `korea_deadlines` | Find upcoming Korean contest, grant, and developer-benefit deadlines with source links. Past deadlines are excluded; rolling items can be included. |
| `korea_net_salary` | Calculate 2026 Korean monthly net (take-home) salary from gross pay (four insurances and income tax). |
| `korea_income_tax` | Estimate Korean income tax: year-end settlement (`year_end`) or comprehensive income tax (`comprehensive`, with local income tax and prepaid tax deduction). |
| `korea_benefit_match` | Match a profile (student, graduate student, developer, founder, youth; interests; age) to Korean grants, contests, and developer benefits. |
| `korea_car_tax` | Calculate annual Korean automobile tax for a private passenger car (displacement brackets, vehicle-age reduction, local education tax, January prepayment discount, EV flat rate). |
| `korea_deadline_digest` | Weekly/monthly digest of Korean contest, grant, and developer-benefit deadlines grouped by urgency (`<=7d`, `<=14d`, `<=30d`, rolling), with counts and top items per bucket. |

## Parameters

All date calculations use Asia/Seoul (KST).

| Tool | Required | Optional |
| --- | --- | --- |
| `korea_deadlines` | — | `keyword` (string), `category` (string), `within_days` (integer 0–365), `include_rolling` (boolean, default `true`; ignored when `within_days` is set), `limit` (integer 1–50, default 20) |
| `korea_net_salary` | `monthly_gross_krw` (number) | `dependents` (integer, default 1), `tax_free_meal_krw` (number 0–200000, default 0) |
| `korea_income_tax` | `mode` (`year_end` \| `comprehensive`) | `annual_gross_krw` (number, `year_end`), `dependents` (integer, default 1, `year_end`), `taxable_income_krw` (number, `comprehensive`), `tax_credit_krw` (number, default 0), `prepaid_tax_krw` (number; `balance_krw` is `null` if omitted) |
| `korea_benefit_match` | — | `profile` (string), `interests` (string[]), `age` (integer 0–150), `within_days` (integer 0–365), `limit` (integer 1–30, default 10) |
| `korea_car_tax` | `displacement_cc` (number, for `ice`) | `vehicle_type` (`ice` \| `ev`, default `ice`), `first_registered_year` (integer), `basis_year` (integer, default 2026) |
| `korea_deadline_digest` | — | `days` (integer 1–90, default 30), `keyword` (string), `limit_per_bucket` (integer 1–20, default 5) |

## Endpoint

The server is hosted on Cloudflare Workers and is accessible as a remote MCP server over HTTPS. It is stateless and requires no authentication or local installation.

## Version history

- **0.3.1** — KST date handling, deadline data deduplication (41 → 35 entries), and stricter input validation.
- **0.3.0** — Added `korea_deadline_digest` (6 tools total), examples in tool descriptions, and `days_left` / `next_action` in deadline results.

## Disclaimer

This project provides general informational estimates only and is not legal, tax, or financial advice. Verify amounts and deadlines against official Korean government sources before acting.
