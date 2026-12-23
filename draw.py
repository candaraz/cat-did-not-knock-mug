import os
from PIL import Image, ImageDraw, ImageFont

W = H = 2048
OUTLINE = (40, 30, 25)
OUT_W = 24

def make():
    img = Image.new("RGB", (W, H), (245, 235, 215))
    d = ImageDraw.Draw(img)

    # Wall background already cream. Window light shape.
    wx0, wy0, wx1, wy1 = 1500, 80, 1920, 640
    d.rectangle((wx0, wy0, wx1, wy1), fill=(255, 248, 225), outline=OUTLINE, width=OUT_W)
    mx = (wx0 + wx1) // 2
    my = (wy0 + wy1) // 2
    d.line((mx, wy0, mx, wy1), fill=OUTLINE, width=OUT_W)
    d.line((wx0, my, wx1, my), fill=OUTLINE, width=OUT_W)
    # light wash on wall
    d.ellipse((1200, 0, 2048, 900), fill=(250, 242, 220))

    # Counter surface (lower half)
    counter_top = 1180
    # counter body
    d.rectangle((0, counter_top, W, H), fill=(195, 150, 95), outline=OUTLINE, width=OUT_W)
    # darker front edge
    d.rectangle((0, counter_top, W, counter_top + 40), fill=(170, 125, 75))
    # subtle plank lines
    for i in range(1, 5):
        y = counter_top + 120 + i * 180
        d.line((0, y, W, y), fill=(175, 130, 80), width=8)

    # Shadow under cat/mug area
    d.ellipse((520, counter_top - 30, 1000, counter_top + 60), fill=(160, 120, 70))
    d.ellipse((1300, counter_top - 30, 1750, counter_top + 60), fill=(160, 120, 70))

    # Second upright mug (small, untouched) on counter left-ish background
    umx, umy = 320, counter_top - 60
    # body
    d.rounded_rectangle((umx - 50, umy - 70, umx + 50, umy + 70), radius=20, fill=(120, 170, 120), outline=OUTLINE, width=OUT_W // 2)
    # rim
    d.ellipse((umx - 55, umy - 90, umx + 55, umy - 60), fill=(120, 170, 120), outline=OUTLINE, width=OUT_W // 2)
    # handle
    d.arc((umx + 30, umy - 40, umx + 90, umy + 40), -90, 90, fill=OUTLINE, width=OUT_W // 2)

    # Cat
    cat_cx = 760
    cat_cy_body = 1500
    body_w = 460
    body_h = 560
    bx0 = cat_cx - body_w // 2
    by0 = cat_cy_body - body_h // 2
    bx1 = cat_cx + body_w // 2
    by1 = cat_cy_body + body_h // 2
    # body
    d.ellipse((bx0, by0, bx1, by1), fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    # belly lighter
    d.ellipse((cat_cx - 120, cat_cy_body - 60, cat_cx + 120, cat_cy_body + 200), fill=(245, 175, 100))
    # outline re-draw belly? no need
    # stripes on body
    for yy in range(-180, 200, 90):
        d.arc((bx0 + 20, cat_cy_body + yy - 40, bx1 - 20, cat_cy_body + yy + 40), 200, 340, fill=(180, 90, 40), width=18)
    # head
    head_r = 210
    head_cx = cat_cx
    head_cy = by0 - 80
    d.ellipse((head_cx - head_r, head_cy - head_r, head_cx + head_r, head_cy + head_r), fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    # ears
    # left ear
    d.polygon([(head_cx - 150, head_cy - 120), (head_cx - 200, head_cy - 260), (head_cx - 60, head_cy - 170)], fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    d.polygon([(head_cx - 130, head_cy - 140), (head_cx - 180, head_cy - 230), (head_cx - 80, head_cy - 175)], fill=(245, 180, 180))
    # right ear
    d.polygon([(head_cx + 150, head_cy - 120), (head_cx + 200, head_cy - 260), (head_cx + 60, head_cy - 170)], fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    d.polygon([(head_cx + 130, head_cy - 140), (head_cx + 180, head_cy - 230), (head_cx + 80, head_cy - 175)], fill=(245, 180, 180))
    # stripes on head (tabby M)
    d.arc((head_cx - 120, head_cy - 180, head_cx + 120, head_cy - 60), 200, 340, fill=(180, 90, 40), width=16)
    # eyes: huge, looking up-left
    eye_r = 46
    left_eye_cx = head_cx - 70
    right_eye_cx = head_cx + 70
    eye_cy = head_cy - 20
    for ecx in (left_eye_cx, right_eye_cx):
        d.ellipse((ecx - eye_r - 8, eye_cy - eye_r - 12, ecx + eye_r + 8, eye_cy + eye_r + 12), fill=(255, 255, 255), outline=OUTLINE, width=OUT_W // 2)
    # pupils looking up-left
    for ecx in (left_eye_cx, right_eye_cx):
        px = ecx - 14
        py = eye_cy - 16
        d.ellipse((px - 14, py - 18, px + 14, py + 18), fill=(30, 30, 30))
        # highlight
        d.ellipse((px - 6, py - 10, px + 2, py - 2), fill=(255, 255, 255))
    # eyebrows raised
    d.arc((left_eye_cx - 55, eye_cy - 70, left_eye_cx + 55, eye_cy - 20), 200, 340, fill=OUTLINE, width=14)
    d.arc((right_eye_cx - 55, eye_cy - 70, right_eye_cx + 55, eye_cy - 20), 200, 340, fill=OUTLINE, width=14)
    # muzzle
    d.ellipse((head_cx - 55, head_cy + 30, head_cx + 55, head_cy + 90), fill=(245, 180, 150))
    # nose
    d.polygon([(head_cx, head_cy + 35), (head_cx - 12, head_cy + 55), (head_cx + 12, head_cy + 55)], fill=(230, 120, 120))
    # mouth tiny flat line
    d.line((head_cx - 14, head_cy + 72, head_cx + 14, head_cy + 72), fill=OUTLINE, width=8)
    # whiskers
    for side in (-1, 1):
        for k in range(3):
            yw = head_cy + 45 + k * 12
            d.line((head_cx + side*55, yw, head_cx + side*170, yw + side*8*k), fill=OUTLINE, width=6)

    # Tail curled neatly around feet
    tail_pts = [
        (cat_cx + 200, cat_cy_body + 120),
        (cat_cx + 270, cat_cy_body + 240),
        (cat_cx + 230, cat_cy_body + 360),
        (cat_cx + 110, cat_cy_body + 380),
        (cat_cx + 30, cat_cy_body + 320),
    ]
    for i in range(len(tail_pts) - 1):
        d.line((tail_pts[i], tail_pts[i+1]), fill=(235, 140, 60), width=32)
    for pt in tail_pts:
        d.ellipse((pt[0]-16, pt[1]-16, pt[0]+16, pt[1]+16), fill=(235, 140, 60))
    # tail tip
    tip = tail_pts[-1]
    d.ellipse((tip[0]-20, tip[1]-20, tip[0]+20, tip[1]+20), fill=(235, 140, 60), outline=OUTLINE, width=OUT_W//2)
    # tail outline-ish: draw dark outline lines slightly? skip

    # Feet
    for fx in (cat_cx - 90, cat_cx + 90):
        d.ellipse((fx - 55, by1 - 20, fx + 55, by1 + 40), fill=(235, 140, 60), outline=OUTLINE, width=OUT_W//2)

    # Raised paw (caught in act) near mug
    paw_cx = 1300
    paw_cy = counter_top - 150
    d.rounded_rectangle((paw_cx - 65, paw_cy - 40, paw_cx + 65, paw_cy + 40), radius=35, fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    # toes
    for tx in (-35, -12, 12, 35):
        d.ellipse((paw_cx + tx - 11, paw_cy - 55, paw_cx + tx + 11, paw_cy - 30), fill=(245, 180, 150), outline=OUTLINE, width=6)
    # motion freeze lines near paw
    for k in range(3):
        d.line((paw_cx + 70 + k*12, paw_cy - 30 + k*6, paw_cx + 95 + k*12, paw_cy - 30 + k*6), fill=OUTLINE, width=6)

    # Mug (tipped on side)
    mug_cx = 1500
    mug_cy = counter_top - 40
    # body capsule horizontal
    d.rounded_rectangle((mug_cx - 170, mug_cy - 80, mug_cx + 170, mug_cy + 80), radius=80, fill=(210, 50, 50), outline=OUTLINE, width=OUT_W)
    # open end (interior)
    d.ellipse((mug_cx - 200, mug_cy - 75, mug_cx - 120, mug_cy + 75), fill=(60, 30, 20), outline=OUTLINE, width=OUT_W//2)
    # coffee rim stain
    d.ellipse((mug_cx - 195, mug_cy - 70, mug_cx - 125, mug_cy + 70), fill=(90, 50, 25))
    # handle
    d.arc((mug_cx + 120, mug_cy - 90, mug_cx + 230, mug_cy + 90), -90, 90, fill=OUTLINE, width=OUT_W)
    # "NOT ME" text on mug
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
    except Exception:
        font = ImageFont.load_default()
    d.text((mug_cx + 10, mug_cy), "NOT ME", font=font, fill=(255, 255, 255), anchor="mm", stroke_width=2, stroke_fill=OUTLINE)

    # Spill puddle
    spill_cx = 1650
    spill_cy = counter_top + 30
    puddle_pts = [
        (spill_cx - 200, spill_cy),
        (spill_cx - 120, spill_cy - 40),
        (spill_cx + 80, spill_cy - 30),
        (spill_cx + 220, spill_cy + 20),
        (spill_cx + 180, spill_cy + 90),
        (spill_cx - 60, spill_cy + 100),
        (spill_cx - 220, spill_cy + 60),
    ]
    d.polygon(puddle_pts, fill=(110, 70, 40), outline=OUTLINE, width=OUT_W//2)
    # glossy highlight
    d.ellipse((spill_cx - 80, spill_cy - 10, spill_cx + 60, spill_cy + 40), fill=(140, 95, 55))
    # drip trail from mug to puddle
    d.line((mug_cx + 160, mug_cy + 70, spill_cx - 100, spill_cy - 20), fill=(90, 55, 30), width=18)
    # splash droplets
    for (dx, dy) in [(spill_cx + 260, spill_cy - 40), (spill_cx + 150, spill_cy - 70), (spill_cx - 240, spill_cy + 90), (spill_cx + 50, spill_cy + 120)]:
        d.ellipse((dx-18, dy-12, dx+18, dy+12), fill=(90, 55, 30), outline=OUTLINE, width=6)
    # steam curls rising from spill
    for i, (sx, sy) in enumerate([(spill_cx - 60, spill_cy - 60), (spill_cx + 40, spill_cy - 80), (spill_cx + 150, spill_cy - 50)]):
        d.arc((sx, sy - 60, sx + 80, sy + 20), 200, 30, fill=(200, 200, 200), width=12)
        d.arc((sx + 40, sy - 120, sx + 120, sy - 40), 200, 30, fill=(200, 200, 200), width=12)

    # Coffee paw-print trail from spill to cat's other paw
    other_paw_cx = cat_cx + 120
    other_paw_cy = counter_top - 10
    # paw prints along path
    steps = 5
    for i in range(steps):
        t = i / (steps - 1)
        px = int(spill_cx - 260 + (other_paw_cx - (spill_cx - 260)) * t)
        py = int(spill_cy - 20 + (other_paw_cy - (spill_cy - 20)) * t)
        # pad
        d.ellipse((px - 26, py - 18, px + 26, py + 18), fill=(70, 40, 20), outline=OUTLINE, width=4)
        for tx in (-18, -6, 6, 18):
            d.ellipse((px + tx - 7, py - 34, px + tx + 7, py - 20), fill=(70, 40, 20), outline=OUTLINE, width=4)
    # other paw on counter
    d.rounded_rectangle((other_paw_cx - 50, other_paw_cy - 30, other_paw_cx + 50, other_paw_cy + 30), radius=25, fill=(235, 140, 60), outline=OUTLINE, width=OUT_W//2)

    # Halo tilted above cat head
    hx, hy = head_cx, head_cy - head_r - 60
    d.ellipse((hx - 170, hy - 40, hx + 170, hy + 40), outline=(255, 215, 90), width=22)
    d.ellipse((hx - 150, hy - 28, hx + 150, hy + 28), outline=(255, 235, 150), width=8)

    # Motion arc lines showing mug fall path (dashed-ish arcs)
    for a in range(3):
        d.arc((mug_cx - 220 - a*10, mug_cy - 260 - a*10, mug_cx + 220 - a*10, mug_cy - 60 - a*10), 200, 320, fill=(120, 120, 120), width=8)

    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save("entry.png", "PNG")

if __name__ == "__main__":
    make()
    print("saved entry.png")