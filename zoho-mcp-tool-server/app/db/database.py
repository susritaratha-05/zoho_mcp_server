import asyncpg
import re

from utils.config import (
    PG_DB, 
    PG_HOST, 
    PG_PASSWORD, 
    PG_PORT, 
    PG_USER
    )
from utils.logger import get_logger

logger = get_logger("database")

# Global pool variable - initialized by init_db()
pool = None

async def init_db():
    global pool
    pool = await asyncpg.create_pool( # Creates a pool of database connections.
        host=PG_HOST,
        port=int(PG_PORT),
        user=PG_USER,
        password=PG_PASSWORD,
        database=PG_DB
    )
    logger.info("[DB] Connection pool initialized")