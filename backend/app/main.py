from fastapi import FastAPI
from app.api.routers import outfits

app = FastAPI()

app.include_router(outfits.router)


@app.get("/")
def root():
    return {"message": "SwagBot is live!"}