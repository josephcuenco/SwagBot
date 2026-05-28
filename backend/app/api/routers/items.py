
from fastapi import APIRouter

from app.schemas.item import Item, ItemType
from app.api.routers import actions

router = APIRouter(prefix="/items", tags=["items"])

saved_items = []

sample_items = [
    Item(id=1, type="top", style="basic_tee", style_family="casual", color_name="red", color_family="red", fit="regular", pattern="none"),
    Item(id=2, type="top", style="hoodie", style_family="streetwear", color_name="black", color_family="black", fit="oversized", pattern="none"),
    Item(id=3, type="top", style="blouse", style_family="formal", color_name="cream", color_family="neutral", fit="fitted", pattern="floral"),

    Item(id=4, type="bottom", style="cargo_pants", style_family="workwear", color_name="olive_green", color_family="green", fit="regular", pattern="none"),
    Item(id=5, type="bottom", style="jeans", style_family="casual", color_name="navy", color_family="blue", fit="regular", pattern="none"),
    Item(id=6, type="bottom", style="tailored_trousers", style_family="formal", color_name="charcoal", color_family="gray", fit="fitted", pattern="none"),

    Item(id=7, type="shoes", style="low_top_sneakers", style_family="casual", color_name="white", color_family="white", fit=None, pattern="none"),
    Item(id=8, type="shoes", style="boots", style_family="edgy", color_name="black", color_family="black", fit=None, pattern="none"),
    Item(id=9, type="shoes", style="heels", style_family="formal", color_name="burgundy", color_family="red", fit=None, pattern="none"),
]

@router.get("/")
def get_items():
    return {"items": sample_items}

@router.get("/saved-items")
def get_saved_items():
    item_actions = actions.item_actions

    saved_item_ids = {
        action.item_id for action in item_actions
        if action.action == "saved_for_later"
    }

    saved_items = [
        item for item in sample_items
        if item.id in saved_item_ids
    ]

    return saved_items
