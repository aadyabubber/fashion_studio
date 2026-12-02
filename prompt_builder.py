from garment_spec import Garment

AESTHETICS = {
    "editorial": "high-fashion editorial look, clean lines, dramatic studio lighting",
    "streetwear": "urban streetwear look, casual styling, natural city light",
    "minimalist": "minimalist look, neutral tones, soft even light",
}

def build_prompt(garment: Garment, aesthetic: str, background: str = "plain studio backdrop") -> str:
    if aesthetic not in AESTHETICS:
        raise ValueError(f"Unknown aesthetic: {aesthetic}. Choose from {sorted(AESTHETICS)}")
    return (
        f"A full-body photo of a model wearing {garment.name}, "
        f"{garment.fit} fit, made of {garment.fabric}. "
        f"Style: {AESTHETICS[aesthetic]}. "
        f"Background: {background}. "
        "Keep the garment exactly as in the reference photo. No text, no watermark."
    )
