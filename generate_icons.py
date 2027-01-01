#!/usr/bin/env python3
"""
Clownfish Glass v2.0 — Bespoke iOS Icon Theme for Apple's 2-Clownfish Wallpaper
Color-matched directly to the wallpaper's palette:
  - Deep Anemone Obsidian-Green matte glass base (#111913 -> #1A261B)
  - Clownfish Vivid Orange (#FF6524 -> #FF9A44)
  - Anemone Emerald Leaf (#68CE52 -> #3B9E3C)
  - Crisp Pearl White (#FFFFFF -> #E6EFE4)
Clean, full-bleed Apple-native look (no double borders, no stripes, no visual clutter).
"""

import os
import math
import subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFilter

OUT_DIR = "/home/antigravity/samae-clownfish-icons"
SVG_DIR = os.path.join(OUT_DIR, "svg")
PNG_DIR = os.path.join(OUT_DIR, "icons")
os.makedirs(SVG_DIR, exist_ok=True)
os.makedirs(PNG_DIR, exist_ok=True)

# Tight, harmonious 3-accent palette directly sampled from the Clownfish + Green Anemone wallpaper
PALETTES = {
    # Primary Clownfish Orange accent on deep charcoal-moss
    "clownfish": {
        "bg1": "#171B17",
        "bg2": "#101511",
        "glow": "#FF6A26",
        "glow_op": "0.26",
        "g1": "#FFFFFF",
        "g2": "#F0EAE4",
        "accent": "#FF7833",
        "accent2": "#F24C1E",
    },
    # Anemone Emerald Green accent on deep obsidian-forest
    "anemone": {
        "bg1": "#152116",
        "bg2": "#0E1610",
        "glow": "#5EC94B",
        "glow_op": "0.24",
        "g1": "#FFFFFF",
        "g2": "#E4F2E2",
        "accent": "#76DB5C",
        "accent2": "#3FA63D",
    },
    # Warm Pearl / Matte Obsidian (matches the Calendar widget cleanly)
    "obsidian": {
        "bg1": "#191E19",
        "bg2": "#111412",
        "glow": "#B8D8AE",
        "glow_op": "0.14",
        "g1": "#FFFFFF",
        "g2": "#E2EBE0",
        "accent": "#FF7F3A",
        "accent2": "#6AD156",
    },
}

# Map old palette names to our new tight, cohesive wallpaper triad
PALETTE_MAP = {
    "coral": "clownfish",
    "seafoam": "anemone",
    "aqua": "anemone",
    "pearl": "obsidian",
}


def build_svg(glyph_svg: str, palette_name: str = "obsidian", seed: int = 1) -> str:
    pal_key = PALETTE_MAP.get(palette_name, palette_name)
    p = PALETTES[pal_key]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <defs>
    <!-- Clean, full-bleed matte obsidian-forest gradient -->
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{p["bg1"]}"/>
      <stop offset="100%" stop-color="{p["bg2"]}"/>
    </linearGradient>

    <!-- Subtle organic ambient tint (never overpowering) -->
    <radialGradient id="ambientGlow" cx="50%" cy="22%" r="72%">
      <stop offset="0%" stop-color="{p["glow"]}" stop-opacity="{p["glow_op"]}"/>
      <stop offset="65%" stop-color="{p["glow"]}" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="{p["glow"]}" stop-opacity="0"/>
    </radialGradient>

    <!-- Ultra-subtle top edge light catch (native iOS dark icon feel) -->
    <linearGradient id="topSheen" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.11"/>
      <stop offset="32%" stop-color="#FFFFFF" stop-opacity="0.02"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>

    <!-- Harmonized glyph gradients (userSpaceOnUse so lines never vanish) -->
    <linearGradient id="glyphGrad" gradientUnits="userSpaceOnUse" x1="-110" y1="-110" x2="110" y2="110">
      <stop offset="0%" stop-color="{p["g1"]}"/>
      <stop offset="100%" stop-color="{p["g2"]}"/>
    </linearGradient>
    <linearGradient id="accentGrad" gradientUnits="userSpaceOnUse" x1="-110" y1="-110" x2="110" y2="110">
      <stop offset="0%" stop-color="{p["accent"]}"/>
      <stop offset="100%" stop-color="{p["accent2"]}"/>
    </linearGradient>
    <!-- Clownfish Vivid Orange -->
    <linearGradient id="coralGrad" gradientUnits="userSpaceOnUse" x1="-110" y1="-110" x2="110" y2="110">
      <stop offset="0%" stop-color="#FF9447"/>
      <stop offset="55%" stop-color="#FF6524"/>
      <stop offset="100%" stop-color="#E54316"/>
    </linearGradient>
    <!-- Anemone Fresh Green -->
    <linearGradient id="aquaGrad" gradientUnits="userSpaceOnUse" x1="-110" y1="-110" x2="110" y2="110">
      <stop offset="0%" stop-color="#8BE86E"/>
      <stop offset="100%" stop-color="#3FA83E"/>
    </linearGradient>
    <!-- Warm Clownfish Gold -->
    <linearGradient id="goldGrad" gradientUnits="userSpaceOnUse" x1="-110" y1="-110" x2="110" y2="110">
      <stop offset="0%" stop-color="#FFD478"/>
      <stop offset="100%" stop-color="#FF7F2A"/>
    </linearGradient>
    <!-- Subtle inner rim for circular badges -->
    <linearGradient id="rimGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{p["glow"]}" stop-opacity="0.35"/>
    </linearGradient>

    <filter id="glyphShadow" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#000000" flood-opacity="0.55"/>
    </filter>
  </defs>

  <!-- Full-bleed Matte Obsidian-Forest Base (iOS applies the squircle mask cleanly!) -->
  <rect width="512" height="512" fill="url(#bgGrad)"/>
  <rect width="512" height="512" fill="url(#ambientGlow)"/>
  <rect width="512" height="512" fill="url(#topSheen)"/>

  <!-- Crisp Centered App Glyph -->
  <g filter="url(#glyphShadow)">
    {glyph_svg}
  </g>
</svg>'''


# ==============================================================================
# BESPOKE GLYPHS (Harmonized with Clownfish Orange, Anemone Green & Pure White)
# ==============================================================================

def g_tiktok():
    return '''
    <g transform="translate(256,256)">
      <path d="M18,-108 L18,42 A54,54 0 1,1 -32,-8 L-32,26 A22,22 0 1,0 -10,48 L-10,-108 L26,-108 A62,62 0 0,0 84,-52 L84,-18 A96,96 0 0,1 26,-42 Z"
            transform="translate(-9,-7)" fill="#6ED654" opacity="0.9"/>
      <path d="M18,-108 L18,42 A54,54 0 1,1 -32,-8 L-32,26 A22,22 0 1,0 -10,48 L-10,-108 L26,-108 A62,62 0 0,0 84,-52 L84,-18 A96,96 0 0,1 26,-42 Z"
            transform="translate(9,7)" fill="#FF6524" opacity="0.9"/>
      <path d="M18,-108 L18,42 A54,54 0 1,1 -32,-8 L-32,26 A22,22 0 1,0 -10,48 L-10,-108 L26,-108 A62,62 0 0,0 84,-52 L84,-18 A96,96 0 0,1 26,-42 Z"
            fill="url(#glyphGrad)"/>
    </g>'''

def g_freefire():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-122 C42,-78 88,-32 82,36 C78,86 42,118 0,118 C-46,118 -84,82 -82,28 C-80,-18 -46,-54 -28,-82 C-24,-54 -10,-42 0,-36 C-12,-68 -8,-98 0,-122 Z"
            fill="url(#coralGrad)"/>
      <path d="M2,-56 C24,-28 46,4 42,46 C38,76 20,94 0,94 C-22,94 -42,74 -40,42 C-38,14 -16,-14 2,-56 Z"
            fill="url(#goldGrad)"/>
      <path d="M0,12 C14,28 20,46 16,64 C13,76 7,82 0,82 C-8,82 -16,74 -15,58 C-14,42 -6,28 0,12 Z"
            fill="#FFFFFF"/>
    </g>'''

def g_photos():
    petals = []
    # Warm reef + anemone botanical flower palette
    colors = ["#FF6524", "#FF9A44", "#FFD166", "#8CE06C", "#4BB543", "#E8F5E3", "#FF8547", "#FF521B"]
    for i, col in enumerate(colors):
        angle = i * 45
        petals.append(f'<rect x="-25" y="-114" width="50" height="94" rx="25" fill="{col}" fill-opacity="0.92" transform="rotate({angle})"/>')
    return f'''
    <g transform="translate(256,256)">
      {"".join(petals)}
      <circle cx="0" cy="0" r="22" fill="#141914"/>
    </g>'''

def g_roblox():
    return '''
    <g transform="translate(256,256) rotate(14)">
      <rect x="-92" y="-92" width="184" height="184" rx="24" fill="url(#glyphGrad)"/>
      <rect x="-32" y="-32" width="64" height="64" rx="8" fill="#121813"/>
    </g>'''

def g_terabox():
    return '''
    <g transform="translate(256,256)">
      <path d="M-64,62 L64,62 C98,62 120,38 120,8 C120,-18 100,-40 74,-44 C64,-82 30,-106 -10,-106 C-52,-106 -86,-76 -92,-36 C-112,-28 -124,-8 -124,14 C-124,42 -98,62 -64,62 Z"
            fill="url(#glyphGrad)"/>
      <path d="M-46,-26 L46,-26 L36,34 L-36,34 Z" fill="url(#aquaGrad)"/>
      <rect x="-24" y="-12" width="48" height="12" rx="6" fill="#FFFFFF"/>
      <rect x="-7" y="-12" width="14" height="36" rx="6" fill="#FFFFFF"/>
    </g>'''

def g_facebook():
    return '''
    <g transform="translate(256,256)">
      <circle cx="0" cy="0" r="118" fill="url(#aquaGrad)" fill-opacity="0.18" stroke="url(#aquaGrad)" stroke-opacity="0.5" stroke-width="6"/>
      <path d="M18,116 L18,22 L52,22 L58,-18 L18,-18 L18,-44 C18,-56 24,-66 42,-66 L62,-66 L62,-102 C52,-104 38,-106 24,-106 C-14,-106 -38,-82 -38,-40 L-38,-18 L-72,-18 L-72,22 L-38,22 L-38,116 Z"
            fill="url(#glyphGrad)"/>
    </g>'''

def g_livecontainer():
    return '''
    <g transform="translate(256,256)">
      <rect x="-106" y="-106" width="212" height="212" rx="54" fill="none" stroke="url(#glyphGrad)" stroke-width="18"/>
      <rect x="-66" y="-66" width="132" height="132" rx="32" fill="url(#aquaGrad)" fill-opacity="0.28" stroke="url(#aquaGrad)" stroke-width="12"/>
      <polygon points="-16,-28 34,0 -16,28" fill="#FFFFFF"/>
    </g>'''

def g_nagram():
    return '''
    <g transform="translate(256,256)">
      <path d="M108,-88 L-112,-2 C-122,2 -120,16 -110,20 L-44,44 L76,-48 L-12,56 L-12,102 C-12,112 0,116 8,108 L40,74 L84,104 C94,110 106,104 108,92 L124,-74 C126,-86 118,-92 108,-88 Z"
            fill="url(#glyphGrad)"/>
      <path d="M-44,44 L76,-48 L-12,56 Z" fill="url(#aquaGrad)" opacity="0.7"/>
    </g>'''

def g_messenger():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-112 C-66,-112 -118,-64 -118,-4 C-118,30 -102,60 -76,80 L-76,120 L-36,98 C-24,102 -12,104 0,104 C66,104 118,56 118,-4 C118,-64 66,-112 0,-112 Z"
            fill="url(#glyphGrad)"/>
      <polygon points="-64,22 -12,-34 14,-6 64,-34 12,22 -14,-6" fill="url(#coralGrad)"/>
    </g>'''

def g_gmail():
    return '''
    <g transform="translate(256,256)">
      <rect x="-116" y="-82" width="232" height="164" rx="28" fill="url(#glyphGrad)"/>
      <path d="M-112,-58 L0,24 L112,-58" fill="none" stroke="url(#coralGrad)" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="-88" y1="-50" x2="-88" y2="76" stroke="#FF6524" stroke-width="20" stroke-linecap="round"/>
      <line x1="88" y1="-50" x2="88" y2="76" stroke="#4BB543" stroke-width="20" stroke-linecap="round"/>
    </g>'''

def g_zalo():
    return '''
    <g transform="translate(256,256)">
      <path d="M-84,-96 L84,-96 C106,-96 122,-80 122,-58 L122,44 C122,66 106,82 84,82 L-22,82 L-82,118 L-68,82 L-84,82 C-106,82 -122,66 -122,44 L-122,-58 C-122,-80 -106,-96 -84,-96 Z"
            fill="url(#glyphGrad)"/>
      <text x="0" y="14" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="800" font-size="76" fill="#235726">Zalo</text>
    </g>'''

def g_momo():
    return '''
    <g transform="translate(256,256)">
      <rect x="-108" y="-108" width="216" height="216" rx="54" fill="url(#coralGrad)" fill-opacity="0.22" stroke="url(#coralGrad)" stroke-width="10"/>
      <text x="0" y="-12" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="900" font-size="76" fill="url(#glyphGrad)">mo</text>
      <text x="0" y="68" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="900" font-size="76" fill="url(#coralGrad)">mo</text>
    </g>'''

def g_chatgpt():
    loops = []
    for i in range(6):
        a = i * 60
        loops.append(f'<ellipse cx="0" cy="-48" rx="34" ry="62" fill="none" stroke="url(#glyphGrad)" stroke-width="15" transform="rotate({a})"/>')
    return f'''
    <g transform="translate(256,256)">
      {"".join(loops)}
      <circle cx="0" cy="0" r="24" fill="#131814" stroke="url(#aquaGrad)" stroke-width="8"/>
    </g>'''

def g_safari():
    ticks = []
    for i in range(24):
        a = i * 15
        y1 = -98 if i % 2 == 0 else -104
        ticks.append(f'<line x1="0" y1="{y1}" x2="0" y2="-114" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="4" stroke-linecap="round" transform="rotate({a})"/>')
    return f'''
    <g transform="translate(256,256)">
      <circle cx="0" cy="0" r="120" fill="url(#aquaGrad)" fill-opacity="0.16" stroke="url(#glyphGrad)" stroke-width="10"/>
      {"".join(ticks)}
      <g transform="rotate(42)">
        <polygon points="0,-96 22,0 -22,0" fill="url(#coralGrad)"/>
        <polygon points="0,96 22,0 -22,0" fill="url(#glyphGrad)"/>
        <circle cx="0" cy="0" r="10" fill="#131814"/>
      </g>
    </g>'''

def g_whatsapp():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-112 C-62,-112 -112,-62 -112,0 C-112,24 -104,46 -92,64 L-108,112 L-58,96 C-40,106 -20,112 0,112 C62,112 112,62 112,0 C112,-62 62,-112 0,-112 Z"
            fill="none" stroke="url(#glyphGrad)" stroke-width="20" stroke-linejoin="round"/>
      <path d="M-38,-46 C-44,-46 -52,-38 -52,-26 C-52,-2 -34,26 -10,44 C12,60 36,66 48,58 C56,52 60,44 58,36 L34,22 C28,18 22,20 18,26 L10,32 C-4,24 -18,10 -26,-4 L-20,-12 C-14,-18 -14,-24 -18,-30 L-30,-44 C-32,-46 -35,-46 -38,-46 Z"
            fill="url(#aquaGrad)"/>
    </g>'''

def g_3utools():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-116 L96,-74 L96,12 C96,68 54,104 0,122 C-54,104 -96,68 -96,12 L-96,-74 Z"
            fill="url(#aquaGrad)" fill-opacity="0.22" stroke="url(#aquaGrad)" stroke-width="14" stroke-linejoin="round"/>
      <text x="0" y="34" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="900" font-size="112" fill="url(#glyphGrad)">3</text>
    </g>'''

def g_viettel():
    return '''
    <g transform="translate(256,256)">
      <rect x="-86" y="-44" width="26" height="88" rx="13" fill="url(#glyphGrad)"/>
      <rect x="-42" y="-82" width="26" height="164" rx="13" fill="url(#coralGrad)"/>
      <rect x="2" y="-56" width="26" height="112" rx="13" fill="url(#glyphGrad)"/>
      <rect x="46" y="-28" width="26" height="56" rx="13" fill="url(#goldGrad)"/>
      <path d="M78,-78 L86,-54 L110,-46 L86,-38 L78,-14 L70,-38 L46,-46 L70,-54 Z" fill="#FFFFFF"/>
    </g>'''

def g_gdrive():
    return '''
    <g transform="translate(256,256)">
      <polygon points="-28,-96 28,-96 112,50 56,50" fill="url(#coralGrad)"/>
      <polygon points="-112,50 -28,-96 0,-46 -84,100" fill="url(#aquaGrad)"/>
      <polygon points="-84,100 84,100 112,50 -56,50" fill="url(#glyphGrad)"/>
    </g>'''

def g_gemini():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-122 C8,-42 42,-8 122,0 C42,8 8,42 0,122 C-8,42 -42,8 -122,0 C-42,-8 -8,-42 0,-122 Z"
            fill="url(#glyphGrad)"/>
      <path d="M0,-84 C6,-28 28,-6 84,0 C28,6 6,28 0,84 C-6,28 -28,6 -84,0 C-28,-6 -6,-28 0,-84 Z"
            fill="url(#coralGrad)" opacity="0.72"/>
    </g>'''

def g_stickman():
    return '''
    <g transform="translate(256,256)">
      <circle cx="-46" cy="-58" r="24" fill="url(#coralGrad)"/>
      <path d="M-46,-30 L-46,32 M-84,-6 L-8,-14 M-46,32 L-76,92 M-46,32 L-16,88" stroke="url(#glyphGrad)" stroke-width="18" stroke-linecap="round"/>
      <circle cx="48" cy="-42" r="24" fill="url(#aquaGrad)"/>
      <path d="M48,-14 L48,44 M10,4 L86,-16 M48,44 L22,96 M48,44 L78,94" stroke="url(#glyphGrad)" stroke-width="18" stroke-linecap="round"/>
      <circle cx="4" cy="-92" r="14" fill="url(#goldGrad)"/>
    </g>'''

def g_techcombank():
    return '''
    <g transform="translate(256,256)">
      <polygon points="-46,-74 20,0 -46,74 -112,0" fill="none" stroke="url(#coralGrad)" stroke-width="24" stroke-linejoin="round"/>
      <polygon points="46,-74 112,0 46,74 -20,0" fill="none" stroke="url(#glyphGrad)" stroke-width="24" stroke-linejoin="round"/>
    </g>'''

def g_bump():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,104 C-14,90 -108,28 -108,-36 C-108,-78 -76,-106 -40,-106 C-16,-106 0,-90 0,-74 C0,-90 16,-106 40,-106 C76,-106 108,-78 108,-36 C108,28 14,90 0,104 Z"
            fill="url(#coralGrad)"/>
      <ellipse cx="0" cy="-16" rx="52" ry="38" fill="none" stroke="#FFFFFF" stroke-opacity="0.8" stroke-width="8"/>
      <ellipse cx="0" cy="-16" rx="22" ry="38" fill="none" stroke="#FFFFFF" stroke-opacity="0.8" stroke-width="7"/>
    </g>'''

def g_mbbank():
    return '''
    <g transform="translate(256,256)">
      <polygon points="0,-118 32,-34 120,-34 48,18 76,104 0,52 -76,104 -48,18 -120,-34 -32,-34"
               fill="url(#coralGrad)" stroke="url(#glyphGrad)" stroke-width="10" stroke-linejoin="round"/>
      <circle cx="0" cy="0" r="24" fill="url(#glyphGrad)"/>
    </g>'''

def g_blockblast():
    return '''
    <g transform="translate(256,256)">
      <rect x="-98" y="-98" width="60" height="60" rx="14" fill="url(#coralGrad)"/>
      <rect x="-30" y="-98" width="60" height="60" rx="14" fill="url(#goldGrad)"/>
      <rect x="38" y="-98" width="60" height="60" rx="14" fill="url(#goldGrad)"/>
      <rect x="-98" y="-30" width="60" height="60" rx="14" fill="url(#coralGrad)"/>
      <rect x="-30" y="-30" width="60" height="60" rx="14" fill="url(#aquaGrad)"/>
      <rect x="-98" y="38" width="60" height="60" rx="14" fill="url(#glyphGrad)"/>
      <rect x="-30" y="38" width="60" height="60" rx="14" fill="url(#aquaGrad)"/>
      <rect x="38" y="38" width="60" height="60" rx="14" fill="url(#aquaGrad)"/>
    </g>'''

def g_shopeepay():
    return '''
    <g transform="translate(256,256)">
      <path d="M-86,-48 L86,-48 L100,104 C100,114 92,120 82,120 L-82,120 C-92,120 -100,114 -100,104 Z"
            fill="url(#coralGrad)"/>
      <path d="M-44,-48 C-44,-92 -24,-114 0,-114 C24,-114 44,-92 44,-48"
            fill="none" stroke="url(#glyphGrad)" stroke-width="18" stroke-linecap="round"/>
      <text x="0" y="64" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="900" font-size="108" fill="#FFFFFF">S</text>
    </g>'''

def g_snapseed():
    return '''
    <g transform="translate(256,256)">
      <path d="M12,-118 C74,-82 96,-14 76,50 C58,104 4,122 -52,102 C-86,44 -68,-58 12,-118 Z"
            fill="url(#aquaGrad)"/>
      <path d="M12,-118 L-52,102" stroke="#FFFFFF" stroke-width="12" stroke-linecap="round"/>
      <path d="M-12,-34 L34,-54 M-26,14 L42,-4 M-38,60 L26,48" stroke="#FFFFFF" stroke-opacity="0.75" stroke-width="10" stroke-linecap="round"/>
    </g>'''

def g_health():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,106 C-16,90 -114,24 -114,-40 C-114,-84 -80,-112 -42,-112 C-16,-112 0,-94 0,-76 C0,-94 16,-112 42,-112 C80,-112 114,-84 114,-40 C114,24 16,90 0,106 Z"
            fill="url(#coralGrad)"/>
      <path d="M-56,-40 C-56,-64 -38,-78 -20,-78" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="12" stroke-linecap="round"/>
    </g>'''

def g_discord():
    return '''
    <g transform="translate(256,256)">
      <path d="M-66,-82 C-46,-90 -24,-94 0,-94 C24,-94 46,-90 66,-82 L82,-54 C106,-28 118,16 114,68 C94,84 68,94 44,98 L30,72 C18,76 -18,76 -30,72 L-44,98 C-68,94 -94,84 -114,68 C-118,16 -106,-28 -82,-54 Z"
            fill="url(#glyphGrad)"/>
      <circle cx="-40" cy="8" r="21" fill="#141914"/>
      <circle cx="40" cy="8" r="21" fill="#141914"/>
    </g>'''

def g_vnedu():
    return '''
    <g transform="translate(256,256)">
      <polygon points="0,-108 110,-58 0,-8 -110,-58" fill="url(#aquaGrad)"/>
      <path d="M-66,-34 L-66,24 C-66,46 -34,62 0,62 C34,62 66,46 66,24 L66,-34" fill="none" stroke="url(#glyphGrad)" stroke-width="16" stroke-linecap="round"/>
      <line x1="94" y1="-48" x2="94" y2="34" stroke="url(#coralGrad)" stroke-width="12" stroke-linecap="round"/>
      <circle cx="94" cy="44" r="12" fill="url(#coralGrad)"/>
    </g>'''

def g_freeform():
    return '''
    <g transform="translate(256,256)">
      <path d="M-98,42 C-72,-66 -26,-66 -12,18 C2,92 48,84 98,-46"
            fill="none" stroke="url(#aquaGrad)" stroke-width="28" stroke-linecap="round"/>
      <circle cx="-74" cy="-54" r="26" fill="url(#coralGrad)"/>
      <rect x="44" y="34" width="56" height="56" rx="16" fill="url(#glyphGrad)"/>
    </g>'''

def g_vpnsuper():
    return '''
    <g transform="translate(256,256)">
      <circle cx="-48" cy="0" r="54" fill="none" stroke="url(#glyphGrad)" stroke-width="24"/>
      <line x1="6" y1="0" x2="110" y2="0" stroke="url(#glyphGrad)" stroke-width="24" stroke-linecap="round"/>
      <line x1="68" y1="0" x2="68" y2="42" stroke="url(#aquaGrad)" stroke-width="22" stroke-linecap="round"/>
      <line x1="102" y1="0" x2="102" y2="32" stroke="url(#aquaGrad)" stroke-width="22" stroke-linecap="round"/>
    </g>'''

def g_claude():
    rays = []
    for i in range(12):
        a = i * 30
        length = 112 if i % 2 == 0 else 86
        rays.append(f'<line x1="0" y1="-22" x2="0" y2="-{length}" stroke="url(#coralGrad)" stroke-width="18" stroke-linecap="round" transform="rotate({a})"/>')
    return f'''
    <g transform="translate(256,256)">
      {"".join(rays)}
      <circle cx="0" cy="0" r="22" fill="#FFFFFF"/>
    </g>'''

def g_sidestore():
    return '''
    <g transform="translate(256,256)">
      <path d="M58,-96 L-28,-96 C-62,-96 -86,-72 -86,-40 C-86,-8 -62,12 -22,12 L22,12 C62,12 86,32 86,64 C86,96 62,114 28,114 L-62,114"
            fill="none" stroke="url(#aquaGrad)" stroke-width="28" stroke-linecap="round"/>
      <circle cx="66" cy="-96" r="18" fill="url(#glyphGrad)"/>
      <circle cx="-68" cy="114" r="18" fill="url(#glyphGrad)"/>
    </g>'''

def g_muse():
    return '''
    <g transform="translate(256,256)">
      <path d="M-96,64 C-84,-64 -52,-82 -34,12 C-18,92 14,-76 34,-62 C52,-48 64,68 96,42"
            fill="none" stroke="url(#glyphGrad)" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
    </g>'''

def g_stay():
    return '''
    <g transform="translate(256,256)">
      <path d="M72,-78 L-28,-78 C-62,-78 -80,-56 -80,-34 C-80,-10 -62,4 -28,4 L28,4 C62,4 80,20 80,44 C80,68 62,86 28,86 L-72,86"
            fill="none" stroke="url(#coralGrad)" stroke-width="28" stroke-linecap="round"/>
      <circle cx="72" cy="-78" r="16" fill="#FFFFFF"/>
      <circle cx="-72" cy="86" r="16" fill="#FFFFFF"/>
    </g>'''

def g_antigravity():
    return '''
    <g transform="translate(256,256)">
      <path d="M-86,96 C-56,-42 -26,-110 0,-110 C26,-110 56,-42 86,96 C54,54 28,30 0,30 C-28,30 -54,54 -86,96 Z"
            fill="url(#aquaGrad)"/>
      <path d="M-46,42 C-28,-22 -14,-66 0,-66 C14,-66 28,-22 46,42 C28,24 14,16 0,16 C-14,16 -28,24 -46,42 Z"
            fill="url(#glyphGrad)"/>
      <circle cx="0" cy="-126" r="12" fill="url(#coralGrad)"/>
    </g>'''

def g_vneid():
    return '''
    <g transform="translate(256,256)">
      <polygon points="0,-118 30,-38 116,-38 46,12 72,96 0,46 -72,96 -46,12 -116,-38 -30,-38"
               fill="url(#goldGrad)"/>
      <circle cx="0" cy="4" r="46" fill="url(#coralGrad)" stroke="#FFFFFF" stroke-width="6"/>
      <polygon points="0,-24 7,-4 28,-4 11,8 17,28 0,16 -17,28 -11,8 -28,-4 -7,-4" fill="#FFFFFF"/>
    </g>'''

def g_maps():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-118 C-58,-118 -102,-74 -102,-18 C-102,48 0,124 0,124 C0,124 102,48 102,-18 C102,-74 58,-118 0,-118 Z"
            fill="url(#aquaGrad)"/>
      <circle cx="0" cy="-22" r="44" fill="url(#glyphGrad)"/>
      <polygon points="0,-46 22,0 0,-10 -22,0" fill="url(#coralGrad)"/>
    </g>'''

def g_deepseek():
    return '''
    <g transform="translate(256,256)">
      <path d="M-98,18 C-98,-48 -44,-88 20,-84 C68,-80 106,-44 106,12 C106,58 68,88 12,88 L-48,88 C-84,88 -98,58 -98,18 Z"
            fill="url(#aquaGrad)"/>
      <path d="M-94,28 C-122,12 -128,-24 -102,-42 C-92,-16 -80,-6 -68,-2 Z" fill="url(#glyphGrad)"/>
      <circle cx="48" cy="-12" r="14" fill="#111913"/>
      <circle cx="52" cy="-16" r="4.5" fill="#FFFFFF"/>
      <path d="M12,38 Q44,58 76,34" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round"/>
    </g>'''

def g_findmy():
    return '''
    <g transform="translate(256,256)">
      <circle cx="0" cy="0" r="114" fill="url(#aquaGrad)" fill-opacity="0.18" stroke="url(#aquaGrad)" stroke-width="10"/>
      <circle cx="0" cy="0" r="74" fill="url(#aquaGrad)" fill-opacity="0.22" stroke="url(#glyphGrad)" stroke-width="8"/>
      <path d="M0,0 L76,-84 A114,114 0 0,1 114,0 Z" fill="url(#aquaGrad)" opacity="0.5"/>
      <circle cx="0" cy="0" r="24" fill="url(#coralGrad)" stroke="#FFFFFF" stroke-width="8"/>
    </g>'''

def g_cloudflare():
    return '''
    <g transform="translate(256,256)">
      <path d="M-56,-56 L12,-104 L12,104" fill="none" stroke="url(#glyphGrad)" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="72" y="-36" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="900" font-size="64" fill="url(#coralGrad)">4</text>
    </g>'''

def g_shadowrocket():
    return '''
    <g transform="translate(256,256) rotate(35)">
      <path d="M0,-122 C44,-72 52,-10 42,56 L-42,56 C-52,-10 -44,-72 0,-122 Z" fill="url(#glyphGrad)"/>
      <path d="M-42,16 L-82,68 L-34,58 Z" fill="url(#coralGrad)"/>
      <path d="M42,16 L82,68 L34,58 Z" fill="url(#coralGrad)"/>
      <circle cx="0" cy="-24" r="20" fill="url(#aquaGrad)"/>
      <path d="M-20,66 L0,114 L20,66 Z" fill="url(#goldGrad)"/>
    </g>'''

def g_voicememos():
    bars = [(-90, 26), (-60, 58), (-30, 96), (0, 118), (30, 76), (60, 44), (90, 22)]
    rects = [f'<rect x="{x-9}" y="{-h}" width="18" height="{h*2}" rx="9" fill="{"url(#coralGrad)" if abs(x)<=30 else "url(#glyphGrad)"}"/>' for x, h in bars]
    return f'<g transform="translate(256,256)">{"".join(rects)}</g>'

def g_samae():
    return '''
    <g transform="translate(256,256)">
      <polygon points="0,-118 96,-48 64,96 -64,96 -96,-48" fill="url(#coralGrad)" fill-opacity="0.28" stroke="url(#goldGrad)" stroke-width="10" stroke-linejoin="round"/>
      <path d="M0,-96 C10,-28 28,-10 96,0 C28,10 10,28 0,96 C-10,28 -28,10 -96,0 C-28,-10 -10,-28 0,-96 Z"
            fill="url(#goldGrad)"/>
      <circle cx="0" cy="0" r="22" fill="#FFFFFF"/>
    </g>'''

def g_speedometer():
    return '''
    <g transform="translate(256,256)">
      <path d="M-104,54 A114,114 0 1,1 104,54" fill="none" stroke="url(#aquaGrad)" stroke-width="20" stroke-linecap="round"/>
      <line x1="0" y1="22" x2="64" y2="-56" stroke="url(#coralGrad)" stroke-width="16" stroke-linecap="round"/>
      <circle cx="0" cy="22" r="20" fill="url(#glyphGrad)"/>
      <text x="0" y="96" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="800" font-size="44" fill="url(#glyphGrad)">75</text>
    </g>'''

def g_authenticator():
    rays = []
    cols = ["#FF6524", "#FF9A44", "#8BE86E", "#4BB543", "#FFFFFF", "#FFD478"]
    for i, c in enumerate(cols):
        a = i * 60
        rays.append(f'<rect x="-15" y="-108" width="30" height="86" rx="15" fill="{c}" transform="rotate({a})"/>')
    return f'<g transform="translate(256,256)">{"".join(rays)}<circle cx="0" cy="0" r="22" fill="#141914"/></g>'

def g_notes():
    return '''
    <g transform="translate(256,256)">
      <rect x="-102" y="-110" width="204" height="220" rx="34" fill="url(#glyphGrad)"/>
      <path d="M-102,-56 L102,-56 L102,-76 C102,-95 87,-110 68,-110 L-68,-110 C-87,-110 -102,-95 -102,-76 Z" fill="url(#coralGrad)"/>
      <line x1="-68" y1="-12" x2="68" y2="-12" stroke="#1A261B" stroke-opacity="0.32" stroke-width="10" stroke-linecap="round"/>
      <line x1="-68" y1="28" x2="68" y2="28" stroke="#1A261B" stroke-opacity="0.32" stroke-width="10" stroke-linecap="round"/>
      <line x1="-68" y1="68" x2="28" y2="68" stroke="#1A261B" stroke-opacity="0.32" stroke-width="10" stroke-linecap="round"/>
    </g>'''

def g_fitness():
    return '''
    <g transform="translate(256,256)">
      <circle cx="0" cy="0" r="108" fill="none" stroke="#FF6524" stroke-width="22" stroke-dasharray="560 120" stroke-linecap="round" transform="rotate(-90)"/>
      <circle cx="0" cy="0" r="76" fill="none" stroke="#6ED654" stroke-width="22" stroke-dasharray="390 100" stroke-linecap="round" transform="rotate(-90)"/>
      <circle cx="0" cy="0" r="44" fill="none" stroke="#FFFFFF" stroke-width="22" stroke-dasharray="220 80" stroke-linecap="round" transform="rotate(-90)"/>
    </g>'''

def g_testflight():
    blades = []
    for a in (0, 120, 240):
        blades.append(f'<path d="M0,0 C-26,-42 -22,-98 0,-116 C22,-98 26,-42 0,0 Z" fill="url(#glyphGrad)" transform="rotate({a})"/>')
    return f'<g transform="translate(256,256)">{"".join(blades)}<circle cx="0" cy="0" r="22" fill="url(#aquaGrad)" stroke="#FFFFFF" stroke-width="6"/></g>'

def g_messages():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-104 C-68,-104 -122,-58 -122,0 C-122,34 -102,64 -72,82 L-92,116 L-38,98 C-26,102 -13,104 0,104 C68,104 122,58 122,0 C122,-58 68,-104 0,-104 Z"
            fill="url(#aquaGrad)"/>
      <circle cx="-44" cy="0" r="13" fill="#FFFFFF"/>
      <circle cx="0" cy="0" r="13" fill="#FFFFFF"/>
      <circle cx="44" cy="0" r="13" fill="#FFFFFF"/>
    </g>'''

def g_weather():
    return '''
    <g transform="translate(256,256)">
      <circle cx="44" cy="-42" r="54" fill="url(#coralGrad)"/>
      <path d="M-76,78 L66,78 C98,78 120,54 120,24 C120,-4 98,-26 70,-28 C60,-64 26,-88 -14,-88 C-56,-88 -90,-56 -94,-16 C-114,-8 -124,10 -124,30 C-124,58 -104,78 -76,78 Z"
            fill="url(#glyphGrad)"/>
    </g>'''

def g_journal():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-10 C-18,-74 -84,-108 -106,-54 C-122,-14 -82,22 -32,16 C-74,34 -90,82 -54,102 C-22,120 0,72 0,34 Z" fill="url(#aquaGrad)"/>
      <path d="M0,-10 C18,-74 84,-108 106,-54 C122,-14 82,22 32,16 C74,34 90,82 54,102 C22,120 0,72 0,34 Z" fill="url(#coralGrad)"/>
      <rect x="-8" y="-76" width="16" height="154" rx="8" fill="#FFFFFF"/>
    </g>'''

def g_resolutioner():
    return '''
    <g transform="translate(256,256)">
      <rect x="-106" y="-82" width="156" height="114" rx="22" fill="url(#coralGrad)" fill-opacity="0.45" stroke="url(#coralGrad)" stroke-width="10"/>
      <rect x="-48" y="-32" width="156" height="114" rx="22" fill="url(#glyphGrad)"/>
      <path d="M10,10 L58,10 L58,52 M8,-10 L-22,20" fill="none" stroke="url(#coralGrad)" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
    </g>'''

def g_calendar():
    return '''
    <g transform="translate(256,256)">
      <rect x="-106" y="-102" width="212" height="208" rx="36" fill="url(#glyphGrad)"/>
      <path d="M-106,-42 L106,-42 L106,-66 C106,-86 90,-102 70,-102 L-70,-102 C-90,-102 -106,-86 -106,-66 Z" fill="url(#coralGrad)"/>
      <text x="0" y="64" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="800" font-size="108" fill="#141914">1</text>
    </g>'''

def g_icloud():
    return '''
    <g transform="translate(256,256)">
      <path d="M-76,68 L74,68 C104,68 124,44 124,16 C124,-10 104,-32 78,-36 C68,-76 32,-102 -10,-102 C-54,-102 -88,-70 -94,-28 C-114,-20 -126,-2 -126,20 C-126,48 -104,68 -76,68 Z"
            fill="url(#glyphGrad)"/>
    </g>'''

def g_stocks():
    return '''
    <g transform="translate(256,256)">
      <polyline points="-110,56 -56,16 -14,40 36,-48 76,-16 112,-76"
                fill="none" stroke="url(#aquaGrad)" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="36" y1="-108" x2="36" y2="108" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="6" stroke-dasharray="10 10"/>
      <circle cx="36" cy="-48" r="18" fill="url(#coralGrad)" stroke="#FFFFFF" stroke-width="6"/>
    </g>'''

def g_home():
    return '''
    <g transform="translate(256,256)">
      <polygon points="0,-114 114,-18 88,-18 88,104 -88,104 -88,-18 -114,-18" fill="url(#goldGrad)"/>
      <polygon points="0,-64 56,-14 56,64 -56,64 -56,-14" fill="url(#glyphGrad)" opacity="0.92"/>
      <rect x="-22" y="10" width="44" height="54" rx="10" fill="url(#coralGrad)"/>
    </g>'''

def g_mail():
    return '''
    <g transform="translate(256,256)">
      <rect x="-116" y="-82" width="232" height="164" rx="28" fill="url(#glyphGrad)"/>
      <polyline points="-108,-66 0,18 108,-66" fill="none" stroke="url(#aquaGrad)" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="-104" y1="68" x2="-34" y2="2" stroke="#3FA83E" stroke-opacity="0.35" stroke-width="12" stroke-linecap="round"/>
      <line x1="104" y1="68" x2="34" y2="2" stroke="#3FA83E" stroke-opacity="0.35" stroke-width="12" stroke-linecap="round"/>
    </g>'''

def g_wallet():
    return '''
    <g transform="translate(256,256)">
      <rect x="-106" y="-92" width="212" height="184" rx="34" fill="#1D261D" stroke="url(#glyphGrad)" stroke-width="8"/>
      <rect x="-90" y="-76" width="180" height="44" rx="14" fill="url(#aquaGrad)"/>
      <rect x="-90" y="-44" width="180" height="44" rx="14" fill="url(#goldGrad)"/>
      <rect x="-90" y="-12" width="180" height="44" rx="14" fill="url(#coralGrad)"/>
      <path d="M-106,12 L-34,12 C-26,34 26,34 34,12 L106,12 L106,58 C106,77 91,92 72,92 L-72,92 C-91,92 -106,77 -106,58 Z"
            fill="url(#glyphGrad)"/>
    </g>'''

def g_preview():
    return '''
    <g transform="translate(256,256)">
      <rect x="-102" y="-102" width="168" height="186" rx="28" fill="url(#glyphGrad)"/>
      <circle cx="42" cy="42" r="52" fill="url(#aquaGrad)" stroke="#FFFFFF" stroke-width="12"/>
      <line x1="78" y1="78" x2="112" y2="112" stroke="#FFFFFF" stroke-width="18" stroke-linecap="round"/>
    </g>'''

def g_reminders():
    return '''
    <g transform="translate(256,256)">
      <circle cx="-74" cy="-64" r="20" fill="url(#aquaGrad)"/>
      <rect x="-32" y="-74" width="136" height="20" rx="10" fill="url(#glyphGrad)"/>
      <circle cx="-74" cy="0" r="20" fill="url(#coralGrad)"/>
      <rect x="-32" y="-10" width="136" height="20" rx="10" fill="url(#glyphGrad)"/>
      <circle cx="-74" cy="64" r="20" fill="url(#goldGrad)"/>
      <rect x="-32" y="54" width="136" height="20" rx="10" fill="url(#glyphGrad)"/>
    </g>'''

def g_shortcuts():
    return '''
    <g transform="translate(256,256)">
      <rect x="-68" y="-96" width="136" height="136" rx="34" transform="rotate(45 0 -28)" fill="url(#coralGrad)" fill-opacity="0.90"/>
      <rect x="-68" y="-40" width="136" height="136" rx="34" transform="rotate(45 0 28)" fill="url(#aquaGrad)" fill-opacity="0.88"/>
    </g>'''

def g_appstore():
    return '''
    <g transform="translate(256,256)">
      <line x1="0" y1="-102" x2="-82" y2="84" stroke="url(#glyphGrad)" stroke-width="24" stroke-linecap="round"/>
      <line x1="0" y1="-102" x2="82" y2="84" stroke="url(#glyphGrad)" stroke-width="24" stroke-linecap="round"/>
      <line x1="-98" y1="36" x2="98" y2="36" stroke="url(#aquaGrad)" stroke-width="24" stroke-linecap="round"/>
    </g>'''

def g_translate():
    return '''
    <g transform="translate(256,256)">
      <rect x="-106" y="-96" width="132" height="122" rx="28" fill="url(#glyphGrad)"/>
      <text x="-40" y="-14" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="800" font-size="68" fill="#141914">A</text>
      <rect x="-26" y="-26" width="132" height="122" rx="28" fill="url(#aquaGrad)" stroke="#FFFFFF" stroke-width="6"/>
      <text x="40" y="56" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="800" font-size="64" fill="#FFFFFF">文</text>
    </g>'''

def g_camera():
    return '''
    <g transform="translate(256,256)">
      <rect x="-112" y="-76" width="224" height="164" rx="36" fill="url(#glyphGrad)"/>
      <path d="M-46,-76 L-30,-106 L30,-106 L46,-76 Z" fill="url(#glyphGrad)"/>
      <circle cx="0" cy="8" r="56" fill="#141914" stroke="url(#aquaGrad)" stroke-width="10"/>
      <circle cx="0" cy="8" r="28" fill="url(#aquaGrad)" opacity="0.72"/>
      <circle cx="-12" cy="-6" r="10" fill="#FFFFFF" opacity="0.88"/>
      <circle cx="72" cy="-42" r="11" fill="url(#coralGrad)"/>
    </g>'''

def g_roamcontrol():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-116 C-54,-116 -96,-74 -96,-20 C-96,42 0,118 0,118 C0,118 96,42 96,-20 C96,-74 54,-116 0,-116 Z" fill="url(#aquaGrad)"/>
      <circle cx="0" cy="-22" r="34" fill="#FFFFFF"/>
      <circle cx="0" cy="-22" r="14" fill="url(#coralGrad)"/>
    </g>'''

def g_contacts():
    return '''
    <g transform="translate(256,256)">
      <circle cx="0" cy="-42" r="46" fill="url(#glyphGrad)"/>
      <path d="M-86,102 C-86,44 -48,14 0,14 C48,14 86,44 86,102 Z" fill="url(#glyphGrad)"/>
      <rect x="86" y="-82" width="24" height="44" rx="8" fill="url(#coralGrad)"/>
      <rect x="86" y="-24" width="24" height="44" rx="8" fill="url(#aquaGrad)"/>
      <rect x="86" y="34" width="24" height="44" rx="8" fill="url(#goldGrad)"/>
    </g>'''

def g_clock():
    return '''
    <g transform="translate(256,256)">
      <circle cx="0" cy="0" r="114" fill="url(#glyphGrad)" fill-opacity="0.10" stroke="url(#glyphGrad)" stroke-width="14"/>
      <line x1="0" y1="0" x2="0" y2="-68" stroke="url(#glyphGrad)" stroke-width="14" stroke-linecap="round"/>
      <line x1="0" y1="0" x2="56" y2="28" stroke="url(#glyphGrad)" stroke-width="14" stroke-linecap="round"/>
      <line x1="0" y1="0" x2="-42" y2="62" stroke="url(#coralGrad)" stroke-width="8" stroke-linecap="round"/>
      <circle cx="0" cy="0" r="14" fill="url(#coralGrad)"/>
    </g>'''

def g_games():
    return '''
    <g transform="translate(256,256) rotate(30)">
      <path d="M0,-122 C46,-74 56,-12 44,54 L-44,54 C-56,-12 -46,-74 0,-122 Z" fill="url(#coralGrad)"/>
      <path d="M-44,18 L-84,72 L-34,60 Z" fill="url(#goldGrad)"/>
      <path d="M44,18 L84,72 L34,60 Z" fill="url(#goldGrad)"/>
      <circle cx="0" cy="-22" r="22" fill="#FFFFFF"/>
    </g>'''

def g_files():
    return '''
    <g transform="translate(256,256)">
      <path d="M-112,-76 C-112,-94 -98,-108 -80,-108 L-20,-108 L6,-76 L80,-76 C98,-76 112,-62 112,-44 L112,78 C112,96 98,110 80,110 L-80,110 C-98,110 -112,96 -112,78 Z"
            fill="url(#aquaGrad)"/>
      <rect x="-112" y="-38" width="224" height="148" rx="28" fill="url(#glyphGrad)"/>
      <rect x="-112" y="-38" width="224" height="22" fill="url(#aquaGrad)" fill-opacity="0.30"/>
    </g>'''

def g_tips():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-114 C-52,-114 -90,-76 -90,-24 C-90,12 -68,38 -48,60 L-42,84 L42,84 L48,60 C68,38 90,12 90,-24 C90,-76 52,-114 0,-114 Z"
            fill="url(#goldGrad)"/>
      <rect x="-34" y="96" width="68" height="18" rx="9" fill="url(#glyphGrad)"/>
      <path d="M-24,-10 Q0,-44 24,-10" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round"/>
    </g>'''

def g_tv():
    return '''
    <g transform="translate(256,256)">
      <rect x="-116" y="-82" width="232" height="152" rx="34" fill="url(#glyphGrad)" fill-opacity="0.10" stroke="url(#glyphGrad)" stroke-width="14"/>
      <text x="0" y="24" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="800" font-size="88" fill="url(#glyphGrad)">tv</text>
      <line x1="-48" y1="100" x2="48" y2="100" stroke="url(#coralGrad)" stroke-width="14" stroke-linecap="round"/>
    </g>'''

def g_calculator():
    return '''
    <g transform="translate(256,256)">
      <rect x="-98" y="-110" width="196" height="220" rx="34" fill="url(#glyphGrad)" fill-opacity="0.10" stroke="url(#glyphGrad)" stroke-width="12"/>
      <rect x="-68" y="-82" width="136" height="44" rx="14" fill="url(#glyphGrad)"/>
      <circle cx="-46" cy="4" r="18" fill="url(#glyphGrad)"/>
      <circle cx="0" cy="4" r="18" fill="url(#glyphGrad)"/>
      <circle cx="46" cy="4" r="18" fill="url(#coralGrad)"/>
      <circle cx="-46" cy="58" r="18" fill="url(#glyphGrad)"/>
      <circle cx="0" cy="58" r="18" fill="url(#glyphGrad)"/>
      <circle cx="46" cy="58" r="18" fill="url(#coralGrad)"/>
    </g>'''

def g_itunes():
    return '''
    <g transform="translate(256,256)">
      <polygon points="0,-118 32,-34 120,-34 48,18 76,104 0,52 -76,104 -48,18 -120,-34 -32,-34"
               fill="url(#coralGrad)"/>
      <polygon points="0,-66 18,-18 68,-18 28,12 42,60 0,30 -42,60 -28,12 -68,-18 -18,-18"
               fill="#FFFFFF" opacity="0.9"/>
    </g>'''

def g_passwords():
    return '''
    <g transform="translate(256,256)">
      <g transform="translate(-58,0)">
        <circle cx="0" cy="-58" r="28" fill="none" stroke="url(#goldGrad)" stroke-width="16"/>
        <line x1="0" y1="-30" x2="0" y2="96" stroke="url(#goldGrad)" stroke-width="16" stroke-linecap="round"/>
        <line x1="0" y1="62" x2="22" y2="62" stroke="url(#goldGrad)" stroke-width="14" stroke-linecap="round"/>
      </g>
      <g transform="translate(0,0)">
        <circle cx="0" cy="-58" r="28" fill="none" stroke="url(#aquaGrad)" stroke-width="16"/>
        <line x1="0" y1="-30" x2="0" y2="96" stroke="url(#aquaGrad)" stroke-width="16" stroke-linecap="round"/>
        <line x1="0" y1="62" x2="22" y2="62" stroke="url(#aquaGrad)" stroke-width="14" stroke-linecap="round"/>
      </g>
      <g transform="translate(58,0)">
        <circle cx="0" cy="-58" r="28" fill="none" stroke="url(#coralGrad)" stroke-width="16"/>
        <line x1="0" y1="-30" x2="0" y2="96" stroke="url(#coralGrad)" stroke-width="16" stroke-linecap="round"/>
        <line x1="0" y1="62" x2="22" y2="62" stroke="url(#coralGrad)" stroke-width="14" stroke-linecap="round"/>
      </g>
    </g>'''

def g_localdevvpn():
    return '''
    <g transform="translate(256,256)">
      <path d="M0,-116 L96,-72 L96,12 C96,68 54,104 0,122 C-54,104 -96,68 -96,12 L-96,-72 Z"
            fill="url(#aquaGrad)" fill-opacity="0.22" stroke="url(#glyphGrad)" stroke-width="14" stroke-linejoin="round"/>
      <rect x="-42" y="-34" width="84" height="64" rx="14" fill="url(#glyphGrad)"/>
      <line x1="-22" y1="30" x2="-22" y2="64" stroke="url(#coralGrad)" stroke-width="14" stroke-linecap="round"/>
      <line x1="22" y1="30" x2="22" y2="64" stroke="url(#coralGrad)" stroke-width="14" stroke-linecap="round"/>
    </g>'''

def g_measure():
    ticks = [f'<line x1="{x}" y1="-44" x2="{x}" y2="{-4 if i%2==0 else -18}" stroke="#141914" stroke-width="9" stroke-linecap="round"/>' for i, x in enumerate(range(-88, 92, 22))]
    return f'''
    <g transform="translate(256,256)">
      <rect x="-112" y="-44" width="224" height="88" rx="20" fill="url(#glyphGrad)"/>
      {"".join(ticks)}
      <line x1="-96" y1="74" x2="96" y2="74" stroke="url(#coralGrad)" stroke-width="12" stroke-linecap="round" stroke-dasharray="18 14"/>
    </g>'''

def g_compass():
    return '''
    <g transform="translate(256,256)">
      <circle cx="0" cy="0" r="114" fill="none" stroke="url(#glyphGrad)" stroke-width="12"/>
      <polygon points="0,-88 22,0 -22,0" fill="url(#coralGrad)"/>
      <polygon points="0,88 22,0 -22,0" fill="url(#glyphGrad)"/>
      <circle cx="0" cy="0" r="12" fill="#141914"/>
    </g>'''

def g_settings():
    teeth = []
    for i in range(12):
        a = i * 30
        teeth.append(f'<rect x="-14" y="-118" width="28" height="36" rx="8" fill="url(#glyphGrad)" transform="rotate({a})"/>')
    return f'''
    <g transform="translate(256,256)">
      {"".join(teeth)}
      <circle cx="0" cy="0" r="88" fill="url(#glyphGrad)"/>
      <circle cx="0" cy="0" r="52" fill="#141914" stroke="url(#goldGrad)" stroke-width="10"/>
      <circle cx="0" cy="0" r="22" fill="url(#coralGrad)"/>
    </g>'''

def g_facetime():
    return '''
    <g transform="translate(256,256)">
      <rect x="-112" y="-66" width="148" height="132" rx="30" fill="url(#aquaGrad)"/>
      <polygon points="48,-24 114,-62 114,62 48,24" fill="url(#glyphGrad)"/>
    </g>'''

def g_remote():
    return '''
    <g transform="translate(256,256)">
      <rect x="-56" y="-116" width="112" height="232" rx="34" fill="url(#glyphGrad)"/>
      <circle cx="0" cy="-54" r="32" fill="#182018" stroke="url(#aquaGrad)" stroke-width="6"/>
      <circle cx="-22" cy="14" r="12" fill="#182018"/>
      <circle cx="22" cy="14" r="12" fill="url(#coralGrad)"/>
      <rect x="-28" y="48" width="56" height="22" rx="11" fill="#182018"/>
    </g>'''

def g_webinspector():
    return '''
    <g transform="translate(256,256)">
      <circle cx="0" cy="0" r="110" fill="none" stroke="url(#aquaGrad)" stroke-width="16"/>
      <circle cx="0" cy="-46" r="16" fill="url(#glyphGrad)"/>
      <rect x="-14" y="-14" width="28" height="84" rx="14" fill="url(#glyphGrad)"/>
    </g>'''

def g_magnifier():
    return '''
    <g transform="translate(256,256)">
      <circle cx="-18" cy="-18" r="78" fill="url(#aquaGrad)" fill-opacity="0.16" stroke="url(#glyphGrad)" stroke-width="18"/>
      <line x1="-18" y1="-48" x2="-18" y2="12" stroke="url(#coralGrad)" stroke-width="14" stroke-linecap="round"/>
      <line x1="-48" y1="-18" x2="12" y2="-18" stroke="url(#coralGrad)" stroke-width="14" stroke-linecap="round"/>
      <line x1="40" y1="40" x2="106" y2="106" stroke="url(#glyphGrad)" stroke-width="24" stroke-linecap="round"/>
    </g>'''

def g_phone():
    return '''
    <g transform="translate(256,256)">
      <path d="M-66,-98 C-82,-98 -98,-80 -98,-54 C-98,8 -48,66 14,92 C48,106 82,102 96,86 L106,68 C110,60 108,48 98,42 L54,18 C44,12 32,16 26,26 L16,40 C-8,28 -30,6 -42,-18 L-28,-28 C-18,-34 -14,-46 -20,-56 L-44,-92 C-50,-98 -58,-98 -66,-98 Z"
            fill="url(#aquaGrad)"/>
    </g>'''

def g_visionpro():
    return '''
    <g transform="translate(256,256)">
      <path d="M-114,-24 C-114,-68 -74,-84 0,-84 C74,-84 114,-68 114,-24 L114,22 C114,62 78,78 44,74 C22,72 16,48 0,48 C-16,48 -22,72 -44,74 C-78,78 -114,62 -114,22 Z"
            fill="url(#glyphGrad)"/>
      <path d="M-84,-20 C-84,-46 -54,-56 0,-56 C54,-56 84,-46 84,-20 L84,12 C84,38 56,46 34,42 C18,40 14,24 0,24 C-14,24 -18,40 -34,42 C-56,46 -84,38 -84,12 Z"
            fill="url(#aquaGrad)" opacity="0.55"/>
    </g>'''


# ==============================================================================
# COMPLETE APP CATALOG (85 Apps / 101+ Bundle IDs)
# ==============================================================================

APPS = [
    ("TikTok", ["com.ss.iphone.ugc.Ame", "com.zhiliaoapp.musically"], "clownfish", g_tiktok),
    ("Free Fire VN", ["com.dts.freefireth", "com.dts.freefiremax"], "clownfish", g_freefire),
    ("Photos", ["com.apple.mobileslideshow"], "clownfish", g_photos),
    ("Roblox VN", ["com.roblox.robloxmobile.vnggames", "com.roblox.robloxmobile"], "obsidian", g_roblox),
    ("TeraBox", ["com.dubox.drive"], "anemone", g_terabox),
    ("Facebook", ["com.facebook.Facebook"], "anemone", g_facebook),
    ("LiveContainer", ["com.kdt.livecontainer"], "anemone", g_livecontainer),
    ("Nagram", ["ph.telegra.Telegraph"], "anemone", g_nagram),
    ("Messenger", ["com.facebook.Messenger"], "clownfish", g_messenger),
    ("Gmail", ["com.google.Gmail"], "clownfish", g_gmail),

    ("Zalo", ["vn.com.vng.zingalo"], "anemone", g_zalo),
    ("MoMo", ["com.mservice.com.vn.MoMoTransfer"], "clownfish", g_momo),
    ("ChatGPT", ["com.openai.chat"], "obsidian", g_chatgpt),
    ("Safari", ["com.apple.mobilesafari"], "anemone", g_safari),
    ("WhatsApp", ["net.whatsapp.WhatsApp"], "anemone", g_whatsapp),
    ("3uTools", ["com.3u.3uTools", "com.3u.i3uTools", "com.i4.i4Tools"], "anemone", g_3utools),
    ("Viettel Tammi", ["com.viettel.ttcntt.viettelapp"], "clownfish", g_viettel),
    ("Google Drive", ["com.google.Drive"], "obsidian", g_gdrive),
    ("Gemini", ["com.google.gemini"], "clownfish", g_gemini),

    ("Stickman Party", ["com.Impera.stickmanparty", "com.PlayMax.playergames"], "clownfish", g_stickman),
    ("Techcombank", ["vn.com.techcombank.bb.app"], "clownfish", g_techcombank),
    ("Bump", ["co.amo.ios.location"], "clownfish", g_bump),
    ("MB Bank", ["com.mbmobile"], "clownfish", g_mbbank),
    ("Block Blast+", ["com.arcade.block.blast", "com.blockblast.vn.ios", "com.blockpuzzle.us.ios"], "obsidian", g_blockblast),
    ("ShopeePay", ["com.vietnamesports.toppay", "vn.airpay.mobile"], "clownfish", g_shopeepay),
    ("Snapseed", ["com.niksoftware.snapseedforipad"], "anemone", g_snapseed),
    ("Health", ["com.apple.Health"], "clownfish", g_health),
    ("Discord", ["com.hammerandchisel.discord"], "obsidian", g_discord),
    ("vnEdu Connect", ["com.vnptit.vneduconnect"], "anemone", g_vnedu),

    ("Freeform", ["com.apple.freeform"], "anemone", g_freeform),
    ("VPN Super", ["mobi.mobilejump.freevpn", "mobi.mobilejump.vpn"], "anemone", g_vpnsuper),
    ("Claude", ["com.anthropic.claude"], "clownfish", g_claude),
    ("SideStore", ["com.SideStore.SideStore", "com.rileytestut.AltStore"], "anemone", g_sidestore),
    ("Muse", ["com.museapp.muse", "com.bigrowth.templates"], "obsidian", g_muse),
    ("Stay", ["com.dajiu.stay.pro", "com.dajiu.stay"], "clownfish", g_stay),
    ("Antigravity", ["com.google.Antigravity"], "anemone", g_antigravity),
    ("VNeID", ["vn.com.vneid"], "clownfish", g_vneid),
    ("Maps", ["com.apple.Maps"], "anemone", g_maps),

    ("DeepSeek", ["com.deepseek.chat"], "anemone", g_deepseek),
    ("Find My", ["com.apple.findmy"], "anemone", g_findmy),
    ("1.1.1.1", ["com.cloudflare.1dot1dot1dot1"], "clownfish", g_cloudflare),
    ("Shadowrocket", ["com.liguangming.Shadowrocket"], "clownfish", g_shadowrocket),
    ("Voice Memos", ["com.apple.VoiceMemos"], "clownfish", g_voicememos),
    ("Samae", ["com.hitori.samae"], "clownfish", g_samae),
    ("Speedometer", ["com.blocoware.speedometerfree", "com.dav.Speedometter"], "anemone", g_speedometer),

    ("Authenticator", ["com.google.Authenticator"], "obsidian", g_authenticator),
    ("Notes", ["com.apple.mobilenotes"], "obsidian", g_notes),
    ("Fitness", ["com.apple.Fitness"], "clownfish", g_fitness),
    ("TestFlight", ["com.apple.TestFlight"], "anemone", g_testflight),
    ("Messages", ["com.apple.MobileSMS"], "anemone", g_messages),
    ("Weather", ["com.apple.weather"], "obsidian", g_weather),
    ("Journal", ["com.apple.journal"], "clownfish", g_journal),
    ("Resolutioner", ["com.sunapps.resolutioner"], "clownfish", g_resolutioner),
    ("Calendar", ["com.apple.mobilecal"], "clownfish", g_calendar),

    ("iCloud Drive", ["com.apple.iCloudDriveApp"], "obsidian", g_icloud),
    ("Stocks", ["com.apple.stocks"], "anemone", g_stocks),
    ("Home", ["com.apple.Home"], "clownfish", g_home),
    ("Mail", ["com.apple.mobilemail"], "anemone", g_mail),
    ("Wallet", ["com.apple.Passbook"], "obsidian", g_wallet),
    ("Preview", ["com.apple.Preview"], "anemone", g_preview),
    ("Reminders", ["com.apple.reminders"], "obsidian", g_reminders),
    ("Shortcuts", ["com.apple.shortcuts"], "clownfish", g_shortcuts),
    ("App Store", ["com.apple.AppStore"], "anemone", g_appstore),
    ("Translate", ["com.apple.Translate"], "anemone", g_translate),
    ("Camera", ["com.apple.camera"], "obsidian", g_camera),

    ("Roam Control", ["com.roamcontrol", "com.sean.roamcontrol"], "anemone", g_roamcontrol),
    ("Contacts", ["com.apple.MobileAddressBook"], "obsidian", g_contacts),
    ("Clock", ["com.apple.mobiletimer"], "obsidian", g_clock),
    ("Games", ["com.apple.games"], "clownfish", g_games),
    ("Files", ["com.apple.DocumentsApp"], "anemone", g_files),
    ("Tips", ["com.apple.tips"], "clownfish", g_tips),
    ("TV", ["com.apple.tv"], "obsidian", g_tv),
    ("Calculator", ["com.apple.calculator"], "obsidian", g_calculator),
    ("iTunes Store", ["com.apple.MobileStore"], "clownfish", g_itunes),
    ("Passwords", ["com.apple.Passwords"], "obsidian", g_passwords),

    ("LocalDevVPN", ["com.jkcoxson.LocalDevVPN"], "anemone", g_localdevvpn),
    ("Measure", ["com.apple.measure"], "obsidian", g_measure),
    ("Compass", ["com.apple.compass"], "obsidian", g_compass),
    ("Settings", ["com.apple.Preferences"], "obsidian", g_settings),
    ("FaceTime", ["com.apple.facetime"], "anemone", g_facetime),
    ("TV Remote", ["com.apple.TVRemoteUIService", "com.apple.Remote"], "obsidian", g_remote),
    ("Web Inspector", ["com.andadinosaur.Inspector"], "anemone", g_webinspector),
    ("Magnifier", ["com.apple.Magnifier"], "obsidian", g_magnifier),
    ("Phone", ["com.apple.mobilephone"], "anemone", g_phone),
    ("Vision Pro Setup", ["com.apple.VisionProSetup"], "obsidian", g_visionpro),
]


def render_one(task):
    idx, name, bundle_ids, palette, fn = task
    svg_str = build_svg(fn(), palette_name=palette, seed=idx + 1)
    primary_id = bundle_ids[0]
    svg_path = os.path.join(SVG_DIR, f"{primary_id}.svg")
    png_path = os.path.join(PNG_DIR, f"{primary_id}.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_str)
    subprocess.run(
        ["rsvg-convert", "-w", "512", "-h", "512", svg_path, "-o", png_path],
        check=True,
    )
    if len(bundle_ids) > 1:
        with open(png_path, "rb") as src:
            data = src.read()
        for alias in bundle_ids[1:]:
            with open(os.path.join(PNG_DIR, f"{alias}.png"), "wb") as dst:
                dst.write(data)
    return name, primary_id


def rounded_mask(size: int, radius: int) -> Image.Image:
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([(0, 0), (size - 1, size - 1)], radius=radius, fill=255)
    return mask


def make_preview():
    W, H = 1200, 760
    bg_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="760" viewBox="0 0 1200 760">
      <defs>
        <linearGradient id="pbg" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#1E331A"/>
          <stop offset="50%" stop-color="#2D4A24"/>
          <stop offset="100%" stop-color="#142212"/>
        </linearGradient>
        <radialGradient id="g1" cx="24%" cy="34%" r="48%">
          <stop offset="0%" stop-color="#FF6524" stop-opacity="0.48"/>
          <stop offset="100%" stop-color="#FF6524" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="g2" cx="80%" cy="76%" r="54%">
          <stop offset="0%" stop-color="#6ED654" stop-opacity="0.34"/>
          <stop offset="100%" stop-color="#6ED654" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <rect width="1200" height="760" fill="url(#pbg)"/>
      <rect width="1200" height="760" fill="url(#g1)"/>
      <rect width="1200" height="760" fill="url(#g2)"/>
      <text x="600" y="92" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="800" font-size="48" fill="#FFFFFF">Clownfish Dark</text>
      <text x="600" y="134" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="500" font-size="22" fill="#CDE5C4">Anemone Moss &amp; Clownfish Orange Icons for Samae • 85 Apps</text>
    </svg>'''
    bg_svg_path = os.path.join(OUT_DIR, "_preview_bg.svg")
    bg_png_path = os.path.join(OUT_DIR, "_preview_bg.png")
    with open(bg_svg_path, "w") as f:
        f.write(bg_svg)
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), bg_svg_path, "-o", bg_png_path], check=True)

    canvas = Image.open(bg_png_path).convert("RGBA")
    featured = [
        "com.apple.Preferences", "com.apple.mobileslideshow", "com.apple.AppStore", "com.apple.camera",
        "com.apple.mobilephone", "com.apple.mobilesafari", "com.apple.MobileSMS", "com.facebook.Messenger",
        "com.hitori.samae", "vn.com.vng.zingalo", "com.facebook.Facebook", "com.ss.iphone.ugc.Ame",
        "com.mservice.com.vn.MoMoTransfer", "com.openai.chat", "com.google.gemini", "com.anthropic.claude",
        "com.google.Antigravity", "com.dts.freefireth", "com.roblox.robloxmobile.vnggames", "com.hammerandchisel.discord",
        "com.apple.weather", "com.apple.Passbook", "com.apple.Maps", "com.apple.Health",
    ]
    cols, rows = 8, 3
    icon_sz = 112
    gap_x, gap_y = 26, 36
    total_w = cols * icon_sz + (cols - 1) * gap_x
    start_x = (W - total_w) // 2
    start_y = 190
    mask = rounded_mask(icon_sz, int(icon_sz * 0.225))

    for i, bid in enumerate(featured):
        r, c = divmod(i, cols)
        x = start_x + c * (icon_sz + gap_x)
        y = start_y + r * (icon_sz + gap_y)
        shadow = Image.new("RGBA", (icon_sz + 24, icon_sz + 24), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        sd.rounded_rectangle([(12, 16), (icon_sz + 12, icon_sz + 16)], radius=int(icon_sz * 0.225), fill=(0, 0, 0, 145))
        shadow = shadow.filter(ImageFilter.GaussianBlur(8))
        canvas.alpha_composite(shadow, (x - 12, y - 10))

        im = Image.open(os.path.join(PNG_DIR, f"{bid}.png")).convert("RGBA").resize((icon_sz, icon_sz), Image.LANCZOS)
        canvas.paste(im, (x, y), mask)

    preview_path = os.path.join(OUT_DIR, "preview.png")
    canvas.convert("RGB").save(preview_path, "PNG", optimize=True)
    os.remove(bg_svg_path)
    os.remove(bg_png_path)
    print("Saved preview:", preview_path)


def make_contact_sheet():
    cols = 10
    rows = math.ceil(len(APPS) / cols)
    cell_w, cell_h = 128, 146
    pad = 24
    W = cols * cell_w + pad * 2
    H = rows * cell_h + pad * 2
    sheet = Image.new("RGBA", (W, H), (22, 34, 21, 255))
    draw = ImageDraw.Draw(sheet)
    icon_sz = 96
    mask = rounded_mask(icon_sz, 22)

    for idx, (name, bids, _, _) in enumerate(APPS):
        r, c = divmod(idx, cols)
        x = pad + c * cell_w + (cell_w - icon_sz) // 2
        y = pad + r * cell_h + 10
        im = Image.open(os.path.join(PNG_DIR, f"{bids[0]}.png")).convert("RGBA").resize((icon_sz, icon_sz), Image.LANCZOS)
        sheet.paste(im, (x, y), mask)
        label = name[:14]
        draw.text((pad + c * cell_w + cell_w // 2, y + icon_sz + 8), label, fill=(224, 238, 218), anchor="mt")

    out_path = os.path.join(OUT_DIR, "contact_sheet.png")
    sheet.convert("RGB").save(out_path, "PNG", optimize=True)
    print("Saved contact sheet:", out_path)


def main():
    tasks = [(i, name, bids, pal, fn) for i, (name, bids, pal, fn) in enumerate(APPS)]
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(render_one, tasks))
    total_pngs = len([f for f in os.listdir(PNG_DIR) if f.endswith(".png")])
    print(f"Rendered {len(results)} unique apps -> {total_pngs} Bundle-ID PNG files in {PNG_DIR}")
    make_preview()
    make_contact_sheet()


if __name__ == "__main__":
    main()
