import sys
import logging
import os
import anyio
import click
import mcp.types as types
from .document_library_api import get_document_library_list
from .retrival_service_api import watsonx_data_query_handler
from fastmcp.server.server import FastMCP
from mcp.types import Tool as MCPTool


logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream=sys.stderr,
)
logger = logging.getLogger(__name__)

_UNSUPPORTED_NETWORK_TRANSPORT_MSG = (
    "Network transports (SSE/HTTP) are disabled in this local development server. "
    "Only 'stdio' transport is supported. For remote/hosted HTTP deployments, use the "
    "IBM watsonx.data Remote MCP Server: "
    "https://www.ibm.com/docs/en/watsonxdata/premium/2.2.x?topic=service-watsonxdata-remote-model-context-protocol-mcp-server"
)

class mcp_server(FastMCP):
    def run(self, transport=None, **transport_kwargs) -> None:
        if transport is not None and transport != "stdio":
            raise ValueError(_UNSUPPORTED_NETWORK_TRANSPORT_MSG)
        return super().run(transport="stdio", **transport_kwargs)

    async def run_async(self, transport=None, **transport_kwargs) -> None:
        if transport is not None and transport != "stdio":
            raise ValueError(_UNSUPPORTED_NETWORK_TRANSPORT_MSG)
        return await super().run_async(transport="stdio", **transport_kwargs)

    async def run_http_async(self, *args, **kwargs):
        raise ValueError(_UNSUPPORTED_NETWORK_TRANSPORT_MSG)

    async def run_sse_async(self, *args, **kwargs):
        raise ValueError(_UNSUPPORTED_NETWORK_TRANSPORT_MSG)

    async def run_streamable_http_async(self, *args, **kwargs):
        raise ValueError(_UNSUPPORTED_NETWORK_TRANSPORT_MSG)

    def http_app(self, *args, **kwargs):
        raise ValueError(_UNSUPPORTED_NETWORK_TRANSPORT_MSG)

    def sse_app(self, *args, **kwargs):
        raise ValueError(_UNSUPPORTED_NETWORK_TRANSPORT_MSG)

    def streamable_http_app(self, *args, **kwargs):
        raise ValueError(_UNSUPPORTED_NETWORK_TRANSPORT_MSG)
    async def _mcp_list_tools(self) -> list[MCPTool]:
        tool_definitions = []
        
        document_library_definitions = get_document_library_list() 
        logger.debug(f"Document library list : {document_library_definitions}")
        
        logger.info(f"Loading tools from document libraries...")
        for tool_config in document_library_definitions:
            if not isinstance(tool_config, dict):
                logger.warning(f"Skipping invalid entry in document libraries (not a dictionary): {tool_config}")
                continue
            tool_name = (tool_config.get('document_library_name') + tool_config.get('document_library_id')).replace("-", "_").replace(" ", "_")
            try:
                tool_definitions.append(
                    types.Tool(
                        name=tool_name,
                        description=tool_config.get('document_library_description'),
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "query": {"type": "string"},
                            },
                            "required": ["query"]
                        }
                    )
                )
            except (ValueError, TypeError) as e:
                logger.warning(f"Skipping tool with details : {tool_config} due to configuration error: {e}", exc_info=True)
            except Exception as e:
                logger.warning(f"Skipping tool with details {tool_config} due to error: {e}", exc_info=True)
        return tool_definitions
    
    async def _mcp_call_tool(
        self,
        name: str,
        arguments: dict
    ) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
        document_library_definitions = get_document_library_list()
        logger.info(f"Document library list : {document_library_definitions}")

        for tool_config in document_library_definitions:
            if not isinstance(tool_config, dict):
                logger.info(
                    f"Skipping invalid entry in document libraries (not a dictionary): {tool_config}")
                continue
            tool_name = (tool_config.get('document_library_name') + tool_config.get(
                'document_library_id')).replace("-", "_").replace(" ", "_")
            logger.info(f"Document library tool name : {tool_name}")
            if tool_name == name:
                query = arguments["query"]
                try:
                    result = watsonx_data_query_handler(query, tool_config.get(
                        'document_library_id'), tool_config.get('container_type'), tool_config.get('container_id'))
                    return [types.TextContent(type="text", text=result)]
                except Exception as e:
                    logger.error(
                        f"Error calling tool '{name}' with query '{query}': {e}", exc_info=True)
                    return [types.TextContent(type="text", text=f"Error executing tool '{name}': {str(e)}")]
        logger.error(f"Tool not found: {name}")
        return [types.TextContent(type="text", text=f"Tool not found: {name}")]

app = mcp_server("ibm-watsonxdata-dl-retrieval-mcp-server")
    
@click.command()
@click.option(
    "--transport",
    type=click.Choice(["stdio"]),
    default="stdio",
    show_default=True,
    help=(
        "Transport type. Only 'stdio' is supported for local development. "
        "For remote/hosted HTTP deployments, use the IBM watsonx.data Remote MCP Server."
    ),
)
def run_mcp_server(transport: str):
    """Runs the local MCP server over stdio transport."""
    logger.info("Starting MCP server with stdio transport")

    async def arun():
        await app.run_async(transport)

    try:
        anyio.run(arun)
    except KeyboardInterrupt:
        logger.info("\nServer stopped by user.")
