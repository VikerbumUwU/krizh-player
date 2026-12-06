from sqlalchemy import Column, Integer, String

from krizh_player.database import Base


class TrackModel(Base):
    __tablename__ = "tracks"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    artist_name = Column(String, index=True)
    filepath = Column(String, nullable=False)
