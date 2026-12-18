from app.core.base_repository import BaseRepository
from app.db.models.specialty import Specialty


class SpecialtyRepository(BaseRepository):
    model = Specialty
    full_search_fields = ("code", "title")
