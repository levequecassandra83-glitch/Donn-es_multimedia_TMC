
import json
import requests
import os

# Créer un dossier pour les images
os.makedirs("images", exist_ok=True)

# Lire la liste des URL
with open("images.json", "r", encoding="utf-8") as fichier:
    images = json.load(fichier)

# Télécharger chaque image
for i, image in enumerate(images):
    url = image["url"] + "/full/full/0/native.jpg"

    reponse = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15",
            "Referer": "https://gallica.bnf.fr/",
            "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8"
        }
    )

    print("Statut :", reponse.status_code)
    print("Message :", reponse.text[:500])
    if reponse.status_code == 200:
        chemin = f"images/image_{i+1}.jpg"

        with open(chemin, "wb") as fichier:
            fichier.write(reponse.content)

        print("Image téléchargée :", chemin)
    else:
        print("Erreur :", image["page"], reponse.status_code)
