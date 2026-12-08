from pydantic import BaseModel,EmailStr

class Base(BaseModel):
    pass
class UserShema(Base):
    email:EmailStr
    password:str
