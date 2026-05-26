from fastapi import FastAPI
from app.api.routers import outfits, items, actions, recommendations

app = FastAPI()

app.include_router(outfits.router)
app.include_router(items.router)
app.include_router(actions.router)
app.include_router(recommendations.router)


@app.get("/")
def root():
    return {"message": "SwagBot is live!"}