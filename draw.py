import os
from PIL import Image, ImageDraw, ImageFont

W = H = 2048
OUTLINE = (40, 30, 25)
OUT_W = 24

def make():
    img = Image.new("RGB", (W, H), (245, 235, 215))
    d = ImageDraw.Draw(img)

    # Wall (cream)
    d.rectangle((0, 0, W, 1280), fill=(245, 235, 215))
    # subtle kitchen hints: pale teal cabinet/window shapes on wall, low contrast
    d.rounded_rectangle((120, 200, 420, 560), radius=30, fill=(212, 228, 222))
    d.rounded_rectangle((1600, 180, 1920, 520), radius=30, fill=(212, 228, 222))
    d.rounded_rectangle((520, 120, 1080, 620), radius=40, fill=(252, 248, 232))

    # Counter surface (horizon ~y=640 final -> 1280)
    counter_top = 1280
    d.rectangle((0, counter_top, W, H), fill=(195, 150, 95))
    d.rectangle((0, counter_top, W, counter_top + 40), fill=(170, 125, 75))
    # darker band at bottom of counter front edge
    d.rectangle((0, H - 70, W, H), fill=(150, 110, 65))
    for i in range(1, 4):
        y = counter_top + 120 + i * 200
        d.line((0, y, W, y), fill=(175, 130, 80), width=6)

    # Shadow under cat and mug
    d.ellipse((520, counter_top - 40, 1080, counter_top + 60), fill=(160, 120, 70))
    d.ellipse((1280, counter_top - 40, 1820, counter_top + 60), fill=(160, 120, 70))

    # Cat geometry
    cx = 780
    head_cx = cx
    head_cy = 360
    head_r = 215

    # Body silhouette (sitting cat): chest narrower than hips
    body_pts = [
        (head_cx - 110, 520),   # neck left
        (cx - 180, 540),        # left shoulder (rounded)
        (cx - 210, 620),        # left upper side
        (cx - 260, 820),        # left hip (wider)
        (cx - 240, 1000),       # left haunch
        (cx - 180, 1180),       # left lower
        (cx - 120, 1260),       # left foot outer
        (cx - 70, 1280),        # left foot bottom
        (cx, 1240),             # center notch
        (cx + 70, 1280),        # right foot bottom
        (cx + 120, 1260),       # right foot outer
        (cx + 180, 1180),       # right lower
        (cx + 240, 1000),       # right haunch
        (cx + 260, 820),        # right hip (wider)
        (cx + 210, 620),        # right upper side
        (cx + 180, 540),        # right shoulder (rounded)
        (head_cx + 110, 520),   # neck right
        (head_cx + 55, 475),    # neck right inner
        (head_cx, 445),         # neck center
        (head_cx - 55, 475),    # neck left inner
    ]
    d.polygon(body_pts, fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    # front legs as vertical columns
    for lx in (cx - 115, cx + 45):
        d.rounded_rectangle((lx, 640, lx + 70, counter_top - 5), radius=32, fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)

    # Belly lighter (smaller, lower)
    d.ellipse((cx - 80, 820, cx + 80, 1160), fill=(245, 175, 100))

    # Stripes (fewer, softer)
    for yy in (620, 760, 900):
        d.arc((cx - 190, yy - 30, cx + 190, yy + 30), 200, 340, fill=(200, 110, 55), width=14)

    # Tail: smooth thick curve wrapping around base (many points)
    import math
    tail_pts = []
    for i in range(30):
        t = i / 29.0
        ang = math.radians(40 + t * 140)
        r = 270
        tx = cx + int(r * math.cos(ang))
        ty = 1120 + int(r * math.sin(ang) * 0.55)
        tail_pts.append((tx, ty))
    for i in range(len(tail_pts) - 1):
        d.line((tail_pts[i], tail_pts[i+1]), fill=(235, 140, 60), width=36)
    for pt in tail_pts:
        d.ellipse((pt[0]-18, pt[1]-18, pt[0]+18, pt[1]+18), fill=(235, 140, 60))
    tip = tail_pts[-1]
    d.ellipse((tip[0]-22, tip[1]-22, tip[0]+22, tip[1]+22), fill=(235, 140, 60), outline=OUTLINE, width=OUT_W//2)

    # Feet on counter (oval paws side by side)
    for fx in (cx - 95, cx + 95):
        d.ellipse((fx - 70, counter_top - 30, fx + 70, counter_top + 25), fill=(235, 140, 60), outline=OUTLINE, width=OUT_W//2)

    # Head
    d.ellipse((head_cx - head_r, head_cy - head_r, head_cx + head_r, head_cy + head_r), fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    # ears
    d.polygon([(head_cx - 150, head_cy - 120), (head_cx - 210, head_cy - 270), (head_cx - 50, head_cy - 175)], fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    d.polygon([(head_cx - 135, head_cy - 145), (head_cx - 190, head_cy - 240), (head_cx - 70, head_cy - 180)], fill=(245, 180, 180))
    d.polygon([(head_cx + 150, head_cy - 120), (head_cx + 210, head_cy - 270), (head_cx + 50, head_cy - 175)], fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    d.polygon([(head_cx + 135, head_cy - 145), (head_cx + 190, head_cy - 240), (head_cx + 70, head_cy - 180)], fill=(245, 180, 180))
    # tabby M
    d.arc((head_cx - 130, head_cy - 190, head_cx + 130, head_cy - 70), 200, 340, fill=(180, 90, 40), width=16)

    # Eyes huge, looking up-left away from mug
    eye_r = 52
    left_eye_cx = head_cx - 75
    right_eye_cx = head_cx + 75
    eye_cy = head_cy - 20
    for ecx in (left_eye_cx, right_eye_cx):
        d.ellipse((ecx - eye_r - 10, eye_cy - eye_r - 14, ecx + eye_r + 10, eye_cy + eye_r + 14), fill=(255, 255, 255), outline=OUTLINE, width=OUT_W//2)
    for ecx in (left_eye_cx, right_eye_cx):
        px = ecx - 18
        py = eye_cy - 18
        d.ellipse((px - 16, py - 20, px + 16, py + 20), fill=(30, 30, 30))
        d.ellipse((px - 7, py - 12, px + 2, py - 3), fill=(255, 255, 255))
    # eyebrows raised
    d.arc((left_eye_cx - 60, eye_cy - 80, left_eye_cx + 60, eye_cy - 25), 200, 340, fill=OUTLINE, width=14)
    d.arc((right_eye_cx - 60, eye_cy - 80, right_eye_cx + 60, eye_cy - 25), 200, 340, fill=OUTLINE, width=14)
    # muzzle
    d.ellipse((head_cx - 60, head_cy + 30, head_cx + 60, head_cy + 95), fill=(245, 180, 150))
    # nose
    d.polygon([(head_cx, head_cy + 38), (head_cx - 14, head_cy + 60), (head_cx + 14, head_cy + 60)], fill=(230, 120, 120))
    # tiny flat mouth
    d.line((head_cx - 16, head_cy + 78, head_cx + 16, head_cy + 78), fill=OUTLINE, width=8)
    # whiskers
    for side in (-1, 1):
        for k in range(3):
            yw = head_cy + 48 + k * 12
            d.line((head_cx + side*60, yw, head_cx + side*185, yw + side*6*k), fill=OUTLINE, width=6)

    # Halo tilted above head
    hx, hy = head_cx, head_cy - head_r - 70
    d.ellipse((hx - 190, hy - 45, hx + 190, hy + 45), outline=(255, 215, 90), width=22)
    d.ellipse((hx - 170, hy - 32, hx + 170, hy + 32), outline=(255, 235, 150), width=8)

    # Raised arm: thicker, two segments with elbow bend, frozen above mug
    paw_cx = 1440
    paw_cy = 1000
    shoulder = (cx + 200, 560)
    elbow = (cx + 290, 820)
    paw_pt = (paw_cx, paw_cy)
    for (a, b) in ((shoulder, elbow), (elbow, paw_pt)):
        d.line((a, b), fill=OUTLINE, width=62)
        d.line((a, b), fill=(235, 140, 60), width=46)
    # paw (bigger, clear toe beans)
    d.rounded_rectangle((paw_cx - 85, paw_cy - 55, paw_cx + 85, paw_cy + 55), radius=45, fill=(235, 140, 60), outline=OUTLINE, width=OUT_W)
    for tx in (-50, -20, 10, 40):
        d.ellipse((paw_cx + tx - 14, paw_cy - 70, paw_cx + tx + 14, paw_cy - 38), fill=(245, 180, 150), outline=OUTLINE, width=6)

    # Mug (tipped on side), ~380px long, taller
    mug_cx = 1500
    mug_cy = 1180
    d.rounded_rectangle((mug_cx - 190, mug_cy - 90, mug_cx + 190, mug_cy + 90), radius=90, fill=(210, 50, 50), outline=OUTLINE, width=OUT_W)
    # open end (interior)
    d.ellipse((mug_cx - 225, mug_cy - 88, mug_cx - 135, mug_cy + 88), fill=(60, 30, 20), outline=OUTLINE, width=OUT_W//2)
    d.ellipse((mug_cx - 220, mug_cy - 82, mug_cx - 140, mug_cy + 82), fill=(90, 50, 25))
    # handle on right end
    d.arc((mug_cx + 140, mug_cy - 105, mug_cx + 260, mug_cy + 105), -90, 90, fill=OUTLINE, width=OUT_W)
    # NOT ME text larger
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 84)
    except Exception:
        font = ImageFont.load_default()
    d.text((mug_cx + 10, mug_cy), "NOT ME", font=font, fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=OUTLINE)

    # Motion arcs above mug
    for a in range(3):
        d.arc((mug_cx - 250 - a*8, mug_cy - 280 - a*8, mug_cx + 250 - a*8, mug_cy - 80 - a*8), 200, 320, fill=(120, 120, 120), width=8)

    # Spill puddle: organic blob from overlapping ellipses
    spill_cx = 1620
    spill_cy = 1400
    for (ex, ey, ew, eh) in [(0, 0, 290, 110), (100, -30, 220, 90), (-150, 20, 200, 85), (190, 40, 180, 80), (-60, 55, 240, 95), (120, 75, 160, 70)]:
        d.ellipse((spill_cx + ex - ew, spill_cy + ey - eh, spill_cx + ex + ew, spill_cy + ey + eh), fill=(115, 70, 40))
    # glossy highlight patch (irregular, not bone-like)
    d.ellipse((spill_cx - 60, spill_cy - 70, spill_cx + 120, spill_cy - 20), fill=(170, 115, 70))
    d.ellipse((spill_cx - 30, spill_cy - 60, spill_cx + 90, spill_cy - 28), fill=(195, 140, 85))
    # drip trail connecting mug mouth to puddle (droplets, not a solid line)
    for i in range(6):
        t = i / 5.0
        dx = int(mug_cx - 195 + (spill_cx - 200 - (mug_cx - 195)) * t)
        dy = int(mug_cy + (spill_cy - 40 - mug_cy) * t)
        d.ellipse((dx - 10, dy - 8, dx + 10, dy + 8), fill=(80, 45, 25))
    # splash droplets
    for (dx, dy) in [(spill_cx + 260, spill_cy - 40), (spill_cx + 180, spill_cy - 100), (spill_cx - 260, spill_cy + 100)]:
        d.ellipse((dx - 16, dy - 12, dx + 16, dy + 12), fill=(80, 45, 25), outline=OUTLINE, width=6)
    # steam curls above spill
    for (sx, sy) in [(spill_cx - 60, spill_cy - 160), (spill_cx + 40, spill_cy - 180), (spill_cx + 140, spill_cy - 150)]:
        d.arc((sx, sy - 60, sx + 80, sy + 20), 200, 30, fill=(200, 200, 200), width=12)
        d.arc((sx + 40, sy - 120, sx + 120, sy - 40), 200, 30, fill=(200, 200, 200), width=12)

    # Coffee paw-print trail from puddle to cat's other paw (left foot)
    other_paw_cx = cx - 120
    other_paw_cy = counter_top - 10
    steps = 5
    for i in range(steps):
        t = i / (steps - 1)
        px = int(spill_cx - 320 + (other_paw_cx - (spill_cx - 320)) * t)
        py = int(spill_cy - 40 + (other_paw_cy - (spill_cy - 40)) * t)
        d.ellipse((px - 28, py - 20, px + 28, py + 20), fill=(70, 40, 20), outline=OUTLINE, width=4)
        for tx in (-20, -7, 7, 20):
            d.ellipse((px + tx - 8, py - 38, px + tx + 8, py - 22), fill=(70, 40, 20), outline=OUTLINE, width=4)

    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save("entry.png", "PNG")

if __name__ == "__main__":
    make()
    print("saved entry.png")