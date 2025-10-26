import requests
from getpass import getpass

auth_endpoint = "http://localhost:8000/api/auth/"
username = input("What is your username?\n")
password = getpass("What is your password?\n")

auth_response = requests.post(auth_endpoint, json={'username': username, 'password': password})
print("Auth status:", auth_response.status_code)
print("Auth response:", auth_response.text)

if auth_response.status_code == 200:
    try:
        token = auth_response.json().get('token')
    except ValueError:
        print("Auth response is not JSON.")
        exit()

    headers = {
        "Authorization": f"Token {token}"
    }
    endpoint = "http://localhost:8000/api/products/"
    get_response = requests.get(endpoint, headers=headers)

    print("Products status:", get_response.status_code)
    print("Products response:", get_response.text)

    # Parse JSON only if it’s valid JSON
    if get_response.headers.get('Content-Type') == 'application/json':
        data = get_response.json()
        print(data)
    else:
        print("Response is not JSON!")
