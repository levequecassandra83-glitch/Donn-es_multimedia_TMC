# Devoir final – Données multimédia : IIIF et détection d'objets avec YOLO

Par : Maëliss Lefebvre, Cassandra Lévêque, Gallina Taira Iteka  
Source documentaire : Gallica – Bibliothèque nationale de France.
___

Ce travail porte sur la détection d'objets dans un corpus de dix illustrations anciennes de contes issues de Gallica (BnF), en utilisant les modèles YOLO et le protocole IIIF, dans le cadre du cours de `Données Multimédia` en Master 1 Humanités numériques.

## Ouvrir le notebook dans Google Colab

**- Après ouverture du notebook dans google colab, importer l'archive `data.zip`.**

[![Ouvrir dans Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/levequecassandra83-glitch/Donn-es_multimedia_TMC/blob/main/devoir_final.ipynb) 

### 1. Technologies et outils utilisés

Le projet repose sur les technologies suivantes :

Python 3 : langage de programmation utilisé pour le traitement des données. 
IIIF Image API : accès aux images numérisées, récupération de leurs dimensions et extraction de régions spécifiques.    
IIIF Presentation API : consultation des manifestes et des informations relatives aux documents.    
YOLO26n et YOLO26x (Ultralytics) : modèles de détection automatique d'objets.   
Pillow (PIL) : manipulation, redimensionnement et découpage des images. 
NumPy : opérations numériques.  
JSON : lecture des manifestes et des métadonnées.   
CSV : stockage et exportation des inventaires et des résultats. 
Jupyter Notebook : environnement d'exécution et de présentation des différentes étapes du travail.

### 2. Organisation du dépôt
.   
├── 1re_tentative/  
│   ├── ...        
│   
├── data/   
│   ├── images/     
│   ├── info/       
│   └── manifests/  
│       
├── results/    
│   ├── detections_26n.csv  
│   ├── detections_26x.csv  
│   ├── inventaire_corpus.csv   
│   ├── meilleures_detections.csv   
│   └── urls_iiif.csv   
│   
├── devoir_final.ipynb  
├── Présentation_devoir3if_TMC.pptx     
├── data.zip    
└── README.md   

### 3. Description des répertoires

- 1re_tentative/

Ce répertoire contient les premiers scripts et essais réalisés au cours du projet. Il regroupe notamment les scripts de récupération des manifestes, de sélection des pages, de téléchargement des images et de détection d'objets.

- data/

Ce répertoire contient les données utilisées dans le notebook :

    - images/ : les dix images du corpus au format JPEG.
    - info/ : les fichiers info.json contenant les caractéristiques des images et leurs dimensions originales.
    - manifests/ : les manifestes IIIF des documents étudiés.

- results/

Ce répertoire regroupe les résultats générés par le notebook :

    - inventaire_corpus.csv : inventaire des images et de leurs métadonnées.
    - detections_26n.csv : ensemble des détections produites par YOLO26n.
    - detections_26x.csv : ensemble des détections produites par YOLO26x.
    - meilleures_detections.csv : sélection des deux meilleures détections par image avec YOLO26n.
    - urls_iiif.csv : coordonnées des régions détectées et URL IIIF correspondantes.

- devoir_final.ipynb

Notebook principal contenant les différentes étapes du traitement, depuis la constitution du corpus jusqu'à la génération des URL IIIF.

- Présentation_devoir3if_TMC.pptx

Support de présentation du projet.

- data.zip

Archive contenant les données du corpus.
