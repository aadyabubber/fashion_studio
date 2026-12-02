from typing import Literal

from pydantic import BaseModel

Pose = Literal["front", "three-quarter", "side", "walking"]
Aesthetic = Literal["editorial", "streetwear", "minimalist"]
Ratio = Literal["1:1", "4:5", "9:16"]

MODEL_PHOTOS = {
    "front": "photos/models/front-ai.jpg",
    "three-quarter": "photos/models/three-quarter-ai.jpg",
    "side": "photos/models/side-ai.jpg",
    "walking": "photos/models/walking-ai.jpg",
}

class ShotChoice(BaseModel):
    pose: Pose
    aesthetic: Aesthetic
    ratio: Ratio = "4:5"

    @property
    def model_photo(self) -> str:
        return MODEL_PHOTOS[self.pose]
