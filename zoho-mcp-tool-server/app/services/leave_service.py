# services/leave_service.py

from datetime import datetime, timedelta
from typing import Any

from db.services.auth_service import get_user
from utils.logger import get_logger

from client import leave_client   

logger = get_logger("service_layer - leave_service")


LOGIN_REQUIRED_RESPONSE = {
    "error": "login_required",
    "message": "🔒 Please login again to continue."
}


# TOKEN

async def get_token(employee_email: str):
    if not employee_email:
        return LOGIN_REQUIRED_RESPONSE

    try:
        user = await get_user(employee_email)
        if not user:
            return LOGIN_REQUIRED_RESPONSE
    except Exception as e:
        logger.error(f"[Auth] DB error: {e}")
        return LOGIN_REQUIRED_RESPONSE

    return user.get("access_token")


# DATE HELPERS

def normalize_date(date_str: str) -> str:
    from datetime import datetime

    formats = [
        "%d-%b-%Y", "%d %B %Y", "%B %d %Y",
        "%B %d, %Y", "%Y-%m-%d", "%d/%m/%Y"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt).strftime("%d-%b-%Y")
        except:
            continue

    raise ValueError(f"Invalid date: {date_str}")


def is_weekend(date_str: str) -> bool:
    return datetime.strptime(date_str, "%d-%b-%Y").weekday() >= 5


# SERVICES

#  1. Leave Balance
async def get_leave_balance(employee_zoho_id: Any, employee_email: str):
    token = await get_token(employee_email)
    if isinstance(token, dict):
        return token

    response = await leave_client.fetch_leave_balance(token, employee_zoho_id)
    data = response

    leave_types = data.get("leavetypes", [])

    result = []
    for lt in leave_types:
        result.append({
            "leave_type_id": str(lt.get("leavetypeID", "")),
            "leave_type_name": lt.get("leavetypeName", ""),
            "days_available": float(lt.get("available", 0)),
            "days_taken": float(lt.get("taken", 0)),
        })

    return {
        "employee_name": data.get("employeeName", ""),
        "leave_balance": result,
    }


#  2. Leave Records
async def get_leave_records(employee_zoho_id: Any, employee_email: str):
    token = await get_token(employee_email)
    if isinstance(token, dict):
        return token

    today = datetime.today()
    from_date = f"01-Jan-{today.year}"
    to_date = f"31-Dec-{today.year}"

    data = await leave_client.fetch_leave_records(token, from_date, to_date)

    records = []
    for record_id, record in data.get("records", {}).items():
        days = record.get("Days", {})
        total_days = sum(float(d.get("LeaveCount", 0)) for d in days.values())

        records.append({
            "leave_record_id": str(record_id),
            "leave_type": record.get("Leavetype", ""),
            "from": record.get("From", ""),
            "to": record.get("To", ""),
            "days": total_days,
            "status": record.get("ApprovalStatus", ""),
        })

    return {"leave_records": records}


#  3. Apply Leave
async def apply_leave(
    employee_zoho_id,
    employee_email,
    leave_type_id,
    leave_from_date,
    leave_to_date,
    leave_reason,
):
    token = await get_token(employee_email)
    if isinstance(token, dict):
        return token

    leave_from_date = normalize_date(leave_from_date)
    leave_to_date = normalize_date(leave_to_date)

    if is_weekend(leave_from_date) and is_weekend(leave_to_date):
        return {"error": "Weekend selected"}

    fmt = "%d-%b-%Y"
    from_dt = datetime.strptime(leave_from_date, fmt)
    to_dt = datetime.strptime(leave_to_date, fmt)

    days_dict = {}
    current = from_dt

    while current <= to_dt:
        if current.weekday() < 5:
            days_dict[current.strftime(fmt)] = {"LeaveCount": 1.0}
        current += timedelta(days=1)

    input_data = {
        "Employee_ID": employee_zoho_id,
        "Leavetype": leave_type_id,
        "From": leave_from_date,
        "To": leave_to_date,
        "Reasonforleave": leave_reason,
        "days": days_dict,
    }

    return await leave_client.apply_leave_api(token, input_data)


# 4. Cancel Leave
async def cancel_leave(employee_email, leave_record_id):
    token = await get_token(employee_email)
    if isinstance(token, dict):
        return token

    return await leave_client.cancel_leave_api(token, leave_record_id)