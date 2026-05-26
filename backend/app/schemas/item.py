# from uuid import UUID
from typing import Literal

from pydantic import BaseModel


# Predefined item types
ItemType = Literal["top", "bottom", "shoes"]

Style = Literal[
    # tops
    "basic_tee",
    "button_down",
    "blouse",
    "hoodie",
    "sweater",
    "tank_top",
    "denim_jacket",
    "bomber_jacket",
    "blazer",

    # bottoms
    "jeans",
    "cargo_pants",
    "chinos",
    "tailored_trousers",
    "leggings",
    "athletic_shorts",
    "denim_shorts",
    "skirt",
    "sweatpants",
    "plain_shorts",

    # shoes
    "low_top_sneakers",
    "high_top_sneakers",
    "running_shoes",
    "boots",
    "loafers",
    "heels",
    "sandals",
    "flats",
    "flip_flops",
]

StyleFamily = Literal[
    "casual",
    "formal",
    "sporty",
    "streetwear",
    "minimal",
    "preppy",
    "edgy",
    "boho",
    "workwear",
]

ColorName = Literal[
    "black",
    "white",
    "cream",
    "light_gray",
    "charcoal",
    "blue",
    "navy",
    "sky_blue",
    "royal_blue",
    "forest_green",
    "olive_green",
    "sage_green",
    "red",
    "burgundy",
    "pink",
    "lavender",
    "purple",
    "yellow",
    "mustard",
    "tan",
    "brown",
    "orange",
]

ColorFamily = Literal[
    "black",
    "white",
    "gray",
    "blue",
    "green",
    "red",
    "pink",
    "purple",
    "yellow",
    "brown",
    "orange",
    "neutral",
]

Fit = Literal["oversized", "regular", "fitted"]

Pattern = Literal[
    "none",
    "stripes",
    "floral",
    "camo",
    "plaid",
    "polka_dots",
    "graphic",
    "colorblock",
    "animal_print",
]


class Item(BaseModel):
    id: int
    type: ItemType
    style: Style
    style_family: StyleFamily
    color_name: ColorName
    color_family: ColorFamily
    fit: Fit | None
    pattern: Pattern



