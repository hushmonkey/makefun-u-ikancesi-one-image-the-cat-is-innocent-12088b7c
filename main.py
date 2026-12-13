#!/usr/bin/env python3
"""
One Image: The Cat Is Innocent
Generates a funny cat image with innocent pose beside evidence of mischief.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

def draw_cat_innocent(draw, x, y, scale=1.0):
    """Draw a cat sitting innocently with paws folded."""
    s = int(scale)
    # Body (oval)
    draw.ellipse([x-40*s, y-20*s, x+40*s, y+60*s], fill=(200, 180, 160), outline=(120, 100, 80), width=2*s)
    # Head
    draw.ellipse([x-35*s, y-70*s, x+35*s, y-10*s], fill=(200, 180, 160), outline=(120, 100, 80), width=2*s)
    # Ears (triangles)
    draw.polygon([(x-30*s, y-55*s), (x-15*s, y-85*s), (x, y-55*s)], fill=(200, 180, 160), outline=(120, 100, 80), width=2*s)
    draw.polygon([(x+30*s, y-55*s), (x+15*s, y-85*s), (x, y-55*s)], fill=(200, 180, 160), outline=(120, 100, 80), width=2*s)
    # Inner ears
    draw.polygon([(x-25*s, y-55*s), (x-15*s, y-78*s), (x-5*s, y-55*s)], fill=(255, 180, 180))
    draw.polygon([(x+25*s, y-55*s), (x+15*s, y-78*s), (x+5*s, y-55*s)], fill=(255, 180, 180))
    # Eyes (wide innocent)
    draw.ellipse([x-22*s, y-50*s, x-8*s, y-36*s], fill=(255, 255, 255), outline=(60, 40, 30), width=2*s)
    draw.ellipse([x+8*s, y-50*s, x+22*s, y-36*s], fill=(255, 255, 255), outline=(60, 40, 30), width=2*s)
    # Pupils (large, innocent)
    draw.ellipse([x-18*s, y-46*s, x-12*s, y-40*s], fill=(60, 40, 30))
    draw.ellipse([x+12*s, y-46*s, x+18*s, y-40*s], fill=(60, 40, 30))
    # Eye highlights
    draw.ellipse([x-16*s, y-45*s, x-14*s, y-43*s], fill=(255, 255, 255))
    draw.ellipse([x+14*s, y-45*s, x+16*s, y-43*s], fill=(255, 255, 255))
    # Nose
    draw.ellipse([x-4*s, y-32*s, x+4*s, y-26*s], fill=(255, 150, 150))
    # Mouth (tiny innocent smile)
    draw.arc([x-10*s, y-28*s, x+10*s, y-18*s], start=0, end=180, fill=(60, 40, 30), width=2*s)
    # Whiskers
    for i, dy in enumerate([-2, 0, 2]):
        draw.line([x+20*s, y-28*s+dy*2*s, x+35*s, y-28*s+dy*3*s], fill=(100, 80, 60), width=1*s)
        draw.line([x-20*s, y-28*s+dy*2*s, x-35*s, y-28*s+dy*3*s], fill=(100, 80, 60), width=1*s)
    # Front paws (folded innocently)
    draw.ellipse([x-25*s, y+20*s, x-5*s, y+40*s], fill=(180, 160, 140), outline=(120, 100, 80), width=2*s)
    draw.ellipse([x+5*s, y+20*s, x+25*s, y+40*s], fill=(180, 160, 140), outline=(120, 100, 80), width=2*s)
    # Back paws
    draw.ellipse([x-30*s, y+45*s, x-10*s, y+60*s], fill=(180, 160, 140), outline=(120, 100, 80), width=2*s)
    draw.ellipse([x+10*s, y+45*s, x+30*s, y+60*s], fill=(180, 160, 140), outline=(120, 100, 80), width=2*s)
    # Tail (curled innocently)
    draw.arc([x+35*s, y+10*s, x+70*s, y+50*s], start=-90, end=90, fill=(120, 100, 80), width=4*s)

def draw_cookie_jar_mess(draw, x, y, scale=1.0):
    """Draw a tipped cookie jar with cookies and a crumb on cat's whisker."""
    s = int(scale)
    # Tipped jar (on its side)
    jar_left = x - 150*s
    jar_top = y + 20*s
    jar_right = x - 50*s
    jar_bottom = y + 120*s
    # Jar body (cylinder on side)
    draw.ellipse([jar_left, jar_top, jar_right, jar_bottom], fill=(220, 220, 200), outline=(100, 100, 80), width=2*s)
    draw.rectangle([jar_left+15*s, jar_top, jar_right-15*s, jar_bottom], fill=(220, 220, 200), outline=(100, 100, 80), width=2*s)
    # Jar lid
    draw.ellipse([jar_left, jar_top-10*s, jar_right, jar_top+10*s], fill=(180, 180, 160), outline=(100, 100, 80), width=2*s)
    # Cookies scattered
    cookie_positions = [
        (x - 180*s, y + 50*s),
        (x - 160*s, y + 80*s),
        (x - 130*s, y + 40*s),
        (x - 110*s, y + 90*s),
        (x - 90*s, y + 60*s),
    ]
    for cx, cy in cookie_positions:
        draw.ellipse([cx-12*s, cy-12*s, cx+12*s, cy+12*s], fill=(180, 140, 90), outline=(120, 90, 50), width=2*s)
        # Chocolate chips
        for chip in [(cx-5*s, cy-3*s), (cx+3*s, cy+2*s), (cx-2*s, cy+6*s), (cx+6*s, cy-4*s)]:
            draw.ellipse([chip[0]-3*s, chip[1]-3*s, chip[0]+3*s, chip[1]+3*s], fill=(60, 40, 20))
    # Crumbs trail
    for crumb in [(x - 190*s, y + 55*s), (x - 170*s, y + 60*s), (x - 150*s, y + 50*s)]:
        draw.ellipse([crumb[0]-3*s, crumb[1]-3*s, crumb[0]+3*s, crumb[1]+3*s], fill=(180, 140, 90))

def draw_crumb_on_whisker(draw, x, y, scale=1.0):
    """Draw the incriminating crumb on cat's whisker."""
    s = int(scale)
    # Crumb on right whisker area
    crumb_x = x + 28*s
    crumb_y = y - 28*s
    draw.ellipse([crumb_x-4*s, crumb_y-4*s, crumb_x+4*s, crumb_y+4*s], fill=(180, 140, 90), outline=(120, 90, 50), width=1*s)

def main():
    # Canvas size (max 1024x1024)
    WIDTH = 800
    HEIGHT = 600
    
    img = Image.new('RGB', (WIDTH, HEIGHT), (245, 240, 230))
    draw = ImageDraw.Draw(img)
    
    # Cat position (left side)
    cat_x = 200
    cat_y = 300
    
    # Cookie jar mess position (right side)
    jar_x = 550
    jar_y = 300
    
    # Draw background elements first
    draw_cookie_jar_mess(draw, jar_x, jar_y, scale=1.0)
    
    # Draw cat
    draw_cat_innocent(draw, cat_x, cat_y, scale=1.0)
    
    # Draw incriminating crumb on whisker (the visual clue)
    draw_crumb_on_whisker(draw, cat_x, cat_y, scale=1.0)
    
    # Ensure output directory exists
    os.makedirs('/output', exist_ok=True)
    
    # Save as PNG
    output_path = '/output/entry.png'
    img.save(output_path, 'PNG', optimize=True)
    
    # Verify size constraints
    file_size = os.path.getsize(output_path)
    if file_size > 1048576:
        print(f"WARNING: File size {file_size} exceeds 1 MiB limit", file=sys.stderr)
        sys.exit(1)
    
    if img.width > 1024 or img.height > 1024:
        print(f"WARNING: Dimensions {img.width}x{img.height} exceed 1024x1024 limit", file=sys.stderr)
        sys.exit(1)
    
    print(f"Generated {output_path}: {img.width}x{img.height}, {file_size} bytes")
    sys.exit(0)

if __name__ == '__main__':
    main()