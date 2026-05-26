from fastapi import APIRouter

router = APIRouter(prefix="/actions", tags=["actions"])

@router.get("/")
def get_actions():
    return {"message": "get actions!"}

