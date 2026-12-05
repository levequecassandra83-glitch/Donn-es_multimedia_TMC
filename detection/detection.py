
from ultralytics import YOLO
import os
import csv

# Chargement du modèle YOLOv8n
model = YOLO("yolov8n.pt")

# Dossier des images
dossier = "images"

# Seuils à comparer
seuils = [0.25, 0.10]

# Parcours des deux seuils
for seuil in seuils:

    nom_csv = f"detections_{int(seuil * 100):03d}.csv"

    with open(nom_csv, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.writer(fichier, delimiter=";")

        writer.writerow([
            "Image", "Objet", "Confiance",
            "X1", "Y1", "X2", "Y2"
        ])

        for nom_image in sorted(os.listdir(dossier)):

            if nom_image.lower().endswith((".jpg", ".jpeg", ".png")):

                chemin = os.path.join(dossier, nom_image)

                print(f"\nSeuil {seuil} - Analyse de : {nom_image}")

                results = model(
                    chemin,
                    conf=seuil,
                    verbose=False
                )

                for result in results:

                    detections = sorted(
                        result.boxes,
                        key=lambda box: float(box.conf[0]),
                        reverse=True
                    )

                    # Conservation des deux meilleures détections
                    for box in detections[:2]:

                        classe = model.names[int(box.cls[0])]
                        confiance = float(box.conf[0])
                        coordonnees = box.xyxy[0].tolist()

                        writer.writerow([
                            nom_image,
                            classe,
                            round(confiance, 3),
                            *[round(c, 2) for c in coordonnees]
                        ])

                        print(
                            "Objet :", classe,
                            "| Confiance :", round(confiance, 3)
                        )

    print("\nFichier créé :", nom_csv)

print("\nComparaison terminée !")
