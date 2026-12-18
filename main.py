#!/usr/bin/env python3
# Owl Barista - Make Fun entry generator
# stdlib only: struct, zlib, math, os

import struct
import zlib
import math
import os

W, H = 1024, 1024

# ----- PNG writer -----
def png_write(path, pixels):
    """pixels: list of H rows, each row list of W (R,G,B) tuples"""
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter type 0
        row = pixels[y]
        for x in range(W):
            r, g, b = row[x]
            raw.extend(bytes([r, g, b]))
    compressed = zlib.compress(bytes(raw), 9)
    
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    out = b"\x89PNG\r\n\x1a\n"
    out += chunk(b"IHDR", ihdr)
    out += chunk(b"IDAT", compressed)
    out += chunk(b"IEND", b"")
    
    with open(path, "wb") as f:
        f.write(out)

# ----- Canvas helpers -----
def new_canvas(r, g, b):
    return [[(r, g, b) for _ in range(W)] for _ in range(H)]

def set_px(canvas, x, y, color):
    if 0 <= x < W and 0 <= y < H:
        canvas[y][x] = color

def fill_circle(canvas, cx, cy, r, color):
    r2 = r * r
    for dy in range(-r, r + 1):
        y = cy + dy
        if y < 0 or y >= H: continue
        dx_max = int(math.sqrt(max(0, r2 - dy * dy)))
        x0 = max(0, cx - dx_max)
        x1 = min(W - 1, cx + dx_max)
        row = canvas[y]
        for x in range(x0, x1 + 1):
            row[x] = color

def fill_ellipse(canvas, cx, cy, rx, ry, color):
    rx2 = rx * rx
    ry2 = ry * ry
    for dy in range(-ry, ry + 1):
        y = cy + dy
        if y < 0 or y >= H: continue
        dx_max = int(rx * math.sqrt(max(0, 1 - (dy * dy) / ry2)))
        x0 = max(0, cx - dx_max)
        x1 = min(W - 1, cx + dx_max)
        row = canvas[y]
        for x in range(x0, x1 + 1):
            row[x] = color

def fill_polygon(canvas, pts, color):
    # scanline fill
    if not pts: return
    ys = [p[1] for p in pts]
    ymin, ymax = max(0, min(ys)), min(H - 1, max(ys))
    for y in range(ymin, ymax + 1):
        xs = []
        n = len(pts)
        for i in range(n):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                t = (y - y1) / (y2 - y1)
                xs.append(x1 + t * (x2 - x1))
        xs.sort()
        for i in range(0, len(xs), 2):
            if i + 1 >= len(xs): break
            x0 = max(0, int(math.ceil(xs[i])))
            x1 = min(W - 1, int(math.floor(xs[i + 1])))
            row = canvas[y]
            for x in range(x0, x1 + 1):
                row[x] = color

def fill_rounded_rect(canvas, x0, y0, x1, y1, r, color):
    x0, x1 = sorted([x0, x1])
    y0, y1 = sorted([y0, y1])
    r = min(r, (x1 - x0) // 2, (y1 - y0) // 2)
    # corners
    for cx, cy in [(x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)]:
        fill_circle(canvas, cx, cy, r, color)
    # edges
    fill_rect(canvas, x0 + r, y0, x1 - r, y0 + r, color)
    fill_rect(canvas, x0 + r, y1 - r, x1 - r, y1, color)
    fill_rect(canvas, x0, y0 + r, x0 + r, y1 - r, color)
    fill_rect(canvas, x1 - r, y0 + r, x1, y1 - r, color)
    # center
    fill_rect(canvas, x0 + r, y0 + r, x1 - r, y1 - r, color)

def fill_rect(canvas, x0, y0, x1, y1, color):
    x0, x1 = max(0, min(x0, x1)), min(W - 1, max(x0, x1))
    y0, y1 = max(0, min(y0, y1)), min(H - 1, max(y0, y1))
    for y in range(y0, y1 + 1):
        row = canvas[y]
        for x in range(x0, x1 + 1):
            row[x] = color

def draw_thick_line(canvas, x0, y0, x1, y1, r, color):
    """Stamp filled circles along segment"""
    dx = x1 - x0
    dy = y1 - y0
    dist = math.hypot(dx, dy)
    if dist == 0:
        fill_circle(canvas, x0, y0, r, color)
        return
    steps = max(int(dist / (r * 0.5)), 1)
    for i in range(steps + 1):
        t = i / steps
        x = int(x0 + dx * t)
        y = int(y0 + dy * t)
        fill_circle(canvas, x, y, r, color)

# ----- Outline helper: draw shape twice (dark outline then fill) -----
def outline_circle(canvas, cx, cy, r, outline_color, fill_color):
    fill_circle(canvas, cx, cy, r + 2, outline_color)
    fill_circle(canvas, cx, cy, r, fill_color)

def outline_ellipse(canvas, cx, cy, rx, ry, outline_color, fill_color):
    fill_ellipse(canvas, cx, cy, rx + 2, ry + 2, outline_color)
    fill_ellipse(canvas, cx, cy, rx, ry, fill_color)

def outline_polygon(canvas, pts, outline_color, fill_color):
    # expand polygon slightly for outline
    # simple approach: draw outline as thick lines between vertices, then fill
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        draw_thick_line(canvas, x0, y0, x1, y1, 3, outline_color)
    fill_polygon(canvas, pts, fill_color)

def outline_rounded_rect(canvas, x0, y0, x1, y1, r, outline_color, fill_color):
    fill_rounded_rect(canvas, x0 - 2, y0 - 2, x1 + 2, y1 + 2, r + 2, outline_color)
    fill_rounded_rect(canvas, x0, y0, x1, y1, r, fill_color)

# ============================================================
# DRAWING STARTS HERE
# ============================================================

canvas = new_canvas(255, 240, 220)  # soft peach bg

# --- Background: round window top-right with sun ---
# Window cream disc
outline_ellipse(canvas, 880, 140, 80, 80, (160, 140, 110), (255, 248, 230))
# Sun yellow
fill_circle(canvas, 880, 140, 35, (255, 220, 100))
# Window frame hint
fill_ellipse(canvas, 880, 140, 82, 82, (180, 160, 130))  # will be covered mostly

# --- Counter band (wood brown) y >= 880 ---
fill_rect(canvas, 0, 880, 1023, 1023, (130, 95, 60))

# ============================================================
# OWL (LEFT, fully visible)
# ============================================================

DARK_BROWN = (70, 45, 25)
BROWN = (120, 80, 45)
CREAM = (255, 248, 230)
MUSTARD = (200, 170, 40)
TEAL = (60, 160, 150)
ORANGE = (230, 140, 30)
STEEL = (140, 145, 150)
WHITE = (255, 255, 255)
DARK_COFFEE = (40, 25, 15)
PALE_BLUE = (180, 210, 235)

# Ear tufts (draw BEFORE face/head) - triangles tips (215,255) and (445,255)
# Left tuft
outline_polygon(canvas, [(215, 255), (185, 340), (245, 340)], DARK_BROWN, BROWN)
# Right tuft
outline_polygon(canvas, [(445, 255), (415, 340), (475, 340)], DARK_BROWN, BROWN)

# Body ellipse (330,600) rx190 ry240
outline_ellipse(canvas, 330, 600, 190, 240, DARK_BROWN, BROWN)

# Belly cream ellipse (330,660) rx120 ry150
fill_ellipse(canvas, 330, 660, 120, 150, CREAM)

# Face cream disc (330,430) rx150 ry125
outline_ellipse(canvas, 330, 430, 150, 125, DARK_BROWN, CREAM)

# Left eye white (275,435) r38, pupil r16
outline_circle(canvas, 275, 435, 38, DARK_BROWN, WHITE)
fill_circle(canvas, 275, 435, 16, DARK_BROWN)

# Right eye half-shut: white (385,435) r38, brown lid top half + lash line
outline_circle(canvas, 385, 435, 38, DARK_BROWN, WHITE)
# Lid covers top half - brown filled arc
for dy in range(-38, 1):
    y = 435 + dy
    if y < 0 or y >= H: continue
    dx_max = int(math.sqrt(max(0, 38*38 - dy*dy)))
    x0 = max(0, 385 - dx_max)
    x1 = min(W-1, 385 + dx_max)
    row = canvas[y]
    for x in range(x0, x1 + 1):
        row[x] = DARK_BROWN
# Lash line - thick dark line across middle
draw_thick_line(canvas, 350, 435, 420, 435, 3, DARK_BROWN)
# Pupil on bottom half
fill_circle(canvas, 385, 455, 16, DARK_BROWN)

# Orange beak triangle (330,495) w56 h44 - FULLY VISIBLE above apron (apron top y=560)
beak_pts = [(330, 495), (302, 539), (358, 539)]
outline_polygon(canvas, beak_pts, DARK_BROWN, ORANGE)

# 3 ruffled feather lines on forehead
draw_thick_line(canvas, 260, 340, 240, 310, 4, DARK_BROWN)
draw_thick_line(canvas, 330, 330, 330, 295, 4, DARK_BROWN)
draw_thick_line(canvas, 400, 340, 420, 310, 4, DARK_BROWN)

# Sleep bubble pale blue (150,330)
outline_circle(canvas, 150, 330, 18, (100, 150, 180), PALE_BLUE)
# Small highlight
fill_circle(canvas, 145, 325, 4, (220, 240, 255))

# Apron MUSTARD-YELLOW trapezoid x235-425 y560-800 on belly
# Trapezoid: top wider (235-425), bottom narrower (265-395) at y=800
apron_pts = [(235, 560), (425, 560), (395, 800), (265, 800)]
outline_polygon(canvas, apron_pts, (140, 110, 20), MUSTARD)
# Pocket outline (rect on apron)
fill_rounded_rect(canvas, 300, 620, 360, 720, 8, (160, 130, 20))
fill_rounded_rect(canvas, 304, 624, 356, 716, 6, MUSTARD)
# Neck strap - lines from top corners up to neck
draw_thick_line(canvas, 235, 560, 260, 480, 5, (160, 130, 20))
draw_thick_line(canvas, 425, 560, 400, 480, 5, (160, 130, 20))
# Waist ties - lines from bottom corners out
draw_thick_line(canvas, 265, 800, 220, 840, 5, (160, 130, 20))
draw_thick_line(canvas, 395, 800, 440, 840, 5, (160, 130, 20))

# Feet orange ellipses (255,855) and (405,855) rx55 ry24
outline_ellipse(canvas, 255, 855, 55, 24, DARK_BROWN, ORANGE)
outline_ellipse(canvas, 405, 855, 55, 24, DARK_BROWN, ORANGE)
# Toe lines
for cx in [255, 405]:
    draw_thick_line(canvas, cx - 35, 855, cx - 15, 855, 3, DARK_BROWN)
    draw_thick_line(canvas, cx + 15, 855, cx + 35, 855, 3, DARK_BROWN)
    draw_thick_line(canvas, cx - 10, 855, cx + 10, 855, 3, DARK_BROWN)

# ============================================================
# WING + PITCHER + MILK STREAM
# ============================================================

# Wing thick brown band (470,620) -> (585,520)
draw_thick_line(canvas, 470, 620, 585, 520, 28, DARK_BROWN)
draw_thick_line(canvas, 470, 620, 585, 520, 22, BROWN)

# Pitcher steel-grey trapezoid x560-680 y470-580, spout right edge (688,500), handle left touching wing
# Body
pitcher_pts = [(560, 470), (680, 470), (680, 580), (560, 580)]
outline_polygon(canvas, pitcher_pts, (90, 95, 100), STEEL)
# Spout - triangle on right
spout_pts = [(680, 490), (700, 500), (680, 510)]
outline_polygon(canvas, spout_pts, (90, 95, 100), STEEL)
# Handle - arc on left touching wing
draw_thick_line(canvas, 560, 490, 540, 500, 8, (90, 95, 100))
draw_thick_line(canvas, 540, 500, 560, 510, 8, (90, 95, 100))
draw_thick_line(canvas, 560, 490, 560, 510, 8, STEEL)

# Milk stream ONE thick band grey r14/white r10 curve
# Points: (688,500)->(705,560)->(720,615)->(728,652) ending ON heart
stream_pts = [(688, 500), (705, 560), (720, 615), (728, 652)]
# Draw as connected thick segments with grey outline + white core
for i in range(len(stream_pts) - 1):
    x0, y0 = stream_pts[i]
    x1, y1 = stream_pts[i + 1]
    draw_thick_line(canvas, x0, y0, x1, y1, 14, (100, 105, 110))  # grey outline
    draw_thick_line(canvas, x0, y0, x1, y1, 10, WHITE)             # white core

# ============================================================
# MUG (foreground right, HUGE)
# ============================================================

# Mug teal rounded rect x610-920 y665-885
outline_rounded_rect(canvas, 610, 665, 920, 885, 30, (30, 100, 95), TEAL)

# Handle CONNECTED: band arc (900,715)->(955,740)->(968,775)->(955,815)->(900,840) dark r20/teal r15
# Ends x=900 INSIDE mug body, no gap
handle_pts = [(900, 715), (955, 740), (968, 775), (955, 815), (900, 840)]
for i in range(len(handle_pts) - 1):
    x0, y0 = handle_pts[i]
    x1, y1 = handle_pts[i + 1]
    draw_thick_line(canvas, x0, y0, x1, y1, 20, (30, 70, 65))  # dark outline
    draw_thick_line(canvas, x0, y0, x1, y1, 15, TEAL)           # teal core

# Coffee ellipse (765,668) rx152 ry46 dark brown
fill_ellipse(canvas, 765, 668, 152, 46, DARK_COFFEE)

# Crooked heart ONE cream mass:
# Left lobe (700,648) r44, right lobe (775,652) r30 overlapping
# Big triangle (662,655)-(812,660)-(728,728)
# Dark-brown larger copies first as outline

# Outline first (dark brown larger)
fill_circle(canvas, 700, 648, 46, DARK_COFFEE)
fill_circle(canvas, 775, 652, 32, DARK_COFFEE)
outline_polygon(canvas, [(662, 655), (812, 660), (728, 728)], DARK_COFFEE, DARK_COFFEE)

# Fill cream
fill_circle(canvas, 700, 648, 44, CREAM)
fill_circle(canvas, 775, 652, 30, CREAM)
fill_polygon(canvas, [(662, 655), (812, 660), (728, 728)], CREAM)

# Steam curls 2 above mug
draw_thick_line(canvas, 720, 650, 700, 620, 6, (220, 220, 230))
draw_thick_line(canvas, 700, 620, 685, 595, 4, (210, 210, 225))
draw_thick_line(canvas, 810, 650, 830, 620, 6, (220, 220, 230))
draw_thick_line(canvas, 830, 620, 845, 595, 4, (210, 210, 225))

# Feather puffs near owl
for x, y in [(180, 580), (480, 590), (220, 720)]:
    fill_circle(canvas, x, y, 8, (160, 120, 80))
    fill_circle(canvas, x + 3, y - 3, 5, (180, 140, 90))

# ============================================================
# OUTPUT
# ============================================================

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    png_write(out_path, canvas)
    size = os.path.getsize(out_path)
    print(f"Wrote {out_path} ({size} bytes)")

if __name__ == "__main__":
    main()