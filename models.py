from sqlalchemy import ForeignKey, String, Integer, Float
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


# je crée la classe de base dont toutes mes tables vont hériter
class Base(DeclarativeBase):
    pass


class Artist(Base):
    __tablename__ = "artists"

    artist_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))

    # un artiste possède plusieurs albums
    albums: Mapped[list["Album"]] = relationship(back_populates="artist")


class Album(Base):
    __tablename__ = "albums"

    album_id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(160))
    artist_id: Mapped[int] = mapped_column(ForeignKey("artists.artist_id"))

    artist: Mapped["Artist"] = relationship(back_populates="albums")
    tracks: Mapped[list["Track"]] = relationship(back_populates="album")


class Genre(Base):
    __tablename__ = "genres"

    genre_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))

    tracks: Mapped[list["Track"]] = relationship(back_populates="genre")


class Track(Base):
    __tablename__ = "tracks"

    track_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    album_id: Mapped[int | None] = mapped_column(ForeignKey("albums.album_id"))
    genre_id: Mapped[int | None] = mapped_column(ForeignKey("genres.genre_id"))
    
    # le compositeur est parfois vide dans le csv, je l'autorise donc à null
    composer: Mapped[str | None] = mapped_column(String(220))
    milliseconds: Mapped[int] = mapped_column(Integer)
    unit_price: Mapped[float] = mapped_column(Float)

    album: Mapped["Album"] = relationship(back_populates="tracks")
    genre: Mapped["Genre"] = relationship(back_populates="tracks")
    
    # je passe par la table d'association playlist_track
    playlists: Mapped[list["Playlist"]] = relationship(
        secondary="playlist_track", back_populates="tracks"
    )


class Playlist(Base):
    __tablename__ = "playlists"

    playlist_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))

    tracks: Mapped[list["Track"]] = relationship(
        secondary="playlist_track", back_populates="playlists"
    )


class PlaylistTrack(Base):
    # table d'association : la clé primaire est composée des deux colonnes
    __tablename__ = "playlist_track"

    playlist_id: Mapped[int] = mapped_column(
        ForeignKey("playlists.playlist_id"), primary_key=True
    )
    track_id: Mapped[int] = mapped_column(
        ForeignKey("tracks.track_id"), primary_key=True
    )


class InvoiceLine(Base):
    __tablename__ = "invoice_line"

    invoice_line_id: Mapped[int] = mapped_column(primary_key=True)
    invoice_id: Mapped[int] = mapped_column(Integer)
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.track_id"))
    unit_price: Mapped[float] = mapped_column(Float)
    quantity: Mapped[int] = mapped_column(Integer)

    track: Mapped["Track"] = relationship()
