import random

from fastapi import APIRouter, HTTPException
from app.api.routers import items, actions
from app.schemas.outfit import Outfit
from app.schemas.item import ItemType


router = APIRouter(prefix="/outfits", tags=["outfits"])


@router.get("/generate")
def generate_outfit():
    _items = items.sample_items
    tops = (item for  item in _items if item.type == "top")
    bottoms = (item for  item in _items if item.type == "bottom")
    shoes = (item for  item in _items if item.type == "shoes")

    return Outfit(
            id=1,
            top=random.choice(list(tops)),
            bottom=random.choice(list(bottoms)),
            shoes=random.choice(list(shoes)),
        )
    
@router.post("/reroll-item")
def reroll_item(outfit: Outfit, item_type: ItemType):
    current_items = {
        "top": outfit.top,
        "bottom": outfit.bottom,    
        "shoes": outfit.shoes,
    }

    current_item = current_items[item_type]

    options = [
        item for item in items.sample_items
        if item.type == item_type and item.id != current_item.id
    ]

    if not options:
        raise HTTPException(
            status_code=404, 
            detail=f"No other {item_type} items available to reroll."
        )

    replacement_item = random.choice(options)

    new_outfit = Outfit(
        id=outfit.id,
        top=(replacement_item if item_type == "top" else outfit.top),
        bottom=(replacement_item if item_type == "bottom" else outfit.bottom),
        shoes=(replacement_item if item_type == "shoes" else outfit.shoes),
    )
    
    return new_outfit

@router.get("/saved-outfits")
def get_saved_outfits():

    return actions.saved_outfits




