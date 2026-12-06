# Rhythm Recognition from Durations

Projet de classification rythmique à partir de séquences de durées d'événements musicaux (en millisecondes) extraites de la collection **Symbtr** (`symbtr_dataset`), reposant sur le prétraitement tabulaire en Python (`preprocess.py`), l'augmentation de séries temporelles avec `tsaug` et un classifieur `RandomForestClassifier` dans `sci-kit_classifier.ipynb`[cite: 2, 3].

---

## Aperçu

Le pipeline se compose de deux volets principaux :
- **Prétraitement et construction de jeux de données (`preprocess.py`)** : Extraction des métadonnées depuis les noms de fichiers (`maqam--...--rythme`), génération des dictionnaires `maqam.json` et `rythme.json`, nettoyage de la colonne `Ms` (suppression des valeurs manquantes et des durées nulles), découpage en séquences fixes (ex. longueur `16` ou troncature à `99` valeurs), filtrage/équilibrage des classes rythmiques les plus fréquentes et réindexation contiguë des étiquettes (`0..K-1`).
- **Augmentation et classification (`sci-kit_classifier.ipynb`)** : Chargement d'un jeu de données tabulaire (`16_5_V.txt`), augmentation des séries temporelles via `tsaug.AddNoise` et `tsaug.TimeWarp`, séparation train/test (`train_test_split`) et entraînement/évaluation d'une forêt aléatoire (`RandomForestClassifier`) avec matrice de confusion et rapport de classification.

---

## Prérequis

- Python 3.10+
- Bibliothèques Python :
  - `numpy`
  - `pandas`
  - `scikit-learn`
  - `tsaug`
  - `matplotlib`[cite: 2, 3]

---

## Installation

1. **Cloner le dépôt et accéder au dossier du projet :**
   ```bash
   git clone [https://github.com/bensassi-ahmed/Rhythm-Recognition-from-Durations.git](https://github.com/bensassi-ahmed/Rhythm-Recognition-from-Durations.git)
   cd Rhythm-Recognition-from-Durations
