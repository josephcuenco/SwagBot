from pydantic import BaseModel
from typing import Literal


class ItemAction(BaseModel):
    id: int
    item_id: int
    outfit_id: int
    action: Literal["kept", "disliked", "rerolled", "saved_for_later"]
    created_at: str
    source: Literal["builder", "recommendation", "saved_items"]


class OutfitAction(BaseModel):
    id: int
    outfit_id: int
    action: Literal["saved", "disliked", "other"]
    created_at: str

    