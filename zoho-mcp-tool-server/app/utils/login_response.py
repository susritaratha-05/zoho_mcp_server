from utils.config import FASTAPI_URL

LOGIN_URL  = FASTAPI_URL + "/auth/zoho/login"

def get_login_required_response():
    return {
        "error": "login_required",
        "message": (
            "\U0001f512 You are not logged in or your session has expired.\n\n"
            f"Login here: {LOGIN_URL}"
        )
    }
