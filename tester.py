import requests
import json

response = requests.get('http://127.0.0.1:5000/gross_violations/1/objects_gv')
data = response.json()
print(json.dumps(data, ensure_ascii=False, indent=2))
