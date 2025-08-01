from fastapi import FastAPI
from routers import post
from database import engine, Base
import models   
from routers import auth
from scalar_fastapi import get_scalar_api_reference
from routers import shipments

app=FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}   

@app.get("/scalar",include_in_schema=False)
async def get_scalar_api():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )

#create tables
Base.metadata.create_all(bind=engine)


app.include_router(post.router)
app.include_router(auth.router)
app.include_router(shipments.router)