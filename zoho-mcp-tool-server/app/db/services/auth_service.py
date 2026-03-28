import json
import time

from utils.logger import get_logger
import db.database as database

logger = get_logger("database")

async def save_user(email, access_token, refresh_token, expires_in, api_domain, user_info):
    expire_at = int(time.time()) + expires_in
    async with database.pool.acquire() as conn:
        await conn.execute(
            """
            INSERT INTO oauth_users
                (email, access_token, refresh_token, expires_at, api_domain, user_info)
            VALUES ($1, $2, $3, $4, $5, $6)
            ON CONFLICT (email) DO UPDATE SET
                access_token  = EXCLUDED.access_token,
                refresh_token = EXCLUDED.refresh_token,
                expires_at    = EXCLUDED.expires_at,
                api_domain    = EXCLUDED.api_domain,
                user_info     = EXCLUDED.user_info
            """, 
            email, 
            access_token, 
            refresh_token, 
            expire_at, 
            api_domain, 
            json.dumps(user_info)
            )
    logger.info(f"[DB] User saved: {email}")

async def get_user(email: str):
    async with database.pool.acquire() as conn:
        row = await conn.fetchrow("SELECT * FROM oauth_users WHERE email=$1", email)
        return dict(row) if row else None

async def update_tokens(email, access_token, expires_in):
    expire_at = int(time.time()) + expires_in
    async with database.pool.acquire() as conn:
        await conn.execute("""
            UPDATE oauth_users
            SET access_token=$1, expires_at=$2
            WHERE email=$3
        """, access_token, expire_at, email)
    logger.info(f"[DB] Tokens updated for: {email}")