
import os
import json
import csv

# Image, nom du manifeste, folio à retrouver
selection = [
    ("Peau_dane.jpg", "Peau_dane.json", "f188"),
    ("Petite_sirene.jpg", "Petite_sirene.json", "f9"),
    ("belle.jpg", "belle.json", "f69"),
    ("belle_bois.jpg", "belle_bois.json", "f3"),
    ("cendrillon.jpg", "cendrillon.json", "f1"),
    ("emerveillement.jpg", "emerveillement.json", "f125"),
    ("jacques.jpg", "jacques.json", "f8"),
    ("petit_pois.jpg", "petit_pois.json", "f166"),
    ("princesse.jpg", "princesse.json", "f197"),
    ("reine_neige.jpg", "reine_neige.json", "f39"),
]

resultats = []

for image, fichier_manifest, folio in selection:
    chemin = os.path.join("manifests", fichier_manifest)

    if not os.path.exists(chemin):
        print("Manifeste introuvable :", fichier_manifest)
        continue

    with open(chemin, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    canvases = manifest.get("sequences", [{}])[0].get("canvases", [])

    trouve = False

    for canvas in canvases:
        canvas_id = canvas.get("@id", "")

        if canvas_id.endswith("/canvas/" + folio):
            try:
                service = canvas["images"][0]["resource"]["service"]["@id"]

                url_complete = service + "/full/full/0/native.jpg"

                resultats.append([
                    image,
                    fichier_manifest,
                    folio,
                    canvas.get("label", ""),
                    canvas_id,
                    service,
                    url_complete
                ])

                print("Page trouvée :", image, "→", folio)
                trouve = True
                break

            except (KeyError, IndexError, TypeError):
                print("Service IIIF introuvable :", image)

    if not trouve:
        print("Folio non trouvé :", folio, "dans", fichier_manifest)

os.makedirs("results", exist_ok=True)

with open("results/selection_pages.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Image", "Manifeste", "Folio", "Page",
        "Canvas ID", "Service IIIF", "URL image complète"
    ])
    writer.writerows(resultats)

print("\nTerminé :", len(resultats), "pages retrouvées sur", len(selection))
