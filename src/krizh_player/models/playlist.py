from sqlalchemy import Column, Integer, String

from krizh_player.database import Base


class PlaylistModel(Base):
    __tablename__ = "playlists"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
