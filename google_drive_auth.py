"""Create a Google Drive OAuth refresh token for the Travel Anchor CRM.

Run locally:
    pip install -r requirements.txt
    Place the downloaded Google OAuth Desktop client JSON beside this file as
    client_secret.json, then run:
    python google_drive_auth.py

Copy the generated google_drive_token.json contents into Render's
GOOGLE_OAUTH_TOKEN_JSON environment variable. Never commit either JSON file.
"""
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/drive"]

def main():
    client_file = Path("client_secret.json")
    if not client_file.is_file():
        raise SystemExit(
            "Missing client_secret.json. Download an OAuth Client ID JSON "
            "of type Desktop app from Google Cloud Console."
        )
    flow = InstalledAppFlow.from_client_secrets_file(str(client_file), SCOPES)
    credentials = flow.run_local_server(port=0, access_type="offline", prompt="consent")
    output = Path("google_drive_token.json")
    output.write_text(credentials.to_json(), encoding="utf-8")
    print(f"Created {output.resolve()}")
    print("Copy the complete JSON contents into Render: GOOGLE_OAUTH_TOKEN_JSON")

if __name__ == "__main__":
    main()
