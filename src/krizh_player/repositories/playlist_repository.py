from sqlalchemy.orm import Session

from krizh_player.models.playlist import PlaylistModel


class PlaylistRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, name: str) -> PlaylistModel:
        playlist = PlaylistModel(name=name)
        self.db.add(playlist)
        self.db.commit()
        self.db.refresh(playlist)
        return playlist

    def get_by_id(self, playlist_id: int) -> PlaylistModel | None:
        return self.db.get(PlaylistModel, playlist_id)

    def list(self) -> list[PlaylistModel]:
        return list(self.db.query(PlaylistModel).order_by(PlaylistModel.id).all())
