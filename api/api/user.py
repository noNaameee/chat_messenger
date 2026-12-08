from sqlalchemy import select
from database.models import User
from database.service import AsyncSess
from api.auth import config
import jwt
from jwt import InvalidTokenError


async def get_user_by_token(token,session:AsyncSess)-> User | None:
    try:
        payload = jwt.decode(
            token,
            config.JWT_SECRET_KEY,
            algorithms=[config.JWT_ALGORITHM],
        )
    except InvalidTokenError:
        return None
    if payload.get("type") != "access":
        return None
    try:
        user_id = int(payload["sub"])
    except (KeyError,ValueError,TypeError):
        return None
    return await session.get(User,user_id)