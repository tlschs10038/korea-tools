# Korea Tools

Korea Tools MCP server — a remote Model Context Protocol (MCP) server providing practical Korean everyday-life, salary, tax, benefit, and car-tax tools for AI assistants.

- Version: 0.3.1 (v0.3.1)
- Remote MCP endpoint: https://korea-tools.tlschs10038.workers.dev/mcp
- Transport: Remote MCP over HTTPS (Streamable HTTP)
- MCP Registry: `io.github.tlschs10038/korea-tools`
- Repository: https://github.com/tlschs10038/korea-tools

## Tools (6)

| Tool | Description |
| --- | --- |
| `korea_deadlines` | Look up upcoming Korean deadlines and important dates. |
| `korea_deadline_digest` | Summarize upcoming Korean deadlines and important dates in a digest. |
| `korea_net_salary` | Estimate Korean net (take-home) salary from gross pay. |
| `korea_income_tax` | Estimate Korean income tax. |
| `korea_benefit_match` | Match Korean public benefits / support programs to a user's situation. |
| `korea_car_tax` | Estimate Korean automobile tax. |

## Endpoint

- Version: 0.3.1
- Endpoint: https://korea-tools.tlschs10038.workers.dev/mcp

The server is hosted on Cloudflare Workers and is accessible as a remote MCP server over HTTPS. No local installation is required for clients that support remote MCP servers.

## Disclaimer

This project provides general informational estimates only and is not legal, tax, or financial advice. Verify amounts and deadlines against official Korean government sources before acting.
