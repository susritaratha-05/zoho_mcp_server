# client/leave_client.py
import json
import httpx
from utils.logger import get_logger
from utils.config import settings

logger = get_logger("leave_client")

ZOHO_BASE = settings.zoho_base_url


def auth_header(token: str) -> dict:
    return {"Authorization": f"Zoho-oauthtoken {token}"}


#  1. Leave Balance API
async def fetch_leave_balance(access_token, employee_zoho_id):
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get(
                f"{ZOHO_BASE}/people/api/v2/leavetracker/reports/user",
                headers=auth_header(access_token),
                params={"employee": str(employee_zoho_id)},
            )

        logger.info(f"[Leave Client] Balance status={response.status_code}")
        return response.json()

    except Exception as error:
        logger.error(f"[Leave Client] fetch_leave_balance error: {error}")
        return {"error": str(error)}


#  2. Leave Records API
async def fetch_leave_records(access_token, from_date, to_date):
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get(
                f"{ZOHO_BASE}/people/api/v2/leavetracker/leaves/records",
                headers=auth_header(access_token),
                params={"from": from_date, "to": to_date},
            )

        logger.info(f"[Leave Client] Records status={response.status_code}")
        return response.json()

    except Exception as error:
        logger.error(f"[Leave Client] fetch_leave_records error: {error}")
        return {"error": str(error)}


#  3. Apply Leave API
async def apply_leave_api(access_token, input_data):
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.post(
                f"{ZOHO_BASE}/people/api/forms/json/leave/insertRecord",
                headers=auth_header(access_token),
                data={"inputData": json.dumps(input_data)},  # ← form data, not json=
            )

        logger.info(f"[Leave Client] Apply status={response.status_code}")
        logger.info(f"[Leave Client] Apply response body: {response.json()}")
        return response.json()

    except Exception as error:
        logger.error(f"[Leave Client] apply_leave error: {error}")
        return {"error": str(error)}

#  4. Cancel Leave API
async def cancel_leave_api(access_token, leave_record_id):
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.patch(
                f"{ZOHO_BASE}/people/api/v2/leavetracker/leaves/records/cancel/{leave_record_id}",
                headers=auth_header(access_token),
            )

        logger.info(f"[Leave Client] Cancel status={response.status_code}")
        return response.json()

    except Exception as error:
        logger.error(f"[Leave Client] cancel_leave error: {error}")
        return {"error": str(error)}