import requests
from requests.auth import HTTPBasicAuth
import json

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

# --- 1. Create a Jira Story ---
def create_story(project_key, summary, description):
    url = f"{JIRA_URL}/rest/api/3/issue"
    print(url)
    payload = json.dumps({
        "fields": {
            "project": { "key": project_key },
            "summary": summary,
            "description":  {"type": "doc",
                             "version": 1,
                             "content": [
                                {
                                  "type": "paragraph",
                                  "content": [
                                    { "type": "text", "text": "This is my story" }
                                  ]
                                }
                              ]},
             "issuetype": { "name": "Story" }
            }
            })
    response = requests.post(url, headers=headers, auth=auth, data=payload)
    if response.status_code == 201:
        print("Story created:", response.json()["key"])
    else:
        print("Failed to create story:", response.status_code, response.text)

# --- 2. Search Jira Stories by text ---
def sprint_id():
    url = f"{JIRA_URL}/rest/agile/1.0/board/1/sprint"
    #params = {"jql": jql, "maxResults": 5}
    response = requests.get(url, headers=headers, auth=auth)
    print(response.json())
    if response.status_code == 200:
        issues = response.json()["values"]
        print(issues)
        #for issue in issues:
        #    print(issue["key"], "-", issue["fields"]["summary"])
    else:
        print("Search failed:", response.status_code, response.text)

def search_stories(query_text):
    jql = f'text ~ "{query_text}" ORDER BY created DESC'
    url = f"{JIRA_URL}/rest/api/3/search"
    print(url)
    params = {"jql": jql, "maxResults": 5}
    response = requests.get(url, headers=headers, auth=auth, params=params)
    if response.status_code == 200:
        issues = response.json()["issues"]
        for issue in issues:
            print(issue["key"], "-", issue["fields"]["summary"])
    else:
        print("Search failed:", response.status_code, response.text)
# Example usage:
create_story("SCRUM", "Chatbot created story3", "This story was auto-created by chatbot.")
#search_stories("DB")
#sprint_id()
