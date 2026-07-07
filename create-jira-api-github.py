from flask import Flask, request
import requests
from requests.auth import HTTPBasicAuth
import json

app = Flask(__name__)

@app.route("/createJIRA", methods=['POST'])
def create_jira():

    data = request.get_json(silent=True) or {}
    comment_body = data.get("comment", {}).get("body", "")

    if comment_body.strip() != "/jira":
        return "Comment should be only /jira"
    
    url = "https://rakeshaedurkala.atlassian.net/rest/api/3/issue"

    API_TOKEN = "ATATT3xFfGF0qLu2Dwdf__O4H8HEaogPM0NT60sm6HVZxUeUHXajHjPC0l_sq9NlOn0aVyXVpDimR2oc-a1_tzrvyKKk04yBCbD973Cetfa2MtOVAgroax_5qH2pW1f0sADu7VExNPpmVOwMYcJC-YC1l00ezHpZ9JZCqrDTPSjX7ywy0XJmcbk=F837F616"

    auth = HTTPBasicAuth("rakeshaedurkala@gmail.com", API_TOKEN)

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    payload = json.dumps({
        "fields": {
            "description": {
                "content": [
                    {
                        "content": [
                            {
                                "text": "My first jira ticket",
                                "type": "text"
                            }
                        ],
                        "type": "paragraph"
                    }
                ],
                "type": "doc",
                "version": 1
            },
            "issuetype": {
                "id": "10008"
            },
            "project": {
                "key": "ROC"
            },
            "summary": "My first JIRA ticket"
        }
    })

    

    response = requests.request(
        "POST",
        url,
        data=payload,
        headers=headers,
        auth=auth
    )

    return json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": "))

app.run("0.0.0.0")