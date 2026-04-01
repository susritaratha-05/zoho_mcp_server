import httpx
from utils.logger import get_logger
from utils.config import settings
from utils.config import (
    ZOHO_CLIENT_ID,
    ZOHO_CLIENT_SECRET,
    ZOHO_BASE_URL,
    OAUTH_BASE,
    FASTAPI_URL,
    ZOHO_TOKEN_URL,
)
from db.services.auth_service import get_user, update_tokens
from utils.login_response import get_login_required_response

logger = get_logger("service layer - auth_service")

OAUTH_BASE = settings.oauth_base_url

ZOHO_BASE  = ZOHO_BASE_URL
OAUTH_BASE = OAUTH_BASE
LOGIN_URL  = FASTAPI_URL + "/auth/zoho/login"

# class LoginRequiredResponse:
#     error = "login_required"
#     message = (
#         "\U0001f512 You are not logged in or your session has expired.\n\n"
#         f"Login here: {LOGIN_URL}"
#     )

# LOGIN_REQUIRED_RESPONSE = {
#     "error": "login_required",
#     "message": (
#         "\U0001f512 You are not logged in or your session has expired.\n\n"
#         f"Login here: {LOGIN_URL}"
#     ),
# }

# loginRequiredResponse = LoginRequiredResponse()

def auth_header(token: str) -> dict:
    return {"Authorization": f"Zoho-oauthtoken {token}"}

async def get_token(employee_email: str) -> str | dict:
    """
    Fetch a valid access token for the given employee email.

    Flow:
    1. Check user exists in DB
    2. Validate current access token against Zoho
    3. If expired → auto refresh using refresh token → save new token to DB
    4. If refresh fails → return LOGIN_REQUIRED_RESPONSE
    """
    if not employee_email:
        return  get_login_required_response()

    # Fetch user from DB
    try:
        user = await get_user(employee_email)

        if not user:
            logger.warning(f"[Auth] User not found in DB: {employee_email}")
            return get_login_required_response()
        
    except Exception as error:
        logger.error(f"[Auth] DB error: {error}")
        return get_login_required_response()

    access_token = user.get("access_token")
    if not access_token:
        return get_login_required_response()

    # Validate current token
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(
                f"{OAUTH_BASE}/oauth/user/info",
                headers=auth_header(access_token),
            )
        if response.status_code == 200:
            logger.info(f"[Auth] Token valid for {employee_email}")
            return access_token
    except Exception as error:
        logger.error(f"[Auth] Token validation error: {error}")
        return get_login_required_response()

    # Token expired → try refresh token to generate the new access token
    logger.info(f"[Auth] Token expired for {employee_email} — attempting refresh")
    refresh_token = user.get("refresh_token")
    if not refresh_token:
        logger.warning(f"[Auth] No refresh token for {employee_email}")
        return get_login_required_response()

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            refresh_response = await client.post(
                ZOHO_TOKEN_URL,
                params={
                    "grant_type":    "refresh_token",
                    "client_id":     ZOHO_CLIENT_ID,
                    "client_secret": ZOHO_CLIENT_SECRET,
                    "refresh_token": refresh_token,
                },
            )

        if refresh_response.status_code != 200:
            logger.warning(f"[Auth] Refresh failed for {employee_email}")
            return get_login_required_response()

        token_data       = refresh_response.json()
        new_access_token = token_data.get("access_token")
        expires_in       = token_data.get("expires_in", 3600)

        if not new_access_token:
            return get_login_required_response()

        # Update the database with new access token
        await update_tokens(employee_email, new_access_token, expires_in)
        logger.info(f"[Auth] Token refreshed successfully for {employee_email}")
        return new_access_token

    except Exception as error:
        logger.error(f"[Auth] Refresh error: {error}")
        return get_login_required_response()