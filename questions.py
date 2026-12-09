from sqlalchemy import select, func, desc
from sqlalchemy.orm import Session

from models import Artist, Album, Genre, Track, Playlist, InvoiceLine

# une minute = 60 000 millisecondes, je mets un float pour éviter la division entière
MS_PAR_MINUTE = 60000.0


def q1_artistes_alphabetique(session: Session) -> list[Artist]:
    """je récupère tous les artistes triés par nom"""
    requete = select(Artist).order_by(Artist.name)
    return list(session.scalars(requete))


def q2_artistes_commencant_par_a(session: Session) -> list[Artist]:
    """je filtre les artistes dont le nom commence par « a »"""
    requete = select(Artist).where(Artist.name.startswith("A")).order_by(Artist.name)
    return list(session.scalars(requete))


def q3_morceaux_les_plus_longs(session: Session) -> list:
    """je trie les morceaux par durée décroissante et je garde les 10 premiers"""
    minutes = func.round(Track.milliseconds / MS_PAR_MINUTE, 2).label("minutes")
    requete = (
        select(Track.name, minutes)
        .order_by(Track.milliseconds.desc())
        .limit(10)
    )
    return session.execute(requete).all()


def q4_morceaux_par_genre(session: Session) -> list:
    """je compte les morceaux de chaque genre, du plus fourni au moins fourni"""
    nb_morceaux = func.count(Track.track_id).label("nb_morceaux")
    requete = (
        select(Genre.name, nb_morceaux)
        
        # outerjoin pour garder aussi un genre qui n'aurait aucun morceau
        .outerjoin(Genre.tracks)
        .group_by(Genre.genre_id)
        .order_by(desc("nb_morceaux"))
    )
    return session.execute(requete).all()


def q5_duree_moyenne(session: Session) -> float:
    """je calcule la moyenne des durées puis je la convertis en minutes"""
    requete = select(func.avg(Track.milliseconds) / MS_PAR_MINUTE)
    return round(session.scalar(requete), 2)


def q6_albums_de_queen(session: Session) -> list[Album]:
    """je joins les albums à leur artiste pour filtrer sur « queen »"""
    requete = (
        select(Album)
        .join(Album.artist)
        .where(Artist.name == "Queen")
        .order_by(Album.title)
    )
    return list(session.scalars(requete))


def q7_artistes_avec_le_plus_albums(session: Session) -> list:
    """je compte les albums par artiste et je garde le top 10"""
    nb_albums = func.count(Album.album_id).label("nb_albums")
    requete = (
        select(Artist.name, nb_albums)
        .join(Artist.albums)
        .group_by(Artist.artist_id)
        .order_by(desc("nb_albums"), Artist.name)
        .limit(10)
    )
    return session.execute(requete).all()


def q8_albums_les_plus_longs(session: Session) -> list:
    """je somme la durée des morceaux de chaque album et je garde les 5 plus longs"""
    duree = func.round(func.sum(Track.milliseconds) / MS_PAR_MINUTE, 2).label("minutes")
    requete = (
        select(Album.title, duree)
        .join(Album.tracks)
        .group_by(Album.album_id)
        .order_by(desc("minutes"))
        .limit(5)
    )
    return session.execute(requete).all()


def q9_nombre_morceaux_iron_maiden(session: Session) -> int:
    """je remonte morceau -> album -> artiste pour compter les morceaux d'iron maiden"""
    requete = (
        select(func.count(Track.track_id))
        .join(Track.album)
        .join(Album.artist)
        .where(Artist.name == "Iron Maiden")
    )
    return session.scalar(requete)


def q10_morceaux_brazilian_music(session: Session) -> list[str]:
    """je passe par la table d'association pour lister les morceaux de la playlist"""
    requete = (
        select(Track.name)
        .join(Track.playlists)
        .where(Playlist.name == "Brazilian Music")
        .order_by(Track.name)
    )
    return list(session.scalars(requete))


def q11_genres_qui_rapportent_le_plus(session: Session) -> list:
    """je calcule le revenu (prix x quantité) de chaque ligne et je le somme par genre"""
    revenu = func.round(
        func.sum(InvoiceLine.unit_price * InvoiceLine.quantity), 2
    ).label("revenu")
    requete = (
        select(Genre.name, revenu)
        .select_from(InvoiceLine)
        .join(InvoiceLine.track)
        .join(Track.genre)
        .group_by(Genre.genre_id)
        .order_by(desc("revenu"))
        .limit(5)
    )
    return session.execute(requete).all()


def q12_artistes_qui_rapportent_le_plus(session: Session) -> list:
    """même logique que la q11 mais je remonte jusqu'à l'artiste via l'album"""
    revenu = func.round(
        func.sum(InvoiceLine.unit_price * InvoiceLine.quantity), 2
    ).label("revenu")
    requete = (
        select(Artist.name, revenu)
        .select_from(InvoiceLine)
        .join(InvoiceLine.track)
        .join(Track.album)
        .join(Album.artist)
        .group_by(Artist.artist_id)
        .order_by(desc("revenu"))
        .limit(5)
    )
    return session.execute(requete).all()
