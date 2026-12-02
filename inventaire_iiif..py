
import os
import json
import csv

dossier = "manifests"
resultats = []

for fichier in sorted(os.listdir(dossier)):
    if fichier.endswith(".json"):
        chemin = os.path.join(dossier, fichier)

        with open(chemin, "r", encoding="utf-8") as f:
            manifest = json.load(f)

        titre = manifest.get("label", fichier)
        canvases = manifest.get("sequences", [{}])[0].get("canvases", [])

        for page in canvases:
            try:
                image = page["images"][0]["resource"]
                service = image["service"]["@id"]

                resultats.append([
                    fichier,
                    titre,
                    page.get("label", "Page inconnue"),
                    page.get("@id", ""),
                    service,
                    image.get("width", ""),
                    image.get("height", "")
                ])

            except (KeyError, IndexError, TypeError):
                print("Page ignorée :", fichier, page.get("label", ""))

os.makedirs("results", exist_ok=True)

with open("results/inventaire_iiif.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Manifeste",
        "Titre",
        "Page",
        "Identifiant_canvas",
        "URL_service_IIIF",
        "Largeur",
        "Hauteur"
    ])
    writer.writerows(resultats)

print(len(resultats), "pages inventoriées.")
print("Fichier créé : results/inventaire_iiif.csv")
