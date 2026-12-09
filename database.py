import csv
from pathlib import Path

from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import sessionmaker, Session

from models import Base, Artist, Album, Genre, Track, Playlist, PlaylistTrack, InvoiceLine

# je calcule les chemins à partir de ce fichier pour pouvoir lancer le script de n'importe où
DOSSIER_PROJET = Path(__file__).parent
DOSSIER_DATA = DOSSIER_PROJET / "data"
FICHIER_DB = DOSSIER_PROJET / "chinook.db"

engine = create_engine(f"sqlite:///{FICHIER_DB}")
SessionLocal = sessionmaker(bind=engine)

# l'ordre compte : je charge les parents avant les enfants à cause des clés étrangères
FICHIERS_CSV = [
    ("artists.csv", Artist),
    ("albums.csv", Album),
    ("genres.csv", Genre),
    ("tracks.csv", Track),
    ("playlists.csv", Playlist),
    ("playlist_track.csv", PlaylistTrack),
    ("invoice_line.csv", InvoiceLine),
]


def convertir_ligne(ligne: dict, modele) -> dict:
    """je convertis chaque valeur texte du csv dans le type python attendu par la colonne"""
    resultat = {}
    for colonne in modele.__table__.columns:
        valeur = ligne[colonne.name]
        if valeur == "":
            # une case vide devient null en base
            resultat[colonne.name] = None
        else:
            resultat[colonne.name] = colonne.type.python_type(valeur)
    return resultat


def charger_donnees(session: Session) -> None:
    """je lis chaque csv et j'insère ses lignes dans la table correspondante"""
    for nom_fichier, modele in FICHIERS_CSV:
        # utf-8-sig retire un éventuel bom en début de fichier
        with open(DOSSIER_DATA / nom_fichier, encoding="utf-8-sig", newline="") as f:
            lignes = [convertir_ligne(ligne, modele) for ligne in csv.DictReader(f)]
        session.add_all(modele(**ligne) for ligne in lignes)
    session.commit()


def initialiser_base() -> None:
    """je crée les tables puis je les remplis, seulement si la base est encore vide"""
    Base.metadata.create_all(engine)
    with SessionLocal() as session:
        deja_rempli = session.scalar(select(func.count()).select_from(Artist))
        if not deja_rempli:
            charger_donnees(session)
