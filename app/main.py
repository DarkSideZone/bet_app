from fastapi import FastAPI 
from app.db import engine, Base
from app.routers import user

app = FastAPI()
app.include_router(user.router)

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
	return {"message": "API works"}
