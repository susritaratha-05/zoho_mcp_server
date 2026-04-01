
# services/leave_service.py

from datetime import datetime, timedelta
from typing import Any

from db.services.auth_service import get_user
from services.auth_service import  get_token 
from utils.login_response import  get_login_required_response

from utils.logger import get_logger
from utils.helpers import is_weekend, normalize_date
from client import leave_client

logger = get_logger("service_layer - leave_service")



# SERVICES

#  Get Leave Balance
async def get_leave_balance(employee_zoho_id: Any, employee_email: str):
    token = await get_token(employee_email)

    if isinstance(token, dict) and token.get("error") == "login_required":
        return token

    data = await leave_client.fetch_leave_balance(token, employee_zoho_id)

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


#  Get Leave Records
async def get_leave_records(employee_zoho_id: Any, employee_email: str):
    token = await get_token(employee_email)

    if isinstance(token, dict) and token.get("error") == "login_required":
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


# Apply Leave
async def apply_leave(
    employee_zoho_id,
    employee_email,
    leave_type_id,
    leave_from_date,
    leave_to_date,
    leave_reason,
):
    token = await get_token(employee_email)

    if isinstance(token, dict) and token.get("error") == "login_required":
        return token

    try:
        leave_from_date = normalize_date(leave_from_date)
        leave_to_date = normalize_date(leave_to_date)
    except ValueError as e:
        return {"error": str(e)}

    if is_weekend(leave_from_date) and is_weekend(leave_to_date):
        return {"error": "Selected dates fall on weekend"}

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


#  Cancel Leave
async def cancel_leave(employee_email, leave_record_id):
    token = await get_token(employee_email)

    if isinstance(token, dict) and token.get("error") == "login_required":
        return token

    return await leave_client.cancel_leave_api(token, leave_record_id)



