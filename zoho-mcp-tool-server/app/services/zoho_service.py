# This is where your real logic lives.
from client import zoho_client
from services import auth_service
from services.auth_service import LoginRequiredResponse

from utils.logger import get_logger

logger = get_logger("service layer - zoho_service")

async def get_employee(email_id: str):
    token = await auth_service.get_token(email_id)

    if token is None or isinstance(token, LoginRequiredResponse):
        logger.warning(f"[Zoho Service] No valid token for {email_id}")
        return LoginRequiredResponse()
    
    employee_details = await zoho_client.fetch_employee(token, email_id) 

    if employee_details is None or isinstance(employee_details, LoginRequiredResponse):
        logger.warning(f"[Zoho Service] Failed to fetch employee details for {email_id}")
        return LoginRequiredResponse()
    
    return employee_details