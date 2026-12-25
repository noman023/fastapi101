from fastapi import FastAPI

from app.routers.products import router as db_check

app = FastAPI()
app.include_router( db_check)

@app.get("/")
async def root():
    return {"message": "hello world from fastapi"}
