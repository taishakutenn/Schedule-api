from app.core.base_repository import BaseRepository
from app.db.models.group import Group


class GroupRepository(BaseRepository):
    model = Group
    full_search_fields = (
        "name",
        "year_admission",
        "count_students",
        "group_advisor_id",
        "specialty_code",
        "payment_form",
    )
