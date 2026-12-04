
# Watsonx.data Document Library Retrieval MCP Server

> [!IMPORTANT]
> **Local Development Only (`stdio` transport)**
> This package is intended strictly for **local development and prototyping** using the MCP `stdio` transport. It does **not** expose an HTTP/SSE endpoint and is not designed to be deployed as a shared or hosted network service.
>
> For **production, hosted, or remote HTTP** deployments, use the official **[IBM watsonx.data Remote MCP Server](https://www.ibm.com/docs/en/watsonxdata/premium/2.2.x?topic=service-watsonxdata-remote-model-context-protocol-mcp-server)**.

The **Watsonx.data Document Library Retrieval MCP Server** is a Model Context Protocol (MCP)-compliant local server that seamlessly connects AI agents with document libraries in watsonx.data, enabling intelligent data retrieval and interaction.

## Key Features

- **Dynamic Discovery & Registration**  
  Automatically detects and registers document libraries as MCP tools.

- **Natural Language Interface**  
  Query document libraries using conversational language and receive human-readable responses.

- **Minimal Configuration**  
  Run locally with simple setup requirements and zero complex configurations.

- **Framework-Agnostic Integration**  
  Plug directly into the preferred agentic frameworks with native MCP compatibility.

---

## Overview

- **Protocol**: Model Context Protocol (MCP)  
- **Purpose**: Acts as a bridge between agentic AI frameworks and watsonx.data document libraries  
- **Supported Environments**: IBM Cloud Pak for Data (CPD), Watsonx SaaS  
- **Agent Compatibility**: The agentic framework must support the MCP standard over `stdio` transport.  
  _Note: This server will not function with agents that do not support MCP over `stdio`. For remote/HTTP MCP integrations, use the [IBM watsonx.data Remote MCP Server](https://www.ibm.com/docs/en/watsonxdata/premium/2.2.x?topic=service-watsonxdata-remote-model-context-protocol-mcp-server)._

---

## Prerequisites

- Python version **3.11** or later  
- Access to your **CPD or SaaS environment**  
- Access credentials and a **CA certificate bundle** for CPD  
- Ensure your **agent framework supports MCP over `stdio` transport**

---

## Getting CA Bundle for CPD

1. Login to your OpenShift cluster:

    ```bash
    oc login -u kubeadmin -p '<your_openshift_password>' https://<your_openshift_cpd_url>:6443
    ```

2. Extract the root CA bundle:

    ```bash
    oc get configmap kube-root-ca.crt -o jsonpath='{.data.ca\.crt}' > cabundle.crt
    ```

NOTE: Please use open shift login command. The user and password will be open shift portal login username and password 

---

## Setup

### Step 1: Install Python

- Official Installer: [https://www.python.org/downloads/](https://www.python.org/downloads/)

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the virtual environment

```bash
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows
```

### Step 4: Install the `uv` package manager

```bash
pip install uv
```

- `uv` package: [https://pypi.org/project/uv/](https://pypi.org/project/uv/)

### Step 5: Install the MCP server package

```bash
pip install ibm-watsonxdata-dl-retrieval-mcp-server
```

---

## Configuration

### For Cloud Pak for Data (CPD):

```bash
export CPD_ENDPOINT="<cpd-endpoint>"
export CPD_USERNAME="<cpd-username>"
export CPD_PASSWORD="<cpd-password>"
export CA_BUNDLE_PATH="<absolute_path_to_cabundle.crt>"
export LH_CONTEXT="CPD"
```
NOTE:
* For CPD_ENDPOINT use endpoint url for installed CPD. Example: "https://cpd-cpd-instance.apps.perf10.5y2z.openshiftapps.com" 
* For CPD_USERNAME and CPD_PASSWORD use the username and password used to login to CPD.

### For Watsonx SaaS:

```bash
export WATSONX_DATA_API_KEY="<api-key>"
export WATSONX_DATA_RETRIEVAL_ENDPOINT="<retrieval-service-endpoint>"
export DOCUMENT_LIBRARY_API_ENDPOINT="<document-library-endpoint>"
export WATSONX_DATA_TOKEN_GENERATION_ENDPOINT="<token-generation-endpoint>"
export LH_CONTEXT="SAAS"
```
NOTE: 
* For DOCUMENT_LIBRARY_API_ENDPOINT please use the endpoint url corresponding to region from here: https://cloud.ibm.com/apidocs/data-ai-common-core#endpoint-url.
Example: https://api.ca-tor.dai.cloud.ibm.com 
* For WATSONX_DATA_RETRIEVAL_ENDPOINT please use the watsonx.data endpoint.
Example : https://console-ibm-cator.lakehouse.saas.ibm.com 
* For WATSONX_DATA_TOKEN_GENERATION_ENDPOINT please use the endpoint url from here: https://cloud.ibm.com/apidocs/iam-identity-token-api#endpoints .
Example: https://iam.cloud.ibm.com 

---

## Running the Server

```bash
uv run ibm-watsonxdata-dl-retrieval-mcp-server
```

The server runs exclusively in **`stdio`** transport mode (equivalent to `--transport stdio`) and communicates over standard input/output without opening any network port.

```bash
uv run ibm-watsonxdata-dl-retrieval-mcp-server --transport stdio
```

> **Note:** SSE transport (`--transport sse`) and `--port` have been removed. For remote or hosted HTTP MCP deployments, use the [IBM watsonx.data Remote MCP Server](https://www.ibm.com/docs/en/watsonxdata/premium/2.2.x?topic=service-watsonxdata-remote-model-context-protocol-mcp-server).

---

## Integrating with WXO 

Prerequisite:  

Install WXO ADK and complete the initial setup. Refer documentation for more details: https://developer.watson-orchestrate.ibm.com 

### Transport: STDIO

To add the MCP server in stdio transport with WXO refer the example below.

1. create connection
```bash 
orchestrate connections add -a <app id>
``` 
2. Configure connection
```bash 
orchestrate connections configure --app-id <app id> --environment draft -t team -k key_value
```
3. Setting credentials
```bash 
orchestrate connections set-credentials --app-id=<app id> --env draft -e WATSONX_DATA_API_KEY="<api_key>" -e WATSONX_DATA_RETRIEVAL_ENDPOINT="<wxd retrieval endpoint>" -e DOCUMENT_LIBRARY_API_ENDPOINT="<DL endpoint>" -e WATSONX_DATA_TOKEN_GENERATION_ENDPOINT="<token generation endpoint>" -e LH_CONTEXT="SAAS"
```
Example for SaaS:
```bash  
orchestrate toolkits import \
    --kind mcp \
    --name "mcp-toolkit" \
    --description "mcp server for watsonx retrival service" \
    --package "ibm-watsonxdata-dl-retrieval-mcp-server" \
    --command "uv run ibm-watsonxdata-dl-retrieval-mcp-server --transport stdio" \
    --language python \
    --tools "*" \
    --app-id <app id>
```

> **Hosted / Remote MCP with WXO:** If you need a hosted or remote HTTP MCP server for watsonx Orchestrate (or any other production deployment), use the official [IBM watsonx.data Remote MCP Server](https://www.ibm.com/docs/en/watsonxdata/premium/2.2.x?topic=service-watsonxdata-remote-model-context-protocol-mcp-server) instead of exposing this local `stdio` server over a network.

Refer wxo documentation for more details: https://www.ibm.com/docs/en/watsonx/watson-orchestrate/base?topic=tools-importing-from-mcp-server

---

## Integrating with other Agentic Frameworks
For a local `stdio` integration example using LangChain / LangGraph, see `examples/langchain_agent_stdio.ipynb`.

> **Note:** SSE-only examples (including the previous LangChain SSE and Llama Stack SSE notebooks) were removed with SSE transport. For HTTP-only or hosted agent runtimes (such as Llama Stack), connect to the official [IBM watsonx.data Remote MCP Server](https://www.ibm.com/docs/en/watsonxdata/premium/2.2.x?topic=service-watsonxdata-remote-model-context-protocol-mcp-server).

## Limitations & Security Notes

- **Local single-user `stdio` only:** This server authenticates downstream to watsonx.data using process-level environment credentials and has no inbound authentication layer. Do **not** wrap or expose it behind an unauthenticated network proxy or HTTP bridge. For multi-user, hosted, or production environments, use the [IBM watsonx.data Remote MCP Server](https://www.ibm.com/docs/en/watsonxdata/premium/2.2.x?topic=service-watsonxdata-remote-model-context-protocol-mcp-server).
- Environment credentials **cannot be changed during runtime**.
  - To change credentials, either:
    - Start a new server with new env variables, OR
    - Source new environment variables and restart the server.

### Tool Naming

Each document library is registered with a unique tool name:

> `tool_name = <library_name><library_id>`

Example:

```bash
invoice_document_library77e4b4dd_479e_4406_acc4_ce154c96266c
```