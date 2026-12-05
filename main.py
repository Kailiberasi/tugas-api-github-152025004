
import requests


def ambil_user(username):
    url = "https://api.github.com/users/" + username

    respons = requests.get(url, timeout=10)

    print("Status Code:", respons.status_code)
    print("Pesan GitHub:", respons.text)

    if respons.status_code == 200:
        return respons.json()

    return None


data = ambil_user("Kailiberasi")

if data is not None:
    print("\nUsername:", data["login"])
else:
    print("\nGagal mengambil data profil.")


def ambil_repo(username):
    url = "https://api.github.com/users/" + username + "/repos"

    respons = requests.get(url, timeout=10)

    if respons.status_code == 200:
        return respons.json()

    return None


# Tes ambil_repo
repos = ambil_repo("Kailiberasi")

if repos is not None:
    for repo in repos[:5]:
        print("Nama Repository:", repo["name"])
        print("Bahasa:", repo["language"])
else:
    print("Gagal mengambil repository.")