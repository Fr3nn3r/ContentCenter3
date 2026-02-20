"""One-time OAuth flow for Google Sheets + Gmail. Run this once to generate authorized_user.json."""

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import json

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.compose",
    "https://www.googleapis.com/auth/gmail.readonly",
]

CLIENT_SECRET = "credentials/client_secret_666856196410-e910km6nl6i9tdcuisr6bifirl11hcnn.apps.googleusercontent.com.json"
AUTHORIZED_USER = "credentials/authorized_user.json"

# Force consent prompt so all scopes are granted
flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, scopes=SCOPES)
creds = flow.run_local_server(port=0, prompt="consent")

# Save token in gspread-compatible format
token_data = {
    "refresh_token": creds.refresh_token,
    "token_uri": creds.token_uri,
    "client_id": creds.client_id,
    "client_secret": creds.client_secret,
    "scopes": SCOPES,
    "universe_domain": "googleapis.com",
    "account": "",
    "expiry": creds.expiry.isoformat() if creds.expiry else "",
}
with open(AUTHORIZED_USER, "w") as f:
    json.dump(token_data, f, indent=2)

# Test Sheets
import gspread
gc = gspread.oauth(
    credentials_filename=CLIENT_SECRET,
    authorized_user_filename=AUTHORIZED_USER,
    scopes=SCOPES,
)
sheets = gc.openall()
print(f"Sheets: access to {len(sheets)} spreadsheets")

# Test Gmail
gmail = build("gmail", "v1", credentials=creds)
profile = gmail.users().getProfile(userId="me").execute()
print(f"Gmail: authorized as {profile['emailAddress']}")

print("\nAll good! You can delete this script now.")
