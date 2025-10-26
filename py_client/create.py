import requests

endpoint = "http://localhost:8000/products/" #http://127.0.0.1:8000/ 

get_resp = requests.post(endpoint, json={
    "title": "Hello London !!!",
    "price": 200
    })
print(get_resp.text)

# get_resp = requests.get(endpoint)

print(get_resp.json())
print(get_resp.status_code)