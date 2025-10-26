import requests

endpoint = "http://localhost:8000/api/" #http://127.0.0.1:8000/ 

get_resp = requests.get(endpoint, json={
    "title": "Hello World"
    })
# print(get_resp.text)
print(get_resp.json())
print(get_resp.status_code)