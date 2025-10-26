import requests

endpoint = "http://localhost:8000/products/15/update/" #http://127.0.0.1:8000/ 

get_resp = requests.put(endpoint, json={
    'title': "Hey Bro",
    'content': "Lorem Ipsum is simply dummy text of the printing and typesetting industry.",
    'price': 100
})
# print(get_resp.text)
print(get_resp.json())
print(get_resp.status_code)