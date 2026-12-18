# Korea Tools

Korea Tools MCP server — a remote Model Context Protocol (MCP) server providing practical Korean everyday-life, salary, tax, benefit, and car-tax tools for AI assistants.

- Remote MCP endpoint: https://korea-tools.tlschs10038.workers.dev/mcp
- Transport: Remote MCP over HTTPS (Streamable HTTP)
- MCP Registry: `io.github.tlschs10038/korea-tools`
- Repository: https://github.com/tlschs10038/korea-tools

## Tools (5)

| Tool | Description |
| --- | --- |
| `korea_deadlines` | Look up upcoming Korean deadlines and important dates. |
| `korea_net_salary` | Estimate Korean net (take-home) salary from gross pay. |
| `korea_income_tax` | Estimate Korean income tax. |
| `korea_benefit_match` | Match Korean public benefits / support programs to a user's situation. |
| `korea_car_tax` | Estimate Korean automobile tax. |

## Install / Connect

Add the remote server to your MCP client configuration:

```json
{
  "mcpServers": {
    "korea-tools": {
      "url": "https://korea-tools.tlschs10038.workers.dev/mcp"
    }
  }
}
```

No local installation is required — connect your MCP client directly to the remote endpoint above.

## Registry

Listed in the MCP Registry as `io.github.tlschs10038/korea-tools`.

## Notes

Results are estimates for general information and do not constitute tax, legal, or financial advice. Verify important figures with official Korean sources.
