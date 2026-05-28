from typing import Literal

from pydantic import BaseModel

from app.schemas.item import Item


class Outfit(BaseModel):
    id: int
    top: Item
    bottom: Item
    shoes: Item

