
import requests


def ambil_user(username):
    url = "https://api.github.com/users/" + username

    respons = requests.get(url, timeout=10)

    print("Status Code:", respons.status_code)
    print("Pesan GitHub:", respons.text)

    if respons.status_code == 200:
        return respons.json()

    return None


# Memanggil fungsi untuk menguji API
data = ambil_user("Kailiberasi")

if data is not None:
    print("\nUsername:", data["login"])
else:
    print("\nGagal mengambil data profil.")
