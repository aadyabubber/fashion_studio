import json
import os
from enum import Enum

from pydantic import BaseModel, Field


class Category(str, Enum):
    top = "top"
    bottom = "bottom"
    dress = "dress"
    outerwear = "outerwear"


class Garment(BaseModel):
    id: str = Field(min_length=1)
    category: Category
    name: str = Field(min_length=3)
    colour: str = Field(min_length=2)
    fabric: str = Field(min_length=2)
    fit: str = Field(min_length=2)
    detail: str = Field(min_length=2)
    photo: str = Field(min_length=3)


def load_garments(path: str, check_photos: bool = True) -> list[Garment]:
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)

    garments = [Garment.model_validate(item) for item in raw]

    ids = [g.id for g in garments]
    duplicates = {i for i in ids if ids.count(i) > 1}
    if duplicates:
        raise ValueError(f"Duplicate garment ids: {sorted(duplicates)}")

    if check_photos:
        missing = [g.photo for g in garments if not os.path.isfile(g.photo)]
        if missing:
            raise FileNotFoundError(f"Missing photo files: {missing}")

    return garments