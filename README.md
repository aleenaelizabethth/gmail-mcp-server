# Gmail MCP Server

A small MCP server in Python that lets Claude Desktop send emails
through Gmail using one tool, `send_email`.

## Setup
1. Create a virtual environment and activate it
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your Gmail address and an App Password
4. Add the server to Claude Desktop's config (command: your venv's python.exe, args: path to server.py)
5. Restart Claude Desktop

## Notes
- Uses Gmail SMTP with an App Password, not your real password
- Claude asks for approval before sending