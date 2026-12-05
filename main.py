import requests


def ambil_user(username):
    url = "https://api.github.com/users/" + username

    respons = requests.get(url, timeout=10)

    if respons.status_code == 200:
        return respons.json()

    return None


def ambil_repo(username):
    url = "https://api.github.com/users/" + username + "/repos"

    respons = requests.get(url, timeout=10)

    if respons.status_code == 200:
        return respons.json()

    return None


def tampilkan_profil(data):
    print("\n===== PROFIL GITHUB =====")
    print("Username     :", data["login"])
    print("Nama         :", data["name"])
    print("Public Repos :", data["public_repos"])
    print("Followers    :", data["followers"])
    print("Following    :", data["following"])
    print("Created At   :", data["created_at"])


username = input("Masukkan username GitHub: ")

data = ambil_user(username)

if data is None:
    print("User tidak ditemukan.")
else:
    tampilkan_profil(data)

    repos = ambil_repo(username)

    if repos is not None:
        print("\n===== 5 REPOSITORY TERATAS =====")

        for repo in repos[:5]:
            print("Nama Repository:", repo["name"])
            print("Bahasa:", repo["language"])
            print("--------------------")
    else:
        print("Gagal mengambil repository.")