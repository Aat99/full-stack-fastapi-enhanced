from fastapi import APIRouter, Depends
from pydantic.networks import EmailStr
from sqlmodel import select

from app.api.deps import get_current_active_superuser, SessionDep
from app.models import Message, Item
from app.utils import generate_test_email, send_email

router = APIRouter(prefix="/utils", tags=["utils"])


@router.post(
    "/test-email/",
    dependencies=[Depends(get_current_active_superuser)],
    status_code=201,
)
def test_email(email_to: EmailStr) -> Message:
    """
    Test emails.
    """
    email_data = generate_test_email(email_to=email_to)
    send_email(
        email_to=email_to,
        subject=email_data.subject,
        html_content=email_data.html_content,
    )
    return Message(message="Test email sent")


@router.get("/health-check/")
async def health_check() -> bool:
    return True


@router.get("/health", tags=["health"])
def detailed_health_check(session: SessionDep) -> dict:
    """
    Health Check Endpoint.
    Returns the status of the API and database connection.
    Added by Aathira Raghavan to monitor system reliability.
    """
    try:
        session.exec(select(Item).limit(1))
        db_status = "healthy"
    except Exception:
        db_status = "unhealthy"

    return {
        "status": "healthy",
        "api": "online",
        "database": db_status,
        "version": "1.0.0",
        "author": "Aathira Raghavan"
    }