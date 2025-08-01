from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends
from fastapi import status
from fastapi import HTTPException
from log import logger
from dependencies import get_db
from schemas.auth import UserBase
from passlib.context import CryptContext
from models.auth import User
from jose import jwt
from datetime import datetime,timedelta
from fastapi.responses import Response
from fastapi.security import OAuth2PasswordRequestForm

SECRET_KEY="a3f1b2c45e67d89f1234567890abcdef"
ALGORITHM="HS256"

pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

router=APIRouter(prefix="/auth",tags=["auth"])




def create_token(user_id:int):
    payload={
        "sub":user_id,
        "exp":datetime.utcnow()+timedelta(minutes=30)
    }
    token=jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
    return token

async def authenticate_user(email:str,password:str,db:Session=Depends(get_db)):
    try:
        user=db.query(User).filter(User.email==email).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid credentials")
        if not pwd_context.verify(password,user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid credentials")
        return user
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"An error occurred")

@router.post("/register",status_code=status.HTTP_201_CREATED)
async def register(user_request:UserBase,db:Session=Depends(get_db)):
    try:
        hashed_password=pwd_context.hash(user_request.password)
        user=User(name=user_request.name,email=user_request.email,hashed_password=hashed_password)
        db.add(user)
        db.commit()
        db.refresh(user)
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"An error occurred")

    

@router.get('/users/',status_code=status.HTTP_200_OK)
async def get_users(db:Session=Depends(get_db)):
    try:
        users=db.query(User).all()
        return users
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"An error occurred")
    






    



@router.post("/login",status_code=status.HTTP_200_OK)
async def login(db:Session=Depends(get_db),form_data:OAuth2PasswordRequestForm=Depends()):
    try:
        user=authenticate_user(form_data.username,form_data.password,db)
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid credentials")
        token=create_token(user.id)
        return Response(content={"access_token":token,"token_type":"Bearer"})
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"An error occurred")


