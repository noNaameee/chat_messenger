from sqlalchemy import select
from database.models import User
from database.service import AsyncSess
from api.auth import config
import jwt
from jwt import InvalidTokenError
from fastapi import status
from shemas.user import UserShema
from fastapi.routing import APIRouter

user_router = APIRouter()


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
@user_router.post('/register')
async def create_new_user(
        user:UserShema,
        session:AsyncSess
):
    try:
        new_user = User(
            email=user.email,
            password=user.password
        )
        session.add(new_user)
        await session.commit()
        return {
            "message":f"User {user.email} successfully",
            "status":status.HTTP_200_OK
        }
    except ValueError as e:
        return {
            "message":"Warning: something went wrong in create user",
            "status":status.HTTP_500_INTERNAL_SERVER_ERROR
        }
@user_router.get('/users')
async def get_users(
    session:AsyncSess
):
    try:
        query = select(User)
        resp = await session.execute(query)
        result = resp.scalars().all()
        return result
    except Exception as e:
        return e