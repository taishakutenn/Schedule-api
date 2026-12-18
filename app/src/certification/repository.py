from app.core.base_repository import BaseRepository
from app.db.models.certification import Certification


class CertificationRepository(BaseRepository):
    model = Certification
    full_search_fields = (
        "subject_id",
        "credit",
        "differentiated_credit",
        "course_project",
        "course_work",
        "control_work",
        "other_form",
    )
