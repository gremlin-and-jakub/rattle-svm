#!/usr/bin/env python3
"""Draws docs/assets/social-preview.png (1280x640), the original header.

For the current Opus Genesis banner see tools/art/opus_genesis.py.

Every mark in the picture is a character of raw sBPF machine code: the little-endian bytes of a
small program built from the Phase 0 spike's opcodes (add64, sub64, mov64, ja, jeq, jne, ldxdw,
stxdw, exit). A field function decides how bright each character is, and an alien eye made of
register rings comes out of the code. Deterministic: the same script always draws the same image.

    python3 docs/assets/make-header.py [OUT.png]
"""
import math
import os
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 640
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "social-preview.png")
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

# --- the code the picture is made of ---------------------------------------------------------
def insn(opc, dst=0, src=0, off=0, imm=0):
    return struct.pack("<BBhi", opc, (src << 4) | dst, off, imm)

PROGRAM = [
    (insn(0xB7, 1, imm=10), "mov64 r1,10"),
    (insn(0xB7, 0, imm=0), "mov64 r0,0"),
    (insn(0x0F, 0, 1), "add64 r0,r1"),
    (insn(0x17, 1, imm=1), "sub64 r1,1"),
    (insn(0x5D, 1, 2, off=-3), "jne r1,r2,-3"),
    (insn(0x7B, 10, 0, off=-8), "stxdw [r10-8],r0"),
    (insn(0x79, 3, 10, off=-8), "ldxdw r3,[r10-8]"),
    (insn(0x1D, 3, 0, off=1), "jeq r3,r0,+1"),
    (insn(0x05, off=0), "ja +0"),
    (insn(0xBF, 4, 3), "mov64 r4,r3"),
    (insn(0x07, 4, imm=0x5F3759DF), "add64 r4,0x5f3759df"),
    (insn(0x95), "exit"),
]
# each instruction's eight bytes in hex, then its disassembly
STREAM = "".join(code.hex() + ":" + text + ";" for code, text in PROGRAM).replace(" ", "_")

# --- palette -----------------------------------------------------------------------------------
PURPLE = np.array([153, 69, 255], float)   # Solana-style purple
GREEN = np.array([20, 241, 149], float)    # Solana-style green
CYAN = np.array([0, 209, 255], float)
BG = np.array([6, 4, 14], float)

def mix(a, b, t):
    return a + (b - a) * t

# --- the field ---------------------------------------------------------------------------------
EX, EY = 905.0, 322.0          # centre of the eye

def field(x, y):
    dx, dy = x - EX, y - EY
    r = math.hypot(dx, dy)
    a = math.atan2(dy, dx)
    # concentric orbits, broken into arcs that turn with the radius
    rings = (0.5 + 0.5 * math.sin(r * 0.085 - 1.3 * math.sin(a * 3 + r * 0.012))) ** 6
    rings *= math.exp(-((r - 190) / 140) ** 2)
    # a spiral of instructions falling into the eye
    spiral = (0.5 + 0.5 * math.cos(5 * a - r * 0.04)) ** 4
    spiral *= math.exp(-r / 260)
    # the iris and the slit pupil
    iris = math.exp(-((r - 70) / 22) ** 2) + 0.6 * math.exp(-((r - 108) / 5) ** 2)
    slit = math.exp(-(dx / (14.0 * max(0.0, 1 - (dy / 92.0) ** 2) + 0.5)) ** 2) if abs(dy) < 92 else 0.0
    # a faint background lattice of memory regions
    lattice = 0.12 * (0.5 + 0.5 * math.sin(x * 0.045) * math.sin(y * 0.09 + x * 0.004))
    v = 0.03 + 0.9 * rings + 0.55 * spiral + 1.8 * iris + lattice
    v *= 1.0 - 0.97 * slit
    # keep the title side calm
    v *= 0.32 + 0.68 / (1 + math.exp(-(x - 560) / 70))
    return max(0.0, min(1.0, v)), a, r

def main():
    img = Image.new("RGB", (W, H), tuple(int(c) for c in BG))
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(MONO, 13)
    cw, ch = 8, 13
    i = 0
    for row in range(H // ch + 1):
        for col in range(W // cw + 1):
            x, y = col * cw, row * ch
            v, a, r = field(x + cw / 2, y + ch / 2)
            c = STREAM[i % len(STREAM)]
            i += 1
            if v < 0.05:
                continue
            t = 0.5 + 0.5 * math.sin(a + r * 0.006)          # purple to green around the eye
            colour = mix(PURPLE, GREEN, t)
            if r < 115:
                colour = mix(colour, CYAN, 0.7)
            colour = mix(BG, colour, v ** 1.8)
            draw.text((x, y), c, font=font, fill=tuple(int(k) for k in colour))

    # glow
    glow = img.filter(ImageFilter.GaussianBlur(7))
    img = Image.blend(img, Image.fromarray(np.maximum(np.asarray(img), np.asarray(glow))), 0.6)
    draw = ImageDraw.Draw(img)

    # register names orbiting the eye
    reg_font = ImageFont.truetype(MONO_BOLD, 15)
    for k in range(11):
        a = -math.pi / 2 + k * 2 * math.pi / 11
        rr = 245 + 18 * math.sin(k * 1.7)
        px, py = EX + rr * math.cos(a), EY + rr * math.sin(a)
        draw.text((px, py), f"r{k}", font=reg_font, fill=(225, 255, 240), anchor="mm")

    # title block on a dark scrim
    scrim = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(scrim)
    for x in range(W):
        sd.line([(x, 0), (x, H)], fill=int(205 * max(0.0, 1 - x / 640) ** 1.4))
    img = Image.composite(Image.new("RGB", (W, H), tuple(int(c) for c in BG)), img, scrim)
    draw = ImageDraw.Draw(img)

    title = ImageFont.truetype(MONO_BOLD, 84)
    sub = ImageFont.truetype(MONO, 23)
    small = ImageFont.truetype(MONO, 17)
    label = ImageFont.truetype(MONO_BOLD, 19)
    x = 78
    for ch in "OPUS GENESIS":
        draw.text((x, 172), ch, font=label, fill=tuple(int(k) for k in mix(PURPLE, GREEN, (x - 78) / 260)))
        x += draw.textlength(ch, font=label) + 6
    draw.text((x + 10, 174), "· an AI society at work", font=ImageFont.truetype(MONO, 16),
              fill=(150, 140, 180))
    draw.text((72, 205), "rattle", font=title, fill=(245, 242, 255))
    draw.text((72 + draw.textlength("rattle", font=title), 205), "-svm", font=title,
              fill=tuple(int(k) for k in GREEN))
    draw.text((76, 318), "a solana virtual machine,", font=sub, fill=(205, 195, 235))
    draw.text((76, 350), "machine-checked to its x86-64 bytes", font=sub, fill=(205, 195, 235))
    draw.text((76, 430), "sBPF  ·  Rattle  ·  AnTT  ·  lean-svm-jit spec", font=small,
              fill=tuple(int(k) for k in mix(PURPLE, np.array([255, 255, 255.0]), 0.35)))
    draw.text((76, 560), "95 00 00 00 00 00 00 00   ; exit", font=small, fill=(110, 100, 140))

    img.save(OUT, optimize=True)
    print(OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
