from authx import AuthX,AuthXConfig
from fastapi import APIRouter, Response,HTTPException,status
from fastapi.responses import RedirectResponse
from sqlalchemy import select

from database.models import User
from database.service import AsyncSess
from shemas.user import UserShema
from shemas.auth import settings

auth_router = APIRouter()

config = AuthXConfig()
config.JWT_SECRET_KEY = settings.JWT_SECRET_KEY
config.JWT_ACCESS_COOKIE_NAME = 'my_access_token'
config.JWT_TOKEN_LOCATION = ["cookies"]

security = AuthX(config=config)

@auth_router.post('/login')
async def auth_user(
    session:AsyncSess,
    response:Response,
    user:UserShema
):
    query = select(User).where(User.email == user.email)
    resp = await session.execute(query)
    user = resp.scalar_one_or_none()

    if not user:
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message":"User not found"
            }
        )
    token = security.create_access_token(uid=str(user.id))

    if response:
        response.set_cookie(
            config.JWT_ACCESS_COOKIE_NAME,
            token
        )
    return token