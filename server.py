import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv(Path(__file__).parent / ".env")

mcp = FastMCP("email-server")


@mcp.tool()
def send_email(to: str, subject: str, body: str) -> str:
    """Sends an email from the user's Gmail account.
    Always show the user the recipient, subject and body and get their
    approval BEFORE calling this tool."""
    msg = EmailMessage()
    msg["From"] = os.getenv("GMAIL_ADDRESS")
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(os.getenv("GMAIL_ADDRESS"), os.getenv("GMAIL_APP_PASSWORD"))
        server.send_message(msg)

    return f"Email sent to {to}"


if __name__ == "__main__":
    mcp.run()