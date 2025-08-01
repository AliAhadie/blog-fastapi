from fastapi import APIRouter
from dependencies import get_db
from schemas.post import PostBase
from models.post import Post
from sqlalchemy.orm import Session
from fastapi import Depends
from fastapi import status
from fastapi import HTTPException
from log import logger
from enum import Enum
from fastapi import Response

router=APIRouter(prefix="/posts",tags=["posts"])

@router.post("/create/",status_code=status.HTTP_201_CREATED)
async def create_post(post_request:PostBase,db:Session=Depends(get_db)):
    post=Post(**post_request.model_dump())
    db.add(post)
    db.commit()

    return post 

@router.get("/",status_code=status.HTTP_200_OK)
async def get_posts(db:Session=Depends(get_db)):
    posts=db.query(Post).all()
    return posts

@router.get('/post/{post_id}/',status_code=status.HTTP_200_OK)
async def get_post(post_id:int,db:Session=Depends(get_db)):
    try:
        post=db.query(Post).filter(Post.id==post_id).first()
        return post

    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"An error occurred")



@router.put('/update/{post_id}',status_code=status.HTTP_200_OK)
async def update_post(post_id:int,post_request:PostBase,db:Session=Depends(get_db)) :
    try:
        post=db.query(Post).filter(Post.id==post_id).first()
        post.title=post_request.title
        post.content=post_request.content
        db.commit()
        return post
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"An error occurred")

@router.delete('/delete/{post_id}',status_code=status.HTTP_200_OK)
async def delete_post(post_id:int,db:Session=Depends(get_db)):
    try:
        post=db.query(Post).filter(Post.id==post_id).first()
        db.delete(post)
        db.commit()
        return Response(status_code=status.HTTP_204_OK,content="Post deleted successfully")
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"An error occurred")

class StatusChoice(Enum):
    draft="draft",'Draft'
    published="published",'Published'
    archived="archived",'Archived'
