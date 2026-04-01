# Agent will call this file only.
import os
import re
from datetime import datetime, timedelta
from typing import Any

from utils.logger import get_logger
from utils.config import settings
from utils.login_response import get_login_required_response

from dataclasses import asdict, dataclass

from services import employee_service

logger = get_logger("tool_layer - employee_tools")

ZOHO_BASE = settings.zoho_base_url
OAUTH_BASE = settings.oauth_base_url

FASTAPI_URL = settings.fastapi_url
LOGIN_URL = FASTAPI_URL + "/auth/zoho/login"


# TODO: This should be moved to a common utils file, as it's used in multiple places
# LOGIN_REQUIRED_RESPONSE = {
#     "error":    "login_required",
#     "message":  (
#         "\U0001f512 You are not logged in or your session has expired.\n\n"
#         "Please log in with Zoho to continue:\n"
#         f"\U0001f517 {LOGIN_URL}"
#     ),
# }


# @dataclass
# class LoginRequiredResponse:
#     error = "login_required"
#     message = (
#         "\U0001f512 You are not logged in or your session has expired.\n\n"
#         f"Login here: {LOGIN_URL}"
#     )

def is_login_required_response(res):
    return isinstance(res, dict) and res.get("error") == "login_required"

#Tool : get_employee_record
async def get_employee_record(
    employee_email: str,
) -> dict:
    """
    Fetch Zoho People profile of an employee by work email.
    Returns employee_zoho_id, full_name, designation, department,
    reporting_manager, date_of_joining, work_location, employment_status.
    Call this FIRST before any leave operation.

    Args:
        employee_email (str): Work email e.g. anjali.mahapatra@prodevans.com
    """
    logger.info(f"[Employee Tool] get_employee_record | email={employee_email}")
    
    employee_details =  await employee_service.get_employee(employee_email) 

    if employee_details is None or is_login_required_response(employee_details):
        logger.warning(f"[Employee Tool] get_employee_record failed for {employee_email}")
        return get_login_required_response()
    
    return employee_details

def registerable_tools():
    return [
        get_employee_record,
    ]