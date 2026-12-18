import pymupdf
import random

d = pymupdf.open()

p = d.new_page(width=400, height=400)

p.draw_rect(
    p.rect,
    color=None,
    fill=(0.01, 0.01, 0.08)
)

for _ in range(60):
    x = random.randint(5, 395)
    y = random.randint(5, 395)

    p.draw_circle(
        (x, y),
        2,
        color=None,
        fill=(1, 0.7, 0.2)
    )

for r, c in [
    (100, (0.3, 0.1, 0.8)),
    (75, (1, 0.3, 0.2)),
    (48, (1, 0.7, 0.1)),
    (30, (0, 0, 0))
]:
    p.draw_circle(
        (200, 190),
        r,
        color=None,
        fill=c
    )

p.insert_text(
    (115, 340),
    "BLACK HOLE",
    fontsize=25,
    color=(1, 0.8, 0.3)
)

d.save("Black_Hole.pdf")
d.close()