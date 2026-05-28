from fastapi import APIRouter
from app.schemas.action import ItemAction, OutfitAction

router = APIRouter(prefix="/actions", tags=["actions"])

item_actions = []
outfit_actions = []


@router.post("/item-action")
def create_item_action(item_action: ItemAction):
    item_actions.append(item_action)
    return item_action

@router.get("/item-actions")
def get_actions():
    return item_actions

@router.post("/outfit-action")
def create_outfit_action(outfit_action: OutfitAction):
    outfit_actions.append(outfit_action)
    return outfit_action

@router.get("/outfit-actions")
def get_outfit_actions():
    return outfit_actions
