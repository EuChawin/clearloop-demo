"""Administrative operational triggers (deterministic SLA overdue sweep)."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.db.session import get_db
from app.models.user import User
from app.schemas.case import SlaSweepRequest, SlaSweepResponse
from app.services.sla_scheduler import run_sla_overdue_sweep

router = APIRouter(prefix="/admin", tags=["admin"])


@router.post("/sla-sweep", response_model=SlaSweepResponse)
def trigger_sla_sweep(
    payload: SlaSweepRequest | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "coordinator_nurse")),
) -> SlaSweepResponse:
    """Run deterministic SLA sweep transitioning past-due active cases to OVERDUE."""
    _ = current_user
    ref_date = payload.reference_date if payload is not None else None
    updated = run_sla_overdue_sweep(db, reference_date=ref_date)
    return SlaSweepResponse(
        transitioned_to_overdue_count=len(updated),
        case_ids=[item.id for item in updated],
        case_numbers=[item.case_number for item in updated],
    )
