# tools/leave_tools.py

from services import leave_service
from utils.logger import get_logger

logger = get_logger("tool_layer - leave_tools")


#  TOOL: Get Leave Balance
async def get_leave_balance(employee_zoho_id, employee_email):
    logger.info(f"[Leave Tool] get_leave_balance | {employee_zoho_id}")
    return await leave_service.get_leave_balance(employee_zoho_id, employee_email)


#  TOOL: Get Leave Records
async def get_leave_records(employee_zoho_id, employee_email):
    logger.info(f"[Leave Tool] get_leave_records | {employee_zoho_id}")
    return await leave_service.get_leave_records(employee_zoho_id, employee_email)


#  TOOL: Apply Leave
async def apply_leave(
    employee_zoho_id,
    employee_email,
    leave_type_id,
    leave_from_date,
    leave_to_date,
    leave_reason,
):
    logger.info(f"[Leave Tool] apply_leave | {employee_zoho_id}")
    return await leave_service.apply_leave(
        employee_zoho_id,
        employee_email,
        leave_type_id,
        leave_from_date,
        leave_to_date,
        leave_reason,
    )


#  TOOL: Cancel Leave
async def cancel_leave(employee_email, leave_record_id):
    logger.info(f"[Leave Tool] cancel_leave | {leave_record_id}")
    return await leave_service.cancel_leave(employee_email, leave_record_id)


def registerable_tools():
    return [
        get_leave_balance,
        get_leave_records,
        apply_leave,
        cancel_leave,
    ]