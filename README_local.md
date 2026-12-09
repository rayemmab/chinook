# TP SQLAlchemy · Chinook

Requêtes sur la base musicale Chinook avec l'ORM SQLAlchemy 2.x et SQLite.

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Placer les 7 fichiers CSV dans un dossier `data/` à la racine du projet.

## Lancement

```bash
python main.py
```

Au premier lancement, la base `chinook.db` est créée et remplie à partir des CSV, puis les 12 requêtes s'affichent.

## Structure

| Fichier | Rôle |
|---|---|
| `models.py` | Modèles ORM (une classe par table) et relations |
| `database.py` | Moteur SQLite, session et chargement des CSV |
| `questions.py` | Une fonction par question de l'exercice |
| `main.py` | Point d'entrée : initialise la base et affiche les résultats |
