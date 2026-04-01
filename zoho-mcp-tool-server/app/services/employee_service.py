# This is where your real logic lives.
from client import zoho_client
from services import auth_service
from utils.login_response import get_login_required_response


from utils.logger import get_logger

logger = get_logger("service layer - zoho_service")

def is_login_required_response(res):
    return isinstance(res, dict) and res.get("error") == "login_required"

async def get_employee(email_id: str):
    token = await auth_service.get_token(email_id)

    if token is None or is_login_required_response(token):
        logger.warning(f"[Zoho Service] No valid token for {email_id}")
        return get_login_required_response()
    
    employee_details = await zoho_client.fetch_employee(token, email_id) 

    if employee_details is None or is_login_required_response(token): 
        logger.warning(f"[Zoho Service] Failed to fetch employee details for {email_id}")
        return get_login_required_response()
    
    return employee_details