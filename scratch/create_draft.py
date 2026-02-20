"""Create a Gmail draft with the latest blog post PDF attached."""

import json
import base64
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from pathlib import Path

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

CREDS_FILE = "credentials/authorized_user.json"
PDF_PATH = "content/blog/pilots-stall-at-70-80/post.pdf"

# Authenticate
with open(CREDS_FILE) as f:
    data = json.load(f)

creds = Credentials(
    token=None,
    refresh_token=data["refresh_token"],
    token_uri=data["token_uri"],
    client_id=data["client_id"],
    client_secret=data["client_secret"],
    scopes=data["scopes"],
)
creds.refresh(Request())

gmail = build("gmail", "v1", credentials=creds)

# Build the email
msg = MIMEMultipart()
msg["to"] = "rjohn@trueaim.ai"
msg["subject"] = "Latest Blog Post for the Week"

body = MIMEText("Hey Ruben,\n\nHere is the latest blog post for the week. See attached.\n\nBest,\nFrederic")
msg.attach(body)

# Attach PDF
pdf_path = Path(PDF_PATH)
with open(pdf_path, "rb") as f:
    attachment = MIMEApplication(f.read(), _subtype="pdf")
    attachment.add_header("Content-Disposition", "attachment", filename=pdf_path.name)
    msg.attach(attachment)

# Create draft
raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
draft = gmail.users().drafts().create(userId="me", body={"message": {"raw": raw}}).execute()

print(f"Draft created — ID: {draft['id']}")
