import requests
url = "https://api.github.com/users/Kailiberasi"
respons = requests.get(url, timeout=10)
print(respons.status_code)
data = respons.json()
print(data["login"])

