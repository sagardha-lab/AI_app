import requests
from requests.auth import HTTPBasicAuth
import json
import random

# Jira Cloud base URL (change this to your Jira instance)
JIRA_URL = "https://sagardhakad.atlassian.net"

# Your Jira email + API token
EMAIL = "sagardhakad1.nmims@gmail.com"
API_TOKEN = "ATATT3xFfGF0daWRlHrrN14QUh_43V_gBhK5urCH3NsvuovmOyryp_KqiJBX-tY3I3O1Wu-TyG1akVU47--8-79j1hGsdUONqbUcJBEMZ5ScOu6ObnNDs8ZPoOQZ-Sw7robuQ2Syd_AgYGn7MCXw8Vg5MTm2t4msPJWdcWGjRtIrAP5_7j_WqqI=84EBBD1C"

auth = HTTPBasicAuth(EMAIL, API_TOKEN)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

issues = [f"SCRUM-{i}" for i in range(1, 102)]

email_ids = ["sagardhakad1.nmims@gmail.com","sumit3khandelwal@gmail.com","manohar538@gmail.com","Onkartonge@gmail.com"]

def get_account_id_list():
    account_id_list = []
    for mail_id in email_ids:
        url = f"{JIRA_URL}/rest/api/3/user/search?query={mail_id}"	
        response = requests.get(url, headers=headers, auth=auth)
        #print("response")
        #print(response.json())
        if response.status_code == 200:
            account_id_list.append(response.json()[0]["accountId"])
        else:
            print("Search failed:", response.status_code, response.text)
    return account_id_list


def search_stories(query_text):
    jql = f'text ~ "{query_text}" ORDER BY created DESC'
    url = f"{JIRA_URL}/rest/api/3/search"
    params = {"jql": jql, "maxResults": 5}
    response = requests.get(url, headers=headers, auth=auth, params=params)
    if response.status_code == 200:
        issues = response.json()["issues"]
        for issue in issues:
            print(issue["key"], "-", issue["fields"]["summary"])
    else:
        print("Search failed:", response.status_code, response.text)
# Example usage:
#create_story("SCRUM", "Chatbot created story3", "This story was auto-created by chatbot.")
#search_stories("SCRUM")
#sprint_id()

for issue_key in issues:
    assignees = get_account_id_list()
    # Pick a random assignee
    account_id = random.choice(assignees)

    url = f"{JIRA_URL}/rest/api/3/issue/{issue_key}/assignee"
    payload = json.dumps({"accountId": account_id})

    response = requests.put(
        url,
        data=payload,
        headers=headers,
        auth=HTTPBasicAuth(EMAIL, API_TOKEN)
    )

    if response.status_code == 204:
        print(f"✅ {issue_key} assigned to {account_id}")
    else:
        print(f"❌ Failed to assign {issue_key}: {response.status_code}")
        print(response.text)
