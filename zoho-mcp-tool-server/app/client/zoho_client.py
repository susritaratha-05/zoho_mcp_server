# Thi file will be responsible to make the API call. 

import os
import re
from datetime import datetime, timedelta
from typing import Any

import httpx
from utils.logger import get_logger
from utils.config import settings
from utils.login_response import get_login_required_response

logger = get_logger("mcp_server")

ZOHO_BASE = settings.zoho_base_url
LOGIN_URL = settings.fastapi_url + "/auth/zoho/login"

# class LoginRequiredResponse:
#     error = "login_required"
#     message = (
#         "\U0001f512 You are not logged in or your session has expired.\n\n"
#         f"Login here: {LOGIN_URL}"
#     )

# loginRequiredResponse = LoginRequiredResponse()

def auth_header(token: str) -> dict:
    return {"Authorization": f"Zoho-oauthtoken {token}"}


async def fetch_employee(access_token, employee_email):
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get(
                f"{ZOHO_BASE}/api/forms/P_EmployeeView/records",
                headers=auth_header(access_token),
                params={
                    "searchColumn": "EMPLOYEEMAILALIAS",
                    "searchValue":  employee_email,
                    "limit":        "1",
                },
            )
        logger.info(f"[Zoho Client] Employee status={response.status_code}")
        data = response.json()

        if not isinstance(data, list) or not data:
            return {"error": f"No employee found with email {employee_email}."}

        record = data[0]
        employee_zoho_id = str(record.get("recordId", ""))

        logger.info(f"[Zoho Client] get_employee_record success | zoho_id={employee_zoho_id}")
        
        return {"employee_zoho_id": employee_zoho_id, "employee_record": record}

    except Exception as error:
        logger.error(f"[Zoho Client] get_employee_record error: {error}")
        return get_login_required_response()