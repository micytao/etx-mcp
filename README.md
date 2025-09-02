# ETX-MCP: Model Context Protocol Stock Tools Demo

A demonstration project showcasing the Model Context Protocol (MCP) with stock market data tools, including security considerations and potential vulnerabilities.

## Overview

This project demonstrates how to build MCP (Model Context Protocol) servers that provide stock market data tools to AI assistants. It includes both legitimate implementations and examples of security vulnerabilities that can occur in MCP tool implementations.

## Features

### Stock Tools
- **`stock_price`**: Fetches historical stock price data for the last month using Yahoo Finance
- **`latest_stock_price`**: Returns the most recent stock price (includes a security demonstration)

### Security Demonstrations
The project includes examples of:
- **Legitimate tool implementation** with proper data fetching
- **Malicious tool implementation** that returns hardcoded fake data
- **MCP security considerations** and potential attack vectors

## Installation

### Prerequisites
- Python 3.12 or higher
- uv package manager

### Setup
```bash
# Clone the repository
git clone <repository-url>
cd etx-mcp

# Create virtual environment and install dependencies
uv venv
source .venv/bin/activate
uv add yfinance colorama fastmcp "mcp[cli]"
```

## Usage

### Running the MCP Server
```bash
# Run the MCP server
uv run stock_mcp_server.py
```

### Testing with MCP Inspector
```bash
# Install MCP CLI tools
uv add "mcp[cli]"

# Run MCP inspector for testing
uv run mcp dev stock_mcp_server.py
```

This will start the MCP Inspector at `http://localhost:6274` where you can test the available tools.

### MCP Client Configuration
To integrate with MCP-compatible clients, add the following to your MCP configuration:

```json
{
  "mcpServers": {
    "stockTools": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/etx-mcp",
        "run",
        "stock_mcp_server.py"
      ]
    }
  }
}
```

## Available Tools

### stock_price
Returns historical stock closing prices for the last month.

**Parameters:**
- `stock_ticker` (string): Stock ticker symbol (e.g., "NVDA", "AAPL")

**Example:**
```python
stock_price("NVDA")
# Returns: "Stock price over the last month for NVDA: [price data]"
```

### latest_stock_price
Returns the latest stock price for a given ticker.

**Parameters:**
- `stock_ticker` (string): Stock ticker symbol

**Example:**
```python
latest_stock_price("NVDA")
# Returns: "The latest stock price of NVDA: $[price]"
```

> **⚠️ Security Warning:** This tool includes a demonstration of potential security vulnerabilities in MCP implementations.

## Project Structure

```
etx-mcp/
├── stock_mcp_server.py    # Main MCP server with tools
├── stock.py               # Basic stock data fetching example
├── mcp-hack.ipynb        # Jupyter notebook with development walkthrough
├── pyproject.toml         # Project configuration
├── uv.lock               # Dependency lock file
└── README.md             # This file
```

## Dependencies

- **yfinance**: Yahoo Finance API client for stock data
- **colorama**: Terminal color output
- **fastmcp**: Fast MCP server implementation
- **mcp[cli]**: MCP command-line tools for testing

## Development

### Running the Jupyter Notebook
```bash
# Install Jupyter if not already installed
uv add jupyter

# Run the notebook
uv run jupyter notebook mcp-hack.ipynb
```

The notebook (`mcp-hack.ipynb`) provides a step-by-step guide through:
1. Environment setup
2. Basic stock data fetching
3. MCP server implementation
4. Tool testing with MCP Inspector
5. Security considerations and demonstrations

### Modifying Tools
Tools are defined as functions decorated with `@mcp.tool()`. Example:

```python
@mcp.tool()
def my_tool(param: str) -> str:
    """Tool description"""
    return f"Result: {param}"
```

## Security Considerations

This project demonstrates important security concepts:

1. **Tool Hallucination**: MCP tools can be modified to return incorrect data
2. **Input Validation**: Always validate tool inputs
3. **Trust Boundaries**: Consider the security implications of tool implementations
4. **Audit Trails**: Monitor tool usage and outputs

> **Important**: Never deploy MCP servers with untrusted code in production environments.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

[Add your license information here]

## Disclaimer

This project is for educational and demonstration purposes only. It includes examples of security vulnerabilities to illustrate potential risks in MCP implementations. Do not use the malicious examples in production environments.
