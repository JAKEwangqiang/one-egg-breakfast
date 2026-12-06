"""One Egg, One Legendary Breakfast (IMAGE entry).

Draws one picture of a legendary breakfast made from a single egg
and plain kitchen ingredients, with the Python standard library
alone (own PNG encoder), and writes it to /output/entry.png.
Top-down shot: a sunny-side-up egg, toast, tomato and herbs on a
white plate, with a cup of coffee beside it on a wooden table.
"""

import os
import struct
import zlib


def _png_chunk(chunk_type, data):
    """Return one PNG chunk (length, type, data, CRC)."""
    chunk = struct.pack(">I", len(data)) + chunk_type + data
    chunk += struct.pack(">I", zlib.crc32(chunk_type + data) & 0xFFFFFFFF)
    return chunk


def _encode_png(width, height, rgb_rows):
    """Encode raw RGB rows (top to bottom) as a PNG byte string."""
    raw = b"".join(b"\x00" + bytes(row) for row in rgb_rows)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", ihdr)
        + _png_chunk(b"IDAT", zlib.compress(raw, 9))
        + _png_chunk(b"IEND", b"")
    )


def draw_breakfast():
    """Return (width, height, rgb_rows) of the breakfast plate picture."""
    w, h = 640, 640
    # Warm wooden table background.
    px = [[(176, 138, 90)] * w for _ in range(h)]
    for y in range(0, h, 96):
        for x in range(w):
            px[y][x] = (150, 114, 72)
    # Soft morning light from the top left.
    for y in range(h):
        for x in range(w):
            glow = max(0, 26 - (x + y) // 28)
            r, g, b = px[y][x]
            px[y][x] = (min(255, r + glow), min(255, g + glow), min(255, b + glow))

    def disc(cx, cy, r, color):
        for y in range(max(0, cy - r), min(h, cy + r + 1)):
            for x in range(max(0, cx - r), min(w, cx + r + 1)):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                    px[y][x] = color

    def ellipse(cx, cy, rx, ry, color):
        for y in range(max(0, cy - ry), min(h, cy + ry + 1)):
            for x in range(max(0, cx - rx), min(w, cx + rx + 1)):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                    px[y][x] = color

    # White plate with a soft grey rim.
    disc(320, 330, 235, (232, 228, 220))
    disc(320, 330, 218, (250, 248, 244))
    # Toast: two golden triangles on the left of the plate.
    for x0, y0 in ((150, 240), (170, 330)):
        for y in range(y0, y0 + 95):
            for x in range(x0, x0 + 110 - (y - y0)):
                if 0 <= x < w and 0 <= y < h:
                    px[y][x] = (214, 164, 92)
        for y in range(y0, y0 + 95):
            for x in range(x0, x0 + 110 - (y - y0)):
                if 0 <= x < w and 0 <= y < h and (x == x0 or y == y0):
                    px[y][x] = (146, 96, 44)
    # Fried egg: white blob with a glossy yolk, centre-right.
    ellipse(380, 320, 105, 88, (255, 253, 246))
    ellipse(392, 312, 62, 52, (250, 246, 236))
    disc(392, 312, 46, (240, 150, 30))
    disc(392, 312, 38, (248, 168, 48))
    disc(380, 300, 12, (252, 196, 90))
    # Tomato slices: two red rounds with lighter flesh.
    disc(300, 470, 42, (196, 52, 40))
    disc(300, 470, 32, (226, 92, 70))
    disc(392, 478, 38, (196, 52, 40))
    disc(392, 478, 29, (226, 92, 70))
    # Herbs: small green dots scattered over the egg and tomatoes.
    for cx, cy in ((350, 290), (420, 350), (300, 440), (410, 450), (360, 330)):
        disc(cx, cy, 5, (74, 128, 60))
    # Coffee cup, top right: white cup, dark coffee, cream swirl.
    disc(508, 150, 62, (250, 248, 244))
    disc(508, 150, 50, (88, 58, 34))
    disc(508, 150, 30, (112, 76, 46))
    disc(500, 142, 12, (196, 158, 118))
    return w, h, [tuple(c for tup in row for c in tup) for row in px]


def plate_size():
    """Return the picture size in pixels (gate: at most 1024x1024)."""
    return (640, 640)


def main():
    """Draw the breakfast plate and write it to /output/entry.png."""
    title = "One Egg, Legendary Breakfast: sunny-side-up on toast"
    print(title)
    width, height, rows = draw_breakfast()
    png = _encode_png(width, height, rows)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(png)


if __name__ == "__main__":
    main()
