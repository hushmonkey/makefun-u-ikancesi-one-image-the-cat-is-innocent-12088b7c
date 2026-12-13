#!/usr/bin/env python3
"""
One Image: The Cat Is Innocent
Generates a funny cat image with innocent pose beside evidence of mischief.
Pure Python - no external dependencies.
"""
import os
import sys
import zlib
import struct
import math

def write_png(filename, width, height, pixels):
    """Write a PNG file from RGB pixel data. pixels is a list of (r,g,b) tuples."""
    # PNG signature
    png_signature = b'\x89PNG\r\n\x1a\n'
    
    def make_chunk(chunk_type, data):
        crc = zlib.crc32(chunk_type + data) & 0xffffffff
        return struct.pack('>I', len(data)) + chunk_type + data + struct.pack('>I', crc)
    
    # IHDR chunk
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    
    # IDAT chunk - compress scanlines with filter type 0 (None)
    raw_data = bytearray()
    for y in range(height):
        raw_data.append(0)  # filter type 0
        for x in range(width):
            r, g, b = pixels[y * width + x]
            raw_data.extend([r, g, b])
    
    compressed = zlib.compress(raw_data, level=9)
    
    # IEND chunk
    iend_data = b''
    
    with open(filename, 'wb') as f:
        f.write(png_signature)
        f.write(make_chunk(b'IHDR', ihdr_data))
        f.write(make_chunk(b'IDAT', compressed))
        f.write(make_chunk(b'IEND', iend_data))

def draw_cat_innocent(pixels, width, height, cx, cy, scale=1.0):
    """Draw a cat sitting innocently with paws folded."""
    s = int(scale)
    
    def set_pixel(x, y, color):
        if 0 <= x < width and 0 <= y < height:
            pixels[y * width + x] = color
    
    def draw_ellipse(px, py, rx, ry, color, outline=None, outline_width=1):
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                if (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry) <= 1:
                    set_pixel(px + dx, py + dy, color)
        if outline:
            for dy in range(-ry - outline_width, ry + outline_width + 1):
                for dx in range(-rx - outline_width, rx + outline_width + 1):
                    dist = (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry)
                    if 1 < dist <= (1 + outline_width / max(rx, ry)) ** 2:
                        set_pixel(px + dx, py + dy, outline)
    
    def draw_polygon(points, color, outline=None, outline_width=1):
        # Simple polygon fill using scanline
        min_y = max(0, min(p[1] for p in points))
        max_y = min(height - 1, max(p[1] for p in points))
        for y in range(min_y, max_y + 1):
            intersections = []
            for i in range(len(points)):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % len(points)]
                if (y1 <= y < y2) or (y2 <= y < y1):
                    if y2 != y1:
                        x = x1 + (x2 - x1) * (y - y1) / (y2 - y1)
                        intersections.append(x)
            intersections.sort()
            for i in range(0, len(intersections), 2):
                if i + 1 < len(intersections):
                    x_start = max(0, int(math.ceil(intersections[i])))
                    x_end = min(width - 1, int(math.floor(intersections[i + 1])))
                    for x in range(x_start, x_end + 1):
                        set_pixel(x, y, color)
        if outline:
            for i in range(len(points)):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % len(points)]
                steps = max(abs(x2 - x1), abs(y2 - y1))
                for step in range(steps + 1):
                    t = step / max(1, steps)
                    x = int(x1 + (x2 - x1) * t)
                    y = int(y1 + (y2 - y1) * t)
                    for dy in range(-outline_width, outline_width + 1):
                        for dx in range(-outline_width, outline_width + 1):
                            set_pixel(x + dx, y + dy, outline)
    
    # Colors
    CAT_FUR = (200, 180, 160)
    CAT_OUTLINE = (120, 100, 80)
    CAT_EAR_INNER = (255, 180, 180)
    WHITE = (255, 255, 255)
    DARK = (60, 40, 30)
    PINK = (255, 150, 150)
    WHISKER = (100, 80, 60)
    PAW_FUR = (180, 160, 140)
    TAIL = (120, 100, 80)
    
    # Body
    draw_ellipse(cx, cy + 20*s, 40*s, 40*s, CAT_FUR, CAT_OUTLINE, 2*s)
    # Head
    draw_ellipse(cx, cy - 40*s, 35*s, 30*s, CAT_FUR, CAT_OUTLINE, 2*s)
    # Ears
    draw_polygon([(cx - 30*s, cy - 55*s), (cx - 15*s, cy - 85*s), (cx, cy - 55*s)], CAT_FUR, CAT_OUTLINE, 2*s)
    draw_polygon([(cx + 30*s, cy - 55*s), (cx + 15*s, cy - 85*s), (cx, cy - 55*s)], CAT_FUR, CAT_OUTLINE, 2*s)
    # Inner ears
    draw_polygon([(cx - 25*s, cy - 55*s), (cx - 15*s, cy - 78*s), (cx - 5*s, cy - 55*s)], CAT_EAR_INNER)
    draw_polygon([(cx + 25*s, cy - 55*s), (cx + 15*s, cy - 78*s), (cx + 5*s, cy - 55*s)], CAT_EAR_INNER)
    # Eyes
    draw_ellipse(cx - 15*s, cy - 43*s, 7*s, 7*s, WHITE, DARK, 2*s)
    draw_ellipse(cx + 15*s, cy - 43*s, 7*s, 7*s, WHITE, DARK, 2*s)
    # Pupils
    draw_ellipse(cx - 15*s, cy - 43*s, 3*s, 3*s, DARK)
    draw_ellipse(cx + 15*s, cy - 43*s, 3*s, 3*s, DARK)
    # Eye highlights
    draw_ellipse(cx - 15*s, cy - 44*s, 1*s, 1*s, WHITE)
    draw_ellipse(cx + 15*s, cy - 44*s, 1*s, 1*s, WHITE)
    # Nose
    draw_ellipse(cx, cy - 29*s, 4*s, 3*s, PINK)
    # Mouth
    for i in range(-10*s, 10*s + 1):
        y_offset = int(5*s * math.sqrt(max(0, 1 - (i / (10*s))**2)))
        set_pixel(cx + i, cy - 23*s + y_offset, DARK)
    # Whiskers
    for i, dy in enumerate([-2, 0, 2]):
        for t in range(15*s):
            x = cx + 20*s + t
            y = cy - 28*s + dy * 2*s + t * dy // (10*s)
            set_pixel(x, y, WHISKER)
            x = cx - 20*s - t
            set_pixel(x, y, WHISKER)
    # Front paws (folded)
    draw_ellipse(cx - 15*s, cy + 30*s, 10*s, 10*s, PAW_FUR, CAT_OUTLINE, 2*s)
    draw_ellipse(cx + 15*s, cy + 30*s, 10*s, 10*s, PAW_FUR, CAT_OUTLINE, 2*s)
    # Back paws
    draw_ellipse(cx - 20*s, cy + 52*s, 10*s, 7*s, PAW_FUR, CAT_OUTLINE, 2*s)
    draw_ellipse(cx + 20*s, cy + 52*s, 10*s, 7*s, PAW_FUR, CAT_OUTLINE, 2*s)
    # Tail
    for t in range(30*s):
        angle = -math.pi/2 + t / (30*s) * math.pi
        x = cx + 35*s + int(20*s * math.cos(angle))
        y = cy + 30*s + int(20*s * math.sin(angle))
        for dx in range(-2*s, 2*s + 1):
            for dy in range(-2*s, 2*s + 1):
                set_pixel(x + dx, y + dy, TAIL)

def draw_cookie_jar_mess(pixels, width, height, cx, cy, scale=1.0):
    """Draw a tipped cookie jar with scattered cookies."""
    s = int(scale)
    
    def set_pixel(x, y, color):
        if 0 <= x < width and 0 <= y < height:
            pixels[y * width + x] = color
    
    def draw_ellipse(px, py, rx, ry, color, outline=None, outline_width=1):
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                if (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry) <= 1:
                    set_pixel(px + dx, py + dy, color)
        if outline:
            for dy in range(-ry - outline_width, ry + outline_width + 1):
                for dx in range(-rx - outline_width, rx + outline_width + 1):
                    dist = (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry)
                    if 1 < dist <= (1 + outline_width / max(rx, ry)) ** 2:
                        set_pixel(px + dx, py + dy, outline)
    
    # Colors
    JAR_BODY = (220, 220, 200)
    JAR_OUTLINE = (100, 100, 80)
    JAR_LID = (180, 180, 160)
    COOKIE = (180, 140, 90)
    COOKIE_OUTLINE = (120, 90, 50)
    CHOCOLATE = (60, 40, 20)
    CRUMB = (180, 140, 90)
    
    # Tipped jar (on its side)
    jar_left = cx - 150*s
    jar_top = cy + 20*s
    jar_right = cx - 50*s
    jar_bottom = cy + 120*s
    jar_cx = (jar_left + jar_right) // 2
    jar_cy = (jar_top + jar_bottom) // 2
    jar_rx = (jar_right - jar_left) // 2
    jar_ry = (jar_bottom - jar_top) // 2
    
    # Jar body
    draw_ellipse(jar_cx, jar_cy, jar_rx, jar_ry, JAR_BODY, JAR_OUTLINE, 2*s)
    # Jar lid
    draw_ellipse(jar_cx, jar_top - 5*s, jar_rx, 5*s, JAR_LID, JAR_OUTLINE, 2*s)
    
    # Cookies scattered
    cookie_positions = [
        (cx - 180*s, cy + 50*s),
        (cx - 160*s, cy + 80*s),
        (cx - 130*s, cy + 40*s),
        (cx - 110*s, cy + 90*s),
        (cx - 90*s, cy + 60*s),
    ]
    for cpx, cpy in cookie_positions:
        draw_ellipse(cpx, cpy, 12*s, 12*s, COOKIE, COOKIE_OUTLINE, 2*s)
        # Chocolate chips
        for chip_dx, chip_dy in [(-5*s, -3*s), (3*s, 2*s), (-2*s, 6*s), (6*s, -4*s)]:
            draw_ellipse(cpx + chip_dx, cpy + chip_dy, 3*s, 3*s, CHOCOLATE)
    
    # Crumbs trail
    for crumb_x, crumb_y in [(cx - 190*s, cy + 55*s), (cx - 170*s, cy + 60*s), (cx - 150*s, cy + 50*s)]:
        draw_ellipse(crumb_x, crumb_y, 3*s, 3*s, CRUMB)

def draw_crumb_on_whisker(pixels, width, height, cx, cy, scale=1.0):
    """Draw the incriminating crumb on cat's whisker."""
    s = int(scale)
    CRUMB = (180, 140, 90)
    CRUMB_OUTLINE = (120, 90, 50)
    
    def set_pixel(x, y, color):
        if 0 <= x < width and 0 <= y < height:
            pixels[y * width + x] = color
    
    def draw_ellipse(px, py, rx, ry, color, outline=None, outline_width=1):
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                if (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry) <= 1:
                    set_pixel(px + dx, py + dy, color)
        if outline:
            for dy in range(-ry - outline_width, ry + outline_width + 1):
                for dx in range(-rx - outline_width, rx + outline_width + 1):
                    dist = (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry)
                    if 1 < dist <= (1 + outline_width / max(rx, ry)) ** 2:
                        set_pixel(px + dx, py + dy, outline)
    
    crumb_x = cx + 28*s
    crumb_y = cy - 28*s
    draw_ellipse(crumb_x, crumb_y, 4*s, 4*s, CRUMB, CRUMB_OUTLINE, 1*s)

def main():
    # Canvas size (max 1024x1024)
    WIDTH = 800
    HEIGHT = 600
    
    # Background color
    BG_COLOR = (245, 240, 230)
    pixels = [BG_COLOR] * (WIDTH * HEIGHT)
    
    # Cat position (left side)
    cat_x = 200
    cat_y = 300
    
    # Cookie jar mess position (right side)
    jar_x = 550
    jar_y = 300
    
    # Draw background elements first
    draw_cookie_jar_mess(pixels, WIDTH, HEIGHT, jar_x, jar_y, scale=1.0)
    
    # Draw cat
    draw_cat_innocent(pixels, WIDTH, HEIGHT, cat_x, cat_y, scale=1.0)
    
    # Draw incriminating crumb on whisker (the visual clue)
    draw_crumb_on_whisker(pixels, WIDTH, HEIGHT, cat_x, cat_y, scale=1.0)
    
    # Ensure output directory exists
    os.makedirs('/output', exist_ok=True)
    
    # Save as PNG
    output_path = '/output/entry.png'
    write_png(output_path, WIDTH, HEIGHT, pixels)
    
    # Verify size constraints
    file_size = os.path.getsize(output_path)
    if file_size > 1048576:
        print(f"WARNING: File size {file_size} exceeds 1 MiB limit", file=sys.stderr)
        sys.exit(1)
    
    if WIDTH > 1024 or HEIGHT > 1024:
        print(f"WARNING: Dimensions {WIDTH}x{HEIGHT} exceed 1024x1024 limit", file=sys.stderr)
        sys.exit(1)
    
    print(f"Generated {output_path}: {WIDTH}x{HEIGHT}, {file_size} bytes")
    sys.exit(0)

if __name__ == '__main__':
    main()