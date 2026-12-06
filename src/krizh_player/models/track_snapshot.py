from sqlalchemy import Column, ForeignKey, Integer

from krizh_player.database import Base


class TrackSnapshotModel(Base):
    __tablename__ = "track_snapshots"

    id = Column(Integer, primary_key=True, index=True)
    track_id = Column(Integer, ForeignKey("tracks.id"), index=True, nullable=False)
    snapshot_id = Column(Integer, ForeignKey("snapshots.id"), index=True, nullable=False)
