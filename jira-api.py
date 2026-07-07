# This code sample uses the 'requests' library:
# http://docs.python-requests.org
import requests
from requests.auth import HTTPBasicAuth
import json

url = "https://rakeshaedurkala.atlassian.net/rest/api/3/project"

API_TOKEN = "ATATT3xFfGF0qLu2Dwdf__O4H8HEaogPM0NT60sm6HVZxUeUHXajHjPC0l_sq9NlOn0aVyXVpDimR2oc-a1_tzrvyKKk04yBCbD973Cetfa2MtOVAgroax_5qH2pW1f0sADu7VExNPpmVOwMYcJC-YC1l00ezHpZ9JZCqrDTPSjX7ywy0XJmcbk=F837F616"

auth = HTTPBasicAuth("rakeshaedurkala@gmail.com", API_TOKEN)

headers = {
  "Accept": "application/json"
}

response = requests.request(
   "GET",
   url,
   headers=headers,
   auth=auth
)

output = json.loads(response.text)

name = output[0]["name"]

#print(json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": ")))
print(name)