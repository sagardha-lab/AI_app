import requests
from requests.auth import HTTPBasicAuth
import json
import time

# Jira Cloud base URL
JIRA_URL = "https://sagardhakad.atlassian.net"

# Jira credentials
EMAIL = "sagardhakad1.nmims@gmail.com"
API_TOKEN = "ATATT3xFfGF0daWRlHrrN14QUh_43V_gBhK5urCH3NsvuovmOyryp_KqiJBX-tY3I3O1Wu-TyG1akVU47--8-79j1hGsdUONqbUcJBEMZ5ScOu6ObnNDs8ZPoOQZ-Sw7robuQ2Syd_AgYGn7MCXw8Vg5MTm2t4msPJWdcWGjRtIrAP5_7j_WqqI=84EBBD1C"

auth = HTTPBasicAuth(EMAIL, API_TOKEN)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# --- Create a Jira Story ---
def create_story(project_key, summary, description, sprint_name=None):
    url = f"{JIRA_URL}/rest/api/3/issue"

    payload = {
        "fields": {
            "project": {"key": project_key},
            "summary": summary,
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [{"type": "text", "text": description}],
                    }
                ],
            },
            "issuetype": {"name": "Story"},
        }
    }

    if sprint_name:  # Optional: add sprint field if using Jira Advanced Roadmaps/Boards
        payload["fields"]["customfield_10020"] = sprint_name  # Replace with actual Sprint field ID

    response = requests.post(url, headers=headers, auth=auth, data=json.dumps(payload))
    if response.status_code == 201:
        print("✅ Story created:", response.json()["key"], "-", summary)
    else:
        print("❌ Failed:", response.status_code, response.text)


# --- Bulk Create Stories ---
def bulk_create_stories(project_key):
    # Define story templates per team
    frontend_stories = [
        "Create login UI", "Implement dashboard", "Add user profile page",
        "Build compliance forms", "Error handling in UI", "Accessibility compliance",
        "Responsive layout", "Integrate charts for reports", "Dark mode support",
        "Frontend validations"
    ]

    api_stories = [
        "Design authentication API", "User management endpoints",
        "Compliance data submission API", "Audit logs API", "Search API",
        "Pagination and filters", "Error handling middleware",
        "Rate limiting", "JWT integration", "API documentation (Swagger)"
    ]

    db_stories = [
        "Design schema for compliance", "User table with RBAC",
        "Audit logs table", "Indexes for performance", "Backup strategy",
        "Partitioning for large data", "Data retention policy",
        "Encryption at rest", "Stored procedures for reports", "DB monitoring setup"
    ]

    # Replicate to reach ~90 stories (30 each team)
    frontend_stories *= 3
    api_stories *= 3
    db_stories *= 3

    all_stories = []
    sprint_count = 6
    #sprint_names = [f"Sprint {i+1}" for i in range(sprint_count)]
    sprint_ids = [1, 34, 35, 36, 37, 38]

    # Assign stories round robin across sprints
    for idx, story in enumerate(frontend_stories + api_stories + db_stories):
        team = "Frontend" if idx < 30 else "API" if idx < 60 else "DB"
        sprint = sprint_ids[idx % len(sprint_ids)]
        summary = f"[{team}] {story}"
        description = f"This is a {team} story for regulatory compliance under {sprint}."
        all_stories.append((summary, description, sprint))

    print(f"Total stories to be created: {len(all_stories)}")

    # Create stories one by one
    for summary, description, sprint in all_stories:
        create_story(project_key, summary, description, sprint)
        time.sleep(0.5)  # prevent hitting Jira rate limits


# --- Example Run ---
bulk_create_stories("SCRUM")
