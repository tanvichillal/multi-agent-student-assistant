"""
Run this script to log in and generate a token file for one account/purpose.

Usage:
    python3 auth_setup.py college_gmail
    python3 auth_setup.py personal_gmail
    python3 auth_setup.py classroom
    python3 auth_setup.py calendar_personal
    python3 auth_setup.py calendar_college

Each run opens a browser window. Log in with the correct Google account
when prompted, and it will save a token_<label>.json file in this folder.

Note: any label starting with "calendar" uses calendar scopes, so you can
add as many calendar accounts as you want, e.g. calendar_personal,
calendar_college, calendar_whatever.
"""

import sys
from google_auth_oauthlib.flow import InstalledAppFlow

# Scopes needed for each purpose.
# Gmail: read-only access to messages.
# Classroom: read-only access to courses and coursework.
# Calendar: read/write, since we write deadline events here (syncs to Notion Calendar automatically).
FIXED_SCOPES = {
    "college_gmail": ["https://www.googleapis.com/auth/gmail.readonly"],
    "personal_gmail": ["https://www.googleapis.com/auth/gmail.readonly"],
    "classroom": [
        "https://www.googleapis.com/auth/classroom.courses.readonly",
        "https://www.googleapis.com/auth/classroom.coursework.me.readonly",
    ],
}
CALENDAR_SCOPES = ["https://www.googleapis.com/auth/calendar.events"]


def get_scopes(label):
    if label in FIXED_SCOPES:
        return FIXED_SCOPES[label]
    if label.startswith("calendar"):
        return CALENDAR_SCOPES
    return None


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 auth_setup.py [college_gmail|personal_gmail|classroom|calendar_<label>]")
        sys.exit(1)

    label = sys.argv[1]
    scopes = get_scopes(label)

    if scopes is None:
        print("Usage: python3 auth_setup.py [college_gmail|personal_gmail|classroom|calendar_<label>]")
        sys.exit(1)

    flow = InstalledAppFlow.from_client_secrets_file("credentials.json", scopes)
    creds = flow.run_local_server(port=0)

    token_path = f"token_{label}.json"
    with open(token_path, "w") as f:
        f.write(creds.to_json())

    print(f"Success. Saved {token_path}")


if __name__ == "__main__":
    main()