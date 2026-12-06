from sqlalchemy import Column, DateTime, ForeignKey, Integer, String

from krizh_player.database import Base


class EntryModel(Base):
    __tablename__ = "entries"

    id = Column(Integer, primary_key=True, index=True)
    playlist_id = Column(Integer, ForeignKey("playlists.id"), index=True, nullable=False)
    track_id = Column(Integer, ForeignKey("tracks.id"), index=True, nullable=False)
    action_type = Column(String, index=True, nullable=False)
    weight = Column(Integer, index=True)
    time = Column(DateTime, nullable=False)
    order = Column(Integer, index=True, nullable=False)
