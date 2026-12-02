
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
                url = page["images"][0]["resource"]["service"]["@id"]

                resultats.append([
                    fichier,
                    titre,
                    page.get("label", "Page inconnue"),
                    url
                ])
            except (KeyError, IndexError):
                print("URL introuvable dans :", fichier)

with open("results/images_iiif.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Manifeste", "Titre", "Page", "URL IIIF"])
    writer.writerows(resultats)

print("Extraction terminée !")
print(len(resultats), "URL IIIF récupérées.")
