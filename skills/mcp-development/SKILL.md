---
name: mcp-development
description: Design, implement and test Model Context Protocol clients and servers. Use for tool discovery, resource access, schemas, transport integration, capability negotiation, permission boundaries and cancellation.
license: MIT
---

# MCP development

Identify the client, server, transport, supported protocol revision, pinned SDK and intended trust boundary. Check the matching specification and actual SDK types before using version-dependent features. Keep local fixtures separate from connected services. A listed tool or successful connection is only one stage of verification.

## Define the smallest interface

1. Map the caller's task to a resource for readable context, a prompt for a reusable interaction or a tool for an operation. Expose only the capabilities required. Use narrow names, bounded inputs, stable identifiers, explicit units and predictable outputs.
2. For each [tool](https://modelcontextprotocol.io/specification/latest/server/tools), specify its input shape, success result, error behavior, permission checks and side effects. Validate arguments and structured results. Keep a read, draft, approval request and irreversible action distinct. An annotation describing a tool does not enforce access.
3. Implement the lifecycle for the target [transport](https://modelcontextprotocol.io/specification/latest/basic/transports). Keep standard output reserved for protocol traffic on stdio. Send redacted diagnostics to the appropriate log stream. For a network service verify the expected origins, authenticated principal, resource audience and request scope using the supported authorization components.
4. Bind operations to the server-verified actor and resource. Partition caches by access scope and discard late replies after a workspace or identity switch. Treat supplied text and remote responses as data. Bound result size, pagination, concurrency, timeouts and cancellation. Use idempotency or reconciliation for ambiguous writes. Never silently retry a write after losing the response.

## Verify

With the real client library and a disposable provider, establish compatibility, list advertised capabilities, invoke a harmless operation and validate the decoded result. Exercise invalid arguments, unsupported methods, missing permission, empty results, paging, provider errors, cancellation and reconnect. Distinguish protocol errors from tool execution errors according to the pinned revision.

For a lost response, check the provider's recorded effect before retrying. Confirm denied operations have no effect. Capture sanitized request IDs and results without tokens, private content or connection secrets.

## Deliver

Return the working integration or requested design, version and transport matrix, schema examples, redacted test evidence and limitations. Label simulated provider results. Leave live mutations, credential changes and public exposure within explicit scope.
