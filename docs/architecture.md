# Architecture summary

Local MCP server with stdio by default and optional loopback-only HTTP behind a strict gate: method and CORS denial, exact loopback Host, Origin checked when present, owner token compared in constant time, body cap and timeout, all before any tool runs. See `docs/ARQUITETURA.md` for the full description in Portuguese.
