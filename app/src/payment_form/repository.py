from app.core.base_repository import BaseRepository
from app.db.models.payment_form import PaymentForm


class PaymentFormRepository(BaseRepository):
    model = PaymentForm
    full_search_fields = ("name", "is_state_funded")
