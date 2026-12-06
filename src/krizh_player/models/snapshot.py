from sqlalchemy import Column, DateTime, ForeignKey, Integer

from krizh_player.database import Base


class SnapshotModel(Base):
    __tablename__ = "snapshots"

    id = Column(Integer, primary_key=True, index=True)
    playlist_id = Column(Integer, ForeignKey("playlists.id"), index=True, nullable=False)
    time = Column(DateTime, nullable=False)
    order = Column(Integer, index=True, nullable=False)
