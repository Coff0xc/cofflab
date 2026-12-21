# Discourse MCP HTTP transport DNS rebinding 借用伺服器端 API key

Snapshot recorded 2026-12-21 UTC. PoC code is not included in this snapshot.

- Upstream report: https://bugbounty.wiki/r/discourse-dns-rebinding-in-discourse-mcp-allows-use-of-server-held-discourse-api
- Product: @discourse/mcp 0.2.8 (commit 98fe202bff88c69148e2d004358ca459fb93a454), --transport http
- Fixed: 0.2.9 (commit 0064a760a00ba4ca63045bb2cc660290989f5935, https://github.com/discourse/discourse-mcp/commit/0064a760a00ba4ca63045bb2cc660290989f5935)
- Rating: HackerOne critical, CVSS 9.6 (version/vector not published)
