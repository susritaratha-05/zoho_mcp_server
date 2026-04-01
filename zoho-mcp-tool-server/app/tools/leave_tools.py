from services import leave_service
from utils.logger import get_logger

logger = get_logger("tool_layer - leave_tools")


async def get_leave_balance(employee_zoho_id: str, employee_email: str) -> dict:
    """
    Fetch leave balance for all leave types of an employee.
    Call this before apply_leave to get the correct numeric leave_type_id.

    Args:
        employee_zoho_id (str): Numeric Zoho ID from get_employee_record.
        employee_email   (str): Work email for token lookup.

    Returns:
        dict with employee_name and leave_balance_list (leave_type_id, leave_type_name, days_available, days_taken).
    """
    logger.info(f"[Leave Tool] get_leave_balance | {employee_zoho_id}")
    return await leave_service.get_leave_balance(employee_zoho_id, employee_email)


async def get_leave_records(employee_zoho_id: str, employee_email: str) -> dict:
    """
    Fetch leave history of an employee for the current year.
    Call this before cancel_leave to get the correct leave_record_id.

    Args:
        employee_zoho_id (str): Numeric Zoho ID from get_employee_record.
        employee_email   (str): Work email for token lookup.

    Returns:
        dict with leave_records list (leave_record_id, leave_type_name, from, to, days, status).
    """
    logger.info(f"[Leave Tool] get_leave_records | {employee_zoho_id}")
    return await leave_service.get_leave_records(employee_zoho_id, employee_email)


async def apply_leave(
    employee_zoho_id: str,
    employee_email: str,
    leave_type_id: str,
    leave_from_date: str,
    leave_to_date: str,
    leave_reason: str,
) -> dict:
    """
    Submit a leave application to Zoho People.
    Call get_employee_record then get_leave_balance first.
    leave_type_id MUST be the numeric ID from get_leave_balance.

    Args:
        employee_zoho_id (str): Numeric Zoho ID from get_employee_record.
        employee_email   (str): Work email for token lookup.
        leave_type_id    (str): Numeric leave type ID from get_leave_balance.
        leave_from_date  (str): Start date e.g. "tomorrow", "24-Mar-2026".
        leave_to_date    (str): End date e.g. "24-Mar-2026".
        leave_reason     (str): Reason for leave e.g. "fever".

    Returns:
        dict with status and applied_leave_id on success, or error message.
    """
    logger.info(f"[Leave Tool] apply_leave | {employee_zoho_id}")
    return await leave_service.apply_leave(
        employee_zoho_id,
        employee_email,
        leave_type_id,
        leave_from_date,
        leave_to_date,
        leave_reason,
    )


async def cancel_leave(employee_email: str, leave_record_id: str) -> dict:
    """
    Cancel an existing leave application in Zoho People.
    Call get_leave_records first to get the leave_record_id if not known.

    Args:
        employee_email   (str): Work email for token lookup.
        leave_record_id  (str): Leave record ID from get_leave_records.

    Returns:
        dict with status and message on success, or error message.
    """
    logger.info(f"[Leave Tool] cancel_leave | {leave_record_id}")
    return await leave_service.cancel_leave(employee_email, leave_record_id)


def registerable_tools():
    return [
        get_leave_balance,
        get_leave_records,
        apply_leave,
        cancel_leave,
    ]