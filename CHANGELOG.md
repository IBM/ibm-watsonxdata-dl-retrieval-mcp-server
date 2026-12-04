# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-12-04

### Removed
- Removed SSE/HTTP network transports (`--transport sse`, `--port`, and FastMCP network entry points on `mcp_server`) to eliminate unauthenticated HTTP/SSE network exposure. For hosted/remote HTTP MCP deployments, use the official IBM watsonx.data Remote MCP Server.
- Removed SSE-only example notebooks (`examples/langchain_agent.ipynb`, `examples/llama_stack_agent.ipynb`) and SSE WXO `mcp-proxy` instructions.
- Removed unused `sse` extra from the `mcp` dependency.

### Changed
- Server now runs exclusively over `stdio` transport for local development and prototyping.
- Updated package metadata (`Beta` classifier and description), `README.md`, and `SECURITY.md` to clearly scope this package to local `stdio` development and direct hosted/production users to the official IBM watsonx.data Remote MCP Server.

### Fixed
- Replaced a debug `print()` call in `retrival_service_api.py` with `logger.debug()` logging only response keys/type to prevent `stdout` pollution and avoid logging raw retrieval payloads.
- Fixed an `UnboundLocalError` in `mcp_server._mcp_call_tool` when an unknown tool is called with an empty or skipped library list.

## [0.1.1] - 2025-08-11

### Fixed
- Fixed `stdio` transport execution and added `examples/langchain_agent_stdio.ipynb`.

## [0.1.0] - 2025-06-18

### Added
- Initial release of Watsonx.data Document Library Retrieval MCP Server
- Dynamic discovery and registration of document libraries as MCP tools
- Natural language interface for querying document libraries
- Support for SSE and stdio transports
- Integration with watsonx.data document libraries
- Framework-agnostic MCP compatibility for agentic frameworks
- Minimal configuration deployment with zero complex setup requirements