"""Create a new Gmail draft with the updated PDF attached."""

import json
import base64
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from pathlib import Path

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

CREDS_FILE = "C:/Users/fbrun/.claude/google-credentials/authorized_user.json"
PDF_PATH = "content/blog/pilots-stall-at-70-80/Why-Claims-AI-Pilots-Stall-at-70-80-Percent.pdf"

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

# Check if there's an existing thread with Ruben about this topic
results = gmail.users().messages().list(userId="me", q="to:rjohn@trueaim.ai subject:\"Latest Blog Post for the Week\"", maxResults=5).execute()
thread_id = None
message_id_header = None
if results.get("messages"):
    msg_detail = gmail.users().messages().get(userId="me", id=results["messages"][0]["id"], format="metadata").execute()
    thread_id = msg_detail["threadId"]
    headers = {h["name"]: h["value"] for h in msg_detail["payload"]["headers"]}
    message_id_header = headers.get("Message-Id")
    print(f"Found existing thread: {thread_id}")

# Build the email
msg = MIMEMultipart()
msg["to"] = "rjohn@trueaim.ai"
msg["subject"] = "Latest Blog Post for the Week"
if message_id_header:
    msg["In-Reply-To"] = message_id_header
    msg["References"] = message_id_header

body = MIMEText("Hey Ruben,\n\nHere is the latest blog post for the week. See attached.\n\nBest,\nFrederic")
msg.attach(body)

# Attach PDF
pdf_path = Path(PDF_PATH)
with open(pdf_path, "rb") as f:
    attachment = MIMEApplication(f.read(), _subtype="pdf")
    attachment.add_header("Content-Disposition", "attachment", filename=pdf_path.name)
    msg.attach(attachment)

# Create draft (in existing thread if found)
raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
draft_body = {"message": {"raw": raw}}
if thread_id:
    draft_body["message"]["threadId"] = thread_id

draft = gmail.users().drafts().create(userId="me", body=draft_body).execute()
print(f"Draft created — ID: {draft['id']}, Thread: {draft['message']['threadId']}")
