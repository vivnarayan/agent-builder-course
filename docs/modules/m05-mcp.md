# M5 MCP and agent interoperability

Week 7 · 10 hours · starts from `m04-done`

You publish the airline tools as an MCP (Model Context Protocol) server, point your agent at it, and lock down the tool layer before M6 brings untrusted text into the conversation.

## Goals

By the end you can:

- Build an MCP server with the official Python SDK v2 against the current spec (2026-07-28, which dropped sessions in favor of stateless requests), first over stdio, then over streamable HTTP with OAuth.
- Write tool descriptions and annotations (read-only or destructive) that keep the M4 pass rate within noise when the agent calls tools over MCP, and explain why annotations are hints a client cannot trust and the confirmation gate stays in your code.
- Catch a poisoned tool description and an unversioned tool schema change with tests.
- Connect a second host, such as Claude Code, to your server and complete a reservation lookup.

## What changes in the agent

- Tool calls go over MCP to a server deployed as a second Fly app.
- The agent pins each tool description by hash and refuses tools whose description changed.
- Contract tests guard the tool schemas.

## Steps

1. **Local server.** Wrap the 14 tools as an MCP server over stdio and inspect it with MCP Inspector.
2. **Annotations.** Mark read-only and destructive tools, and rewrite descriptions where M4 traces show the model misusing a tool.
3. **Agent as client.** Switch the agent from in-process calls to the MCP server and rerun the train split.
4. **Remote server.** Streamable HTTP on Fly with OAuth.
5. **Second host.** Connect Claude Code to the remote server.
6. **Defenses.** Description pinning, a test with a poisoned description, and a contract test that fails when a schema changes without a version bump.

## Done when

`make check m=5` passes:

- Train pass^1 over MCP is within the M3 noise threshold of M4.
- The remote server rejects a call without a valid token.
- The poisoned-description test is caught.
- The contract test fails on an unversioned schema change.

**Test out:** if you have published a remote MCP server with OAuth, do steps 3 and 6.

## Sources

**Core:** [MCP architecture overview](https://modelcontextprotocol.io/docs/learn/architecture) · MCP maintainers · spec 2026-07-28 · 20 minutes. Hosts, clients, servers, transports, primitives, and the stateless model. Material older than July 2026 teaches a handshake that no longer exists.

**Optional:**

- [Understanding authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization) · MCP docs · 25 minutes. Builds a remote OAuth-protected server with the Python SDK v2 and tests it with the Inspector CLI. This is step 4.
- [Tool annotations as risk vocabulary](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/) · MCP blog · March 2026 · 11 minutes. What `readOnlyHint` and `destructiveHint` can and cannot do.
- [MCP security notification: tool poisoning attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) · Invariant Labs · April 2025 · 8 minutes. The canonical poisoning, rug-pull, and shadowing demo.

**Reference:** [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) for step 1, [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector), [security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), and [what's new in SDK v2](https://py.sdk.modelcontextprotocol.io/whats-new/) for in-memory contract tests. Skim only: the [A2A spec](https://a2a-protocol.org/latest/specification/) (v1.0) for agent-to-agent calls.

**Dropped from the original list:** the DeepLearning.AI MCP course (pre-2026 spec, no auth lessons). FastMCP is now a separate project at v4. This course uses the official SDK so the code matches the spec docs.

**Version notes:** Python SDK v2 renamed `FastMCP` to `MCPServer` (`from mcp.server import MCPServer`). Dynamic client registration is deprecated in favor of client ID metadata documents.

## Outro

Every tool now has a contract, and any MCP host can call it, your agent included. All the text the agent reads still comes from you or the customer. M6 adds the first tool that returns text written by a third party, and the injection test you write there is the first entry in the M10 attack suite.
