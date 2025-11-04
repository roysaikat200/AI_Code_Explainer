import requests

url = "http://127.0.0.1:5000/api/generate"
data = {"code": "System.out.println();"}
response = requests.post(url, json=data)
print(response.json()['response'])
