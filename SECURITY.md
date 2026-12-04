# 🔒 Security Policy

## 🛡️ Supported Deployment Model & Scope

This package is designed strictly as a **local, single-user `stdio` MCP server** for development and prototyping:

- **Supported transport:** Local `stdio` only. Network transports (SSE / HTTP / Streamable HTTP) are disabled.
- **No inbound authentication:** The server authenticates downstream to IBM watsonx.data using local process-level credentials (SaaS API key or CPD credentials) and does not implement inbound client authentication. Do **not** wrap or expose this server over a network or unauthenticated proxy.
- **Hosted / production deployments:** For remote, multi-user, or production MCP deployments, use the official **[IBM watsonx.data Remote MCP Server](https://www.ibm.com/docs/en/watsonxdata/premium/2.2.x?topic=service-watsonxdata-remote-model-context-protocol-mcp-server)**.

## 📋 Supported Versions

Only the latest version of this project is maintained. Older versions are not maintained or patched.

## 🚨 Reporting a Vulnerability

If you discover a security vulnerability in this repository, please report it by emailing MAINTAINERS with the following details:

- 📝 A description of the issue
- 🔄 The steps you took to reproduce the issue
- 📊 Affected versions
- 🛡️ Mitigation strategies, if known

Our vulnerability management team will acknowledge receipt of your report within 3 working days. We follow a 60-day disclosure timeline to address security issues.