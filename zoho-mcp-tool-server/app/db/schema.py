from pydantic import BaseModel, Field

class EmployeeDetails(BaseModel):
    email: str = Field(..., description="Employee's email address")
    access_token: str = Field(..., description="OAuth access token for Zoho API")
    refresh_token: str = Field(..., description="OAuth refresh token for Zoho API")
    expires_at: int = Field(..., description="Unix timestamp when the access token expires")
    api_domain: str = Field(..., description="Zoho API domain (e.g., zoho.com)")
    user_info: dict = Field(..., description="Additional user information from Zoho")