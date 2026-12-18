"""Idempotent local development seed script (zero cases seeded)."""

from pathlib import Path
import sys

API_ROOT = Path(__file__).resolve().parents[1]
if str(API_ROOT) not in sys.path:
    sys.path.insert(0, str(API_ROOT))

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.protocol_rule import ProtocolRule
from app.models.user import User
from app.services.auth_service import hash_password

DEFAULT_DEV_PASSWORD = "clearloop-dev"

DEV_USERS = [
    {
        "username": "admin",
        "display_name": "Dev Administrator",
        "email": "admin@clearloop.local",
        "role": "admin",
        "department": "Quality & Operations",
    },
    {
        "username": "nurse_coord",
        "display_name": "Kanchana S. (Coordinator Nurse)",
        "email": "coord@clearloop.local",
        "role": "coordinator_nurse",
        "department": "Care Coordination",
    },
    {
        "username": "clinic_nurse",
        "display_name": "Nattapong T. (TB Clinic Nurse)",
        "email": "clinic@clearloop.local",
        "role": "clinic_nurse",
        "department": "Pulmonary / TB Clinic",
    },
    {
        "username": "rad_staff",
        "display_name": "Somchai P. (Radiology Staff)",
        "email": "radstaff@clearloop.local",
        "role": "radiology_staff",
        "department": "Diagnostic Radiology",
    },
    {
        "username": "physician",
        "display_name": "Dr. Pimchanok R. (Physician)",
        "email": "physician@clearloop.local",
        "role": "physician",
        "department": "Internal Medicine",
    },
    {
        "username": "reviewer",
        "display_name": "QA Auditor (Reviewer)",
        "email": "reviewer@clearloop.local",
        "role": "reviewer",
        "department": "Clinical Audit",
    },
]

SAMPLE_RULES = [
    {
        "rule_code": "PULM_NODULE_SHORT_30D",
        "rule_name": "Pulmonary Nodule Short-Interval Follow-Up (0–59 Days)",
        "finding_category": "pulmonary_nodule",
        "modality_filter": None,
        "min_interval_days": 0,
        "max_interval_days": 59,
        "priority_tier": "URGENT_T1",
        "sla_due_days": 30,
        "anchor_basis": "report_signed_at",
        "reminder_lead_days": 5,
        "escalation_grace_days": 5,
        "default_assigned_role": "coordinator_nurse",
        "clinical_guideline_ref": "DEV SAMPLE — not hospital-approved (Short-interval nodule follow-up)",
    },
    {
        "rule_code": "LUNG_NODULE_FU_3M",
        "rule_name": "Pulmonary Nodule 3-Month CT Surveillance",
        "finding_category": "pulmonary_nodule",
        "modality_filter": None,
        "min_interval_days": 60,
        "max_interval_days": 120,
        "priority_tier": "SURVEILLANCE_T2",
        "sla_due_days": 90,
        "anchor_basis": "report_signed_at",
        "reminder_lead_days": 7,
        "escalation_grace_days": 7,
        "default_assigned_role": "coordinator_nurse",
        "clinical_guideline_ref": "DEV SAMPLE — not hospital-approved (Fleischner reference placeholder)",
    },
    {
        "rule_code": "PULM_NODULE_DEFAULT_OPEN",
        "rule_name": "Pulmonary Nodule General Surveillance (Unspecified Interval)",
        "finding_category": "pulmonary_nodule",
        "modality_filter": None,
        "min_interval_days": None,
        "max_interval_days": None,
        "priority_tier": "SURVEILLANCE_T2",
        "sla_due_days": 90,
        "anchor_basis": "report_signed_at",
        "reminder_lead_days": 7,
        "escalation_grace_days": 7,
        "default_assigned_role": "coordinator_nurse",
        "clinical_guideline_ref": "DEV SAMPLE — not hospital-approved (Fallback nodule surveillance)",
    },
    {
        "rule_code": "PRESUMPTIVE_TB_URGENT_7D",
        "rule_name": "Presumptive Pulmonary TB Urgent Sputum & Clinic Review",
        "finding_category": "presumptive_tb",
        "modality_filter": None,
        "min_interval_days": 0,
        "max_interval_days": 14,
        "priority_tier": "URGENT_T1",
        "sla_due_days": 7,
        "anchor_basis": "report_signed_at",
        "reminder_lead_days": 2,
        "escalation_grace_days": 2,
        "default_assigned_role": "clinic_nurse",
        "clinical_guideline_ref": "DEV SAMPLE — not hospital-approved (TB clinic rapid workup)",
    },
    {
        "rule_code": "LUNG_MASS_URGENT_14D",
        "rule_name": "Suspicious Lung / Thoracic Mass Urgent Follow-Up",
        "finding_category": "lung_mass",
        "modality_filter": None,
        "min_interval_days": 0,
        "max_interval_days": 30,
        "priority_tier": "URGENT_T1",
        "sla_due_days": 14,
        "anchor_basis": "report_signed_at",
        "reminder_lead_days": 3,
        "escalation_grace_days": 3,
        "default_assigned_role": "coordinator_nurse",
        "clinical_guideline_ref": "DEV SAMPLE — not hospital-approved (Urgent oncology triage placeholder)",
    },
    {
        "rule_code": "SUSPICIOUS_MASS_URGENT",
        "rule_name": "Suspicious Pulmonary / Thoracic Mass Urgent Follow-Up",
        "finding_category": "suspicious_mass",
        "modality_filter": None,
        "min_interval_days": 0,
        "max_interval_days": 30,
        "priority_tier": "URGENT_T1",
        "sla_due_days": 14,
        "anchor_basis": "report_signed_at",
        "reminder_lead_days": 3,
        "escalation_grace_days": 3,
        "default_assigned_role": "coordinator_nurse",
        "clinical_guideline_ref": "DEV SAMPLE — not hospital-approved (Urgent oncology triage placeholder)",
    },
    {
        "rule_code": "OTHER_ACTIONABLE_ROUTINE_12M",
        "rule_name": "Other Actionable Incidental Surveillance (180–365 Days)",
        "finding_category": "other_actionable",
        "modality_filter": None,
        "min_interval_days": 180,
        "max_interval_days": 365,
        "priority_tier": "ROUTINE_T3",
        "sla_due_days": 365,
        "anchor_basis": "report_signed_at",
        "reminder_lead_days": 14,
        "escalation_grace_days": 14,
        "default_assigned_role": "clinic_nurse",
        "clinical_guideline_ref": "DEV SAMPLE — not hospital-approved (Annual surveillance placeholder)",
    },
    {
        "rule_code": "INCIDENTAL_ROUTINE_12M",
        "rule_name": "Low-Risk Incidental Finding 12-Month Surveillance",
        "finding_category": "incidental_other",
        "modality_filter": None,
        "min_interval_days": 180,
        "max_interval_days": 365,
        "priority_tier": "ROUTINE_T3",
        "sla_due_days": 365,
        "anchor_basis": "report_signed_at",
        "reminder_lead_days": 14,
        "escalation_grace_days": 14,
        "default_assigned_role": "clinic_nurse",
        "clinical_guideline_ref": "DEV SAMPLE — not hospital-approved (Annual surveillance placeholder)",
    },
]


def seed() -> None:
    """Insert multi-role dev accounts and sample protocol rules (zero cases)."""
    with SessionLocal() as db:
        users_by_username: dict[str, User] = {}
        created_users = 0
        updated_hashes = 0

        for user_spec in DEV_USERS:
            existing_user = db.scalar(select(User).where(User.username == user_spec["username"]))
            if existing_user is None:
                user_obj = User(
                    username=user_spec["username"],
                    display_name=user_spec["display_name"],
                    email=user_spec["email"],
                    password_hash=hash_password(DEFAULT_DEV_PASSWORD),
                    role=user_spec["role"],
                    department=user_spec["department"],
                    is_active=True,
                )
                db.add(user_obj)
                db.flush()
                users_by_username[user_spec["username"]] = user_obj
                created_users += 1
            else:
                if not existing_user.password_hash.startswith("pbkdf2_sha256$"):
                    existing_user.password_hash = hash_password(DEFAULT_DEV_PASSWORD)
                    updated_hashes += 1
                existing_user.role = user_spec["role"]
                existing_user.display_name = user_spec["display_name"]
                existing_user.department = user_spec["department"]
                existing_user.is_active = True
                users_by_username[user_spec["username"]] = existing_user

        admin = users_by_username["admin"]

        inserted_rules = 0
        for rule_data in SAMPLE_RULES:
            existing = db.scalar(
                select(ProtocolRule).where(ProtocolRule.rule_code == rule_data["rule_code"])
            )
            if existing is None:
                db.add(ProtocolRule(**rule_data, updated_by_user_id=admin.id))
                inserted_rules += 1

        db.commit()
        print(
            f"Seed complete. Created {created_users} users (updated {updated_hashes} legacy hashes), "
            f"inserted {inserted_rules} protocol rules; 0 cases seeded."
        )


if __name__ == "__main__":
    seed()
