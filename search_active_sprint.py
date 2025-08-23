import requests
from requests.auth import HTTPBasicAuth

# Jira details
jira_domain = "https://sagardhakad.atlassian.net"
email = "sagardhakad1.nmims@gmail.com"
api_token = "ATATT3xFfGF0daWRlHrrN14QUh_43V_gBhK5urCH3NsvuovmOyryp_KqiJBX-tY3I3O1Wu-TyG1akVU47--8-79j1hGsdUONqbUcJBEMZ5ScOu6ObnNDs8ZPoOQZ-Sw7robuQ2Syd_AgYGn7MCXw8Vg5MTm2t4msPJWdcWGjRtIrAP5_7j_WqqI=84EBBD1C"
board_id = 1   # replace with your board ID

url = f"{jira_domain}/rest/agile/1.0/board/{board_id}/sprint?state=active"
print(url)

# Make request
response = requests.get(
    url,
    headers={"Accept": "application/json"},
    auth=HTTPBasicAuth(email, api_token)
)

# Handle response
if response.status_code == 200:
    data = response.json()
    active_sprints = data.get("values", [])
    
    if not active_sprints:
        print("⚠️ No active sprint found for this board.")
    else:
        print("✅ Active Sprint(s):")
        for sprint in active_sprints:
            print(f"- Name: {sprint['name']}")
            print(f"  ID: {sprint['id']}")
            print(f"  State: {sprint['state']}")
            print(f"  Start: {sprint.get('startDate')}")
            print(f"  End:   {sprint.get('endDate')}")
            print(f"  Goal:  {sprint.get('goal')}\n")
else:
    print(f"❌ Error {response.status_code}: {response.text}")
