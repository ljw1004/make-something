"""Catalogue cover and tank icon on the story background."""

from PIL import Image

from plate import ART


def place(canvas, name, x, y, w, h):
    with Image.open(ART / "items" / name) as obj:
        tile = obj.convert("RGBA")
    tile.thumbnail((w, h), Image.Resampling.LANCZOS)
    canvas.paste(tile, (x - tile.width // 2, y - tile.height // 2), tile)


if __name__ == "__main__":
    with Image.open(ART / "jali.webp") as surface:
        board = surface.convert("RGB")
    assert board.size == (780, 1688)
    icon = board.crop((0, 0, 780, 780)).resize((512, 512), Image.Resampling.LANCZOS)
    place(board, "bullet.webp", 390, 492, 755, 490)
    place(board, "timed-animated.webp", 390, 1205, 314, 452)
    place(board, "carb-animated.webp", 132, 1218, 180, 204)
    place(board, "clutch.webp", 635, 1218, 202, 202)
    board.save(ART / "cover.png")
    place(icon, "tank.webp", 256, 256, 484, 414)
    icon.save(ART.parent / "icon.png")
