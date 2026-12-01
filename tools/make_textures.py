"""Generates all pixel-art textures for the AoT mod (original, hand-coded pixel art)."""
from PIL import Image
import random, os
random.seed(7)
R = "src/main/resources/assets/aot/textures/"

def C(h, a=255):
    h = h.lstrip('#'); return (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), a)

# Palette (Survey Corps references: dark green cloak, cream trousers, brown leather, steel fittings)
G1, G2, G3, G4 = C('#2c3a28'), C('#364832'), C('#42563b'), C('#202b1e')
CREAM, CREAM_D = C('#d6cfb8'), C('#b9b199')
BR1, BR2, BR3 = C('#6b4527'), C('#4a2f1a'), C('#8a5d35')
ST1, ST2, ST3 = C('#c9ced3'), C('#8d949b'), C('#4f555b')
BRASS = C('#c4a03a')
BLUE, BLUE_L, WHITE, GREY = C('#2459b8'), C('#5b92e0'), C('#f4f4f4'), C('#b5b9bd')
NONE = (0,0,0,0)

def noise_fill(img, box, pal):
    x0,y0,x1,y1 = box
    for y in range(y0,y1):
        for x in range(x0,x1):
            img.putpixel((x,y), random.choice(pal))

def rect(img, x0,y0,x1,y1, col):  # inclusive
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): img.putpixel((x,y), col)

def line(img, x0,y0,x1,y1, col):
    n = max(abs(x1-x0), abs(y1-y0), 1)
    for i in range(n+1):
        img.putpixel((round(x0+(x1-x0)*i/n), round(y0+(y1-y0)*i/n)), col)

EMBLEM = [  # Wings of Freedom, stylised: white wing (left) overlapping blue wing (right)
 "W......B",
 "WW....BB",
 "WWW..BBB",
 "WWWWBBBB",
 "gWWWBBBg",
 ".gWWBBg.",
 "..WWBB..",
 "...WB...",
 "...WB...",
]
def draw_emblem(img, ox, oy):
    cmap = {'W':WHITE,'B':BLUE,'g':GREY}
    for j,row in enumerate(EMBLEM):
        for i,ch in enumerate(row):
            if ch in cmap: img.putpixel((ox+i,oy+j), cmap[ch])
    # feather highlights
    for (i,j) in [(1,1),(2,2),(6,2),(6,1)]:
        img.putpixel((ox+i,oy+j), WHITE if i<4 else BLUE_L)

# ---------------- CAPE (chest slot, humanoid layer) ----------------
cape = Image.new('RGBA',(64,32),NONE)
GP = [G1,G2,G2,G3,G2]
# body
noise_fill(cape,(16,16,40,32),GP)
# back with emblem + fold lines
noise_fill(cape,(32,20,40,32),GP)
for x in (34,37): 
    for y in range(20,32): cape.putpixel((x,y),G4 if y%3 else G1)
draw_emblem(cape,32,21)
# front: open cloak edges, shirt + cravat in the middle
noise_fill(cape,(20,20,28,32),GP)
rect(cape,22,20,25,31,CREAM)
for y in range(20,32): cape.putpixel((22,y),CREAM_D); cape.putpixel((25,y),CREAM_D)
rect(cape,23,20,24,21,WHITE)           # cravat
cape.putpixel((23,22),BRASS); cape.putpixel((24,22),BRASS)
# hem darkening
for x in range(16,40):
    cape.putpixel((x,31),G4)
# arms: green upper, cream sleeve lower
noise_fill(cape,(40,16,56,32),GP)
for x in range(40,56):
    for y in range(27,32): cape.putpixel((x,y),random.choice([CREAM,CREAM,CREAM_D]))
    cape.putpixel((x,26),BR2)  # cuff strap
# shoulders/top rows slightly lighter
for x in range(20,28): cape.putpixel((x,16+ (x%4)//2 ),G3)
cape.save(R+"entity/equipment/humanoid/survey_corps_cape.png")

# ---------------- HOOD (head slot, humanoid layer) ----------------
hood = Image.new('RGBA',(64,32),NONE)
noise_fill(hood,(0,0,32,16),GP)
noise_fill(hood,(8,0,16,8),GP)          # top
# front face (8..15, 8..15): open face window
rect(hood,9,10,14,14,NONE)
for x in range(8,16): hood.putpixel((x,9),G4)   # shadow under brim
for y in range(8,16): hood.putpixel((8,y),G4); hood.putpixel((15,y),G4)
# side & back seams
for y in range(8,16): hood.putpixel((28,y),G4)
# clear bottom face
rect(hood,16,0,23,7,NONE)
hood.save(R+"entity/equipment/humanoid/survey_corps_hood.png")

# ---------------- 3D MANEUVER GEAR (legs slot, humanoid_leggings layer) ----------------
gear = Image.new('RGBA',(64,32),NONE)
# trousers (cream) on legs + waist
noise_fill(gear,(0,16,16,32),[CREAM,CREAM,CREAM_D])
noise_fill(gear,(16,24,40,32),[CREAM,CREAM,CREAM_D])      # lower torso = trousers/waist
rect(gear,16,16,39,23,NONE)
# --- leg straps: two bands + X on front, brass/steel buckles
for (x0,x1) in ((0,16),):
    for y in (22,27):
        for x in range(x0,x1): gear.putpixel((x,y),BR1)
        for x in range(x0,x1): gear.putpixel((x,y+1),BR2)
line(gear,4,22,7,27,BR2); line(gear,7,22,4,27,BR2)
rect(gear,5,23,6,24,ST1); gear.putpixel((5,23),ST3)        # buckle plate
rect(gear,5,28,6,28,ST2)
for y in (24,29): gear.putpixel((2,y),ST1); gear.putpixel((9,y),ST1); gear.putpixel((14,y),ST1)
# ankle band
for x in range(0,16): gear.putpixel((x,31),BR2)
# --- harness on torso (front y20-31 at x20-27; back x32-39; sides)
for x in (21,26):
    for y in range(20,30): gear.putpixel((x,y),BR1)
rect(gear,21,22,26,22,BR1)                         # chest strap
gear.putpixel((23,22),ST1); gear.putpixel((24,22),ST1)
line(gear,21,20,26,29,BR2); line(gear,26,20,21,29,BR2)   # crossing straps
# back harness
for x in (33,38):
    for y in range(20,30): gear.putpixel((x,y),BR1)
rect(gear,33,23,38,23,BR1)
# waist belt (all around lower torso, rows 29-30)
for x in range(16,40):
    gear.putpixel((x,29),BR1); gear.putpixel((x,30),BR2)
rect(gear,23,29,24,30,BRASS)                       # buckle
# --- hip blade cases + gas canisters (steel boxes on both hip sides and back)
for (x0) in (16,28):                                # side faces (4 wide)
    rect(gear,x0,24,x0+3,31,ST3)
    rect(gear,x0+1,25,x0+2,30,ST2)
    gear.putpixel((x0+1,25),ST1); gear.putpixel((x0+1,26),ST1)
    rect(gear,x0+1,27,x0+2,27,BR2)
for x0 in (33,36):                                  # back canisters
    rect(gear,x0,24,x0+2,30,ST3)
    rect(gear,x0+1,25,x0+1,29,ST1)
    gear.putpixel((x0,25),ST2); gear.putpixel((x0+2,25),ST2)
    rect(gear,x0,27,x0+2,27,BLUE)
# blade grips peeking at hip front
for x in (20,27): gear.putpixel((x,27),ST1); gear.putpixel((x,28),ST2)
gear.save(R+"entity/equipment/humanoid_leggings/maneuver_gear.png")

# ---------------- ITEM ICONS 16x16 ----------------
def icon(): return Image.new('RGBA',(16,16),NONE)

# Hood icon
i = icon()
for y in range(2,14):
    for x in range(3,13):
        if (x-7.5)**2/30 + (y-7)**2/42 <= 1: i.putpixel((x,y),random.choice(GP))
rect(i,6,6,9,10,NONE)
for x in range(5,11): i.putpixel((x,5),G4)
for y in range(6,11): i.putpixel((5,y),G4); i.putpixel((10,y),G4)
for x in range(3,13): i.putpixel((x,13),G4)
i.save(R+"item/survey_corps_hood.png")

# Cape icon (hanging cloak w/ emblem)
i = icon()
for y in range(1,15):
    w = 3 + (y*5)//14
    for x in range(8-w,8+w):
        if 0<=x<16: i.putpixel((x,y),random.choice(GP))
for y in range(1,15):
    i.putpixel((8-(3+(y*5)//14),y),G4); i.putpixel((8+(3+(y*5)//14)-1,y),G4)
rect(i,5,1,10,2,G3); i.putpixel((7,2),BRASS); i.putpixel((8,2),BRASS)
for j,row in enumerate(EMBLEM[:8]):
    for k,ch in enumerate(row):
        x=4+k; y=4+j
        if ch=='W': i.putpixel((x,y),WHITE)
        elif ch=='B': i.putpixel((x,y),BLUE)
        elif ch=='g': i.putpixel((x,y),GREY)
i.save(R+"item/survey_corps_cape.png")

# Gear icon: harness + hip boxes + straps
i = icon()
rect(i,2,6,13,8,BR1); rect(i,2,9,13,9,BR2)
rect(i,6,6,9,9,BRASS); i.putpixel((7,7),BR2); i.putpixel((8,7),BR2)
line(i,3,1,7,6,BR1); line(i,12,1,8,6,BR1)
rect(i,1,8,4,13,ST3); rect(i,2,9,3,12,ST2); i.putpixel((2,9),ST1); i.putpixel((2,10),ST1)
rect(i,11,8,14,13,ST3); rect(i,12,9,13,12,ST2); i.putpixel((12,9),ST1); i.putpixel((12,10),ST1)
rect(i,5,10,10,13,CREAM)
for x in range(5,11): i.putpixel((x,12),BR2)
line(i,5,10,7,13,BR2); line(i,10,10,8,13,BR2)
i.save(R+"item/maneuver_gear.png")

# Blade icon: diagonal steel blade, black grip
i = icon()
line(i,3,12,12,3,ST1); line(i,4,12,13,3,ST2); line(i,3,11,11,3,WHITE)
i.putpixel((13,2),ST1); i.putpixel((12,2),ST1)
line(i,2,13,4,11,C('#1c1c1c')); line(i,1,14,2,13,C('#1c1c1c'))
line(i,4,10,6,12,BRASS)
i.save(R+"item/ultrahard_blade.png")

# Gas canister icon
i = icon()
rect(i,5,3,10,13,ST2); rect(i,6,3,9,13,ST1)
for y in range(3,14): i.putpixel((5,y),ST3); i.putpixel((10,y),ST3)
rect(i,5,6,10,7,BLUE); rect(i,5,9,10,9,ST3)
rect(i,6,1,9,2,ST3); i.putpixel((7,0),BRASS); i.putpixel((8,0),BRASS)
rect(i,5,13,10,14,ST3)
i.save(R+"item/gas_canister.png")
print("textures done")
