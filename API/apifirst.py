import requests

# Use the full JSONPlaceholder endpoint
url = "https://typicode.com"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("Title:", data["title"])
    print("Body:", data["body"])
else:
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)
    print("Request failed with status code:", response.status_code)