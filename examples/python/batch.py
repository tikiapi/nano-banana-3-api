"""Batch: one idea in four shapes, one call."""

from tikiapi import batch, save, wait

ORDER = dict(
    model="nano-banana-3",
    prompt="A bottle of cold brew coffee on black volcanic rock, a splash of coffee frozen in the air behind it, one orange light from the side, an ad photo",
    resolution="1K",
)
SHAPES = ["1:1", "4:5", "9:16", "16:9"]

items = batch([{**ORDER, "aspect_ratio": shape} for shape in SHAPES])
for shape, item in zip(SHAPES, items):
    if item["ok"]:
        print("Saved", save(wait(item["generation"]), f"batch-{shape.replace(':', 'x')}"))
    else:
        print(shape, "was refused:", item["error"]["message"])
