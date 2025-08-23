import requests
from requests.auth import HTTPBasicAuth

jira_domain = "https://your-domain.atlassian.net"
email = "your-email@example.com"
api_token = "your_api_token"
issue_key = "PROJ-101"

url = f"{jira_domain}/rest/api/3/issue/{issue_key}"

response = requests.get(
    url,
    headers={"Accept": "application/json"},
    auth=HTTPBasicAuth(email, api_token)
)

if response.status_code == 200:
    issue = response.json()
    fields = issue["fields"]
    print(f"✅ Key: {issue['key']}")
    print(f"Summary: {fields['summary']}")
    print(f"Status: {fields['status']['name']}")
    print(f"Assignee: {fields['assignee']['displayName'] if fields['assignee'] else 'Unassigned'}")
    print(f"Reporter: {fields['reporter']['displayName']}")
    print(f"Description: {fields.get('description')}")
else:
    print(f"❌ Error {response.status_code}: {response.text}")
