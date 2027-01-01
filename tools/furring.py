# The furring rails of the driver wall: their dots (attachment points), their pieces, and the side window opening they stop at.
# Exec'd by gen2.py (after shelfdata.py, which has the window's numbers) and by furrlist.py, so the maps, the tables and the cut list use one set of numbers.
# the main furring rails S1 to S8 are 1x4 laid flat: 3/4 thick and 3 1/2 wide (they were 1x2, 3/4 x 1 1/2); the window frame J1 to J4 and the nook frames V1 to V4 and cross pieces stay 1x2 (3/4 x 1 1/2)
STRIP_W, STRIP_T, FRAME_W = 3.5, .75, 1.5
# a spacer block: a 3 1/2 in cut off a 2x4, 3 1/2 out (3 5/8 with the glue); it stands up (1 1/2 along the wall x 3 1/2 up, grain up the face) on S5 and under the frames, and lies on its side (3 1/2 along x 1 1/2 up, grain along the wall) on S4 and S6 (see LYING); either way the furring rail's screw goes into side grain
SPC_W, SPC_H, SPC_D = 1.5, 3.5, 3.5
LYING = ('S4', 'S6')      # the blocks of S4 and S6 lie on their side (3 1/2 along the wall, 1 1/2 up) on the 1 1/2 in strips of steel (29 1/2 to 31 and 56 1/2 to 58 up): below S4's strip the steel stands 1 1/2 in off the body (23 1/4 to 29 1/2) and above S6's strip 3 in (58 up), so a 3 1/2 in tall block would overlap it
HT = {'S1': 3, 'S2': 12, 'S3': 21.25, 'S4': 30.25, 'S5': 43.5, 'S6': 57.25, 'S7': 66, 'S8': 76.75}   # center heights up from the floor (the furring rail is 3 1/2 in wide, so it runs 1 3/4 in either side of its center)
# THE DRIVER WALL AS BUILT (user, 2026-11-29: 'lets just redo the driver side where the cabinets will hang', 'S7 is now double wide from 57 to 63', answered 'Heights up off the floor'; S6 stays at 57 1/4 and S8 at 76 3/4; 'the cabinet hangs from S8'): driver S7 is one wide rail covering 57 to 63 up (center 60, 6 in tall, so it overlaps the top 2 in of S6, which runs 55 1/2 to 59). HT_D and WID_D are the driver side's center heights and rail widths; the passenger wall keeps HT and STRIP_W. The dots, the shims and the pieces of S7 are still the plan's (what is under the wide S7 was not given). FURR_D and FURR_DW in ia_elev.js are the same numbers, so change both
HT_D = dict(HT); HT_D['S7'] = 60
WID_D = {n: STRIP_W for n in HT}; WID_D['S7'] = 6
AP = {'S1': [6, 17.75, 31.25, 82.94, 98.9, 119.35, 139.95], 'S2': [15, 30.75, 40, 54, 62, 72, 80, 96, 104, 119.35, 139.95], 'S3': [22, 34, 46, 58, 70, 78, 99, 110, 122, 134, 146], 'S4': [13, 17.75, 31.25, 44.5, 58.6, 71.31, 82.94, 98.9, 114.94, 127.25, 139.75, 147], 'S5': [17.75, 31.25, 44.5, 58.6, 71.31, 82.94, 98.9, 114.94, 127.25, 139.75], 'S6': [10, 17.75, 31.25, 44.5, 58.6, 71.31, 82.94, 98.9, 114.94, 127.25, 139.75, 147], 'S7': [17.75, 31.25, 44.5, 58.6, 71.31, 82.94, 98.9, 114.94, 127.25, 139.75], 'S8': [10, 24, 36, 58.6, 76, 93, 98.9, 114, 127, 140]}
S4_TOP, S6_BOT = HT['S4'] + STRIP_W / 2, HT['S6'] - STRIP_W / 2      # the top edge of S4 (32) and the bottom edge of S6 (55 1/2): the bottom and top of the couch nook and of the counter nook frames
assert (S4_TOP, S6_BOT) == (CN_FLOOR, CN_OZ1)      # the nook's lining in shelfdata.py is between them: the floor on S4's top edge, the ceiling under S6
assert S4_TOP - STRIP_W <= CN_OZ0 <= S4_TOP, 'the covering\'s opening must start on S4, so its edge has a rail behind it'      # 29 5/8: 1/8 in over the lower band, which ends on S4 at 29 1/2
JAMB = 1.5                                  # the window opening is framed with a sill, a head and two jambs of the same 3/4 x 1 1/2 in furring rail
WL, WR = WIN_CX0 - JAMB, WIN_CX1 + JAMB     # the furring rails stop at the jambs
FR_Z0, FR_Z1 = WIN_CZ0 - JAMB, WIN_CZ1 + JAMB
WIN_STRIPS = [n for n, h in HT.items() if h + STRIP_W / 2 > FR_Z0 and h - STRIP_W / 2 < FR_Z1]   # the furring rails that cross the opening (S5 and S6)
for _n in WIN_STRIPS:
    AP[_n] = [x for x in AP[_n] if x < WL or x > WR]          # the dots inside the opening go
    if not any(x > WR for x in AP[_n]): AP[_n].append(147)    # the short piece past the window keeps one dot
SEG_D = {n: [(0, 154)] for n in HT}; SEG_D['S1'] = [(0, 42), (76, 154)]
for _n in WIN_STRIPS: SEG_D[_n] = [(0, WL), (WR, 154)]
# the nook behind the couch (driver side, 5 to 74 in): its two frames of 1x2 stand outside the opening, between S4 (its bottom edge) and S6 (its top edge); S5 is cut away from the rear frame to the front frame, so its dots there go
VFR_D = (('V5', CN_X0 - FRAME_W, CN_X0, S4_TOP, S6_BOT, True), ('V6', CN_X1, CN_X1 + FRAME_W, S4_TOP, S6_BOT, True))
SEG_D['S5'] = [(CN_X1 + FRAME_W, WL), (WR, 154)]
AP['S5'] = [x for x in AP['S5'] if x > CN_X1 + FRAME_W]
NOOK_BLK_D = [(nm, (x0 + x1) / 2, hh) for nm, x0, x1, b, t, sp in VFR_D for hh in ((39, 45, 51) if nm == 'V5' else (b + 5, (b + t) / 2, t - 5))]      # three blocks under each frame; V5's start at 39 so the lowest (37 1/4 to 40 3/4) clears the steel angle at x 3 to 6, which stands 1 1/2 in off the body up to 36 3/4
# the opening's frame, from the back mark and up from the floor: (name, x0, x1, z0, z1)
WIN_FRAME = [('J1 left jamb', WL, WIN_CX0, FR_Z0, FR_Z1), ('J2 right jamb', WIN_CX1, WR, FR_Z0, FR_Z1), ('J3 sill', WIN_CX0, WIN_CX1, FR_Z0, WIN_CZ0), ('J4 head', WIN_CX0, WIN_CX1, WIN_CZ1, FR_Z1)]
# three blocks under each piece of the frame: the jambs at the top, middle and bottom, the sill and the head at a third of the way along
FRAME_BLK = []
for _nm, _x0, _x1, _z0, _z1 in WIN_FRAME:
    if _z1 - _z0 > _x1 - _x0:   # a jamb
        FRAME_BLK += [(_nm[:2], (_x0 + _x1) / 2, _z) for _z in (_z0 + 3, (_z0 + _z1) / 2, _z1 - 3)]
    else:                      # the sill and the head
        FRAME_BLK += [(_nm[:2], _x0 + (_x1 - _x0) * _f, (_z0 + _z1) / 2) for _f in (1 / 6, .5, 5 / 6)]
# the passenger side, which has no window: the furring rails stop at the sliding door (104 in) and are cut away at the two nooks (S5 stops at the nook's two frames V1 and V2)
SEG_P = {'S1': [(0, 42), (76, 104)], 'S2': [(0, 104)], 'S3': [(0, 104)], 'S4': [(0, 104)], 'S5': [(0, SN_X0 - FRAME_W), (SN_X1 + FRAME_W, JNK_X0 - FRAME_W), (JNK_X1 + FRAME_W, 104)], 'S6': [(0, 104)], 'S7': [(0, 104)], 'S8': [(0, 154)]}
PAP = {'S1': [6, 17.75, 31.25, 82.94, 98.9], 'S2': [15, 30.75, 40, 54, 62, 72, 80, 96, 104], 'S3': [22, 34, 46, 58, 70, 78, 99], 'S4': [13, 17.75, 31.25, 44.5, 58.6, 71.31, 82.94, 98.9], 'S5': [2, 6.5, 31.25, 44.5, 58.6, 98.9], 'S6': [10, 17.75, 31.25, 44.5, 58.6, 71.31, 82.94, 98.9], 'S7': [x for x in AP['S7'] if x <= 104], 'S8': AP['S8']}
# the nook frames: (name, x0, x1, bottom, top, spacer?)
# the counter nook frames run from the top of S4 to the bottom of S6 (32 to 55 1/2); the nook is 72 to 90 now (user, 2027-01-01), so V3 (70 1/2 to 72) stands on the rib between P5 and P6 (69 5/8 to 73: no spacer, straight on the steel) and V4 (90 to 91 1/2) on pan P7 (84 5/8 to 93 1/4: with spacers); S5's dot at 71 5/16 went with the piece of S5 it was on (S5 now stops at V3)
VFR = (('V1', SN_X0 - FRAME_W, SN_X0, SN_Z0, SN_Z1, True), ('V2', SN_X1, SN_X1 + FRAME_W, SN_Z0, SN_Z1, True), ('V3', JNK_X0 - FRAME_W, JNK_X0, S4_TOP, S6_BOT, False), ('V4', JNK_X1, JNK_X1 + FRAME_W, S4_TOP, S6_BOT, True))
def VBLK_Z(b, t):
    """the three spacer blocks under a nook frame: 5 in in from each end, or closer in a short frame so that the blocks (3 1/2 in tall, standing up) keep 4 in between their centers (V1 and V2 are 14 1/4 in tall now: 44 1/8, 48 1/8, 52 1/8)"""
    i = min(5, (t - b) / 2 - 4)
    return (b + i, (b + t) / 2, t - i)
# where the long furring rails are joined (a furring rail over 96 in does not come in one stick); the joint sits on a dot
JOINT_D = {'S2': 80, 'S3': 78, 'S4': 71.25, 'S6': 71.25, 'S7': 71.25, 'S8': 76}      # S5 has no joint now: its piece next to the nook is 24 3/4 in long
JOINT_P = {'S2': 54, 'S3': 46, 'S4': 58.625, 'S6': 58.625, 'S7': 58.625, 'S8': 76}
def cut_pieces(seg, joint, dots):
    """every furring rail piece: (furring rail, letter, x0, x1, joined?, dots in the piece), in order from the back"""
    out = []
    for n in HT:
        pcs = []
        for x0, x1 in seg[n]:
            j = joint.get(n)
            if j and x0 < j < x1: pcs += [(x0, j, False), (j, x1, True)]
            else: pcs.append((x0, x1, False))
        for k, (x0, x1, after) in enumerate(pcs):
            joined = after or (k + 1 < len(pcs) and pcs[k + 1][2])
            d = [x for x in dots[n] if (x > x0 + .1 if after else x >= x0 - .1) and x <= x1 + .1]
            out.append((n, 'abc'[k] if len(pcs) > 1 else '', x0, x1, joined, d))
    return out
DRV_PIECES = cut_pieces(SEG_D, JOINT_D, AP)
PASS_PIECES = cut_pieces(SEG_P, JOINT_P, PAP)
DRV_BLOCKS = sum(len(AP[n]) for n in ('S4', 'S5', 'S6')) + len(FRAME_BLK) + len(NOOK_BLK_D)
PASS_BLOCKS = len(PAP['S4']) + sum(1 for x in PAP['S5'] if 31.25 <= x <= JNK_X0 - FRAME_W) + len(PAP['S6']) + 3 * 3      # S4, S5 (middle piece only), S6, and three under each of V1, V2 and V4 (V3 is straight on the steel)
DRV_SHIMS = len(AP['S7']) + len(AP['S8'])
PASS_SHIMS = len(PAP['S7']) + len(PAP['S8'])
# the totals for the cut list and the build guide
import math as _m
FRAME_LEN = {nm: max(z1 - z0, x1 - x0) for nm, x0, x1, z0, z1 in WIN_FRAME}
# the valve door's frame (passenger side, behind the shower wall, user 2026-11-02: one 4 x 8 PVC sheet with a small door for the valve): two short 1x2 jambs in the layer of the furring rails, with no spacer blocks (they are screwed to S4 and S5): VD1 the cab-side jamb (the hinge and the cab-side screws go into it) and VD2 a short piece under the nook frame V2 (the door's rear edge)
VDJ = (('VD1', VD_X1, VD_X1 + FRAME_W, VD_Z0, VD_Z1), ('VD2', SN_X1, SN_X1 + FRAME_W, VD_Z0, SN_Z0))
XPC = (('X1', SN_LEN), ('X4', JNK_LEN))      # the nook cross pieces: X1 under the shower nook (between V1 and V2) and X4 under the counter nook (between V3 and V4, top edge at 40: the nook's floor is 2 in over the countertop now; my addition, 2027-01-01); X2, the shower nook's top, is RETIRED (user, 2026-12-29: the nook is 41 to 55 1/4 and S6's bottom edge, 55 1/2, is 1/4 in over its top, so S6 is its ceiling) and so is X3, the counter nook's top (2027-01-01: the nook is 40 to 55, 1/2 in under S6's bottom edge, too little for a 1 1/2 in piece); the tags are not reused
NOOK_LEN = [t - b for nm, x0, x1, b, t, sp in VFR] + [l for nm, l in XPC] + [t - b for nm, x0, x1, b, t, sp in VFR_D] + [z1 - z0 for nm, x0, x1, z0, z1 in VDJ]
ALL_LENGTHS = [p[3] - p[2] for p in DRV_PIECES + PASS_PIECES] + list(FRAME_LEN.values()) + NOOK_LEN
N_PIECES = len(ALL_LENGTHS)
def pack_sticks(lengths, stick=96, kerf=.125):
    """first fit, longest first, onto 8 ft sticks with a saw kerf"""
    sticks = []
    for L in sorted(lengths, reverse=True):
        for i, s in enumerate(sticks):
            if s + L + kerf <= stick: sticks[i] = s + L + kerf; break
        else: sticks.append(L + kerf)
    return len(sticks)
MAIN_LENGTHS = [p[3] - p[2] for p in DRV_PIECES + PASS_PIECES]      # the 1x4 furring rails S1 to S8
SMALL_LENGTHS = list(FRAME_LEN.values()) + NOOK_LEN                   # the 1x2 window frame, nook frames and cross pieces
N_PIECES4, N_PIECES2 = len(MAIN_LENGTHS), len(SMALL_LENGTHS)
N_STICKS4, N_STICKS2 = pack_sticks(MAIN_LENGTHS), pack_sticks(SMALL_LENGTHS)
N_BUY4, N_BUY2 = _m.ceil(N_STICKS4 * 1.15), _m.ceil(N_STICKS2 * 1.15)
N_STICKS = N_STICKS4 + N_STICKS2
N_BUY = N_BUY4 + N_BUY2
TOT_BLOCKS = DRV_BLOCKS + PASS_BLOCKS
BLK_PER_STICK = int(96 // (SPC_D + .125))                                # blocks cut off one 8 ft 2x4 with a 1/8 in kerf
N_2X4 = _m.ceil(TOT_BLOCKS / BLK_PER_STICK * 1.1)
TOT_SHIMS = DRV_SHIMS + PASS_SHIMS
# the glossary of the three attachment marks, shown under the furring maps, the block chart and the wall map: one text so they cannot disagree
PAD_D = len(AP['S1']) + len(AP['S2']) + len(AP['S3'])
PAD_P = len(PAP['S1']) + len(PAP['S2']) + len(PAP['S3']) + 3 + sum(1 for x in PAP['S5'] if not 31.25 <= x <= JNK_X0 - FRAME_W)      # plus V3 (3 dots, straight on the steel) and the S5 pieces that sit straight on the steel
def marks_html():
    def ic(bar, mid, sp, dot=True):
        t = lambda x, y, txt, col, w=600, halo=True: f'<text x="{x}" y="{y}" text-anchor="{"middle" if x > 60 else "start"}" style="font-size:9.5px;font-weight:{w};fill:{col}' + (';paint-order:stroke;stroke:#fffdf6;stroke-width:2.4px;stroke-linejoin:round' if halo else '') + f'">{txt}</text>'
        return (f'<svg width="150" height="46" viewBox="0 0 150 46" style="margin-right:10px;flex:none;width:150px;max-width:150px;height:46px">'
                f'<rect x="1" y="18" width="148" height="20" fill="{bar}" stroke="#3E230B"/>' + mid + (f'<circle cx="104" cy="28" r="{3.2 if dot else 0}" fill="#fff" stroke="#3E230B" stroke-width="1.3"/>' if dot else '')
                + t(8, 31.5, 'furring rail', '#3E230B' if bar == '#D9A05B' else '#fff', 700, False) + t(104, 11, sp, '#3E230B') + '</svg>')
    pad = ic('#7A4A1E', '', 'no spacer: pad')
    blk = ic('#C7792A', '<rect x="97" y="14" width="14" height="28" fill="#5A2E0A" stroke="#fff" rx="1"/>', 'spacer: block')
    shim = ic('#D9A05B', '<rect x="95" y="20" width="18" height="16" fill="#F2D8A8" stroke="#5A2E0A" stroke-dasharray="2 1.5"/>', 'spacer: shim')
    li = 'style="display:flex;align-items:flex-start;gap:0;margin:0 0 8px"'
    return ('<div class="marks" style="border:1px solid #d9d5ca;border-radius:8px;padding:10px 14px;margin:12px 0;background:#fffdf6"><p style="margin:0 0 8px"><b>What the three kinds of attachment mark mean</b> (every white dot on the maps is a place where a <b>furring rail</b> is fixed to the van. A furring rail is one of the boards that run along the wall and carry the plywood: 1x4 for the eight main rows S1 to S8, 1x2 for the window and nook frames. What goes between the steel and the furring rail is a <b>spacer</b>, and there are three kinds):</p>'
            f'<div {li}>{pad}<div style="flex:1 1 0;min-width:0"><b>Adhesive pad (S1, S2, S3; also the S5 pieces and V3 that sit on flat steel): {PAD_D} on the driver wall, {PAD_P} on the passenger wall.</b> A plain white dot on a dark brown furring rail. The furring rail lies straight on the steel with no spacer. A patch of structural adhesive or VHB tape (about the size of a block\'s face, 1 1/2 x 3 1/2 in, is a good match) on solid steel, kept clear of the holes.</div></div>'
            f'<div {li}>{blk}<div style="flex:1 1 0;min-width:0"><b>Spacer block, 3 1/2 in (S4, S5, S6, the window frame, the nook frames V1, V2 and V4): {DRV_BLOCKS} on the driver wall, {PASS_BLOCKS} on the passenger wall, {TOT_BLOCKS} in all.</b> A dark rectangle with a small white dot on an orange striped furring rail. A 3 1/2 in cut of 2x4, 3 1/2 in out (3 5/8 with the glue or tape). On S4 and S6 it lies on its side, 3 1/2 along the wall by 1 1/2 up, on their 1 1/2 in strips of steel; on S5 and under the frames it stands up, 1 1/2 along the wall by 3 1/2 up (the window sill and head ones lie on their side too). It is glued to the steel, never screwed, and the furring rail is then glued and screwed to it.</div></div>'
            f'<div {li}>{shim}<div style="flex:1 1 0;min-width:0"><b>Thin shim (S7, S8): {DRV_SHIMS} on the driver wall, {PASS_SHIMS} on the passenger wall, {TOT_SHIMS} in all.</b> The mark is a light dashed square with a small white dot, on a light tan furring rail. S7 and S8 are ordinary 1x4 furring rails like the others; only what sits under them is different: a plywood square, 1 1/2 x 1 1/2 in, 1/4 in thick under S7 and 5/8 in under S8, glued to the steel: the steel up there is already about 3 1/2 in deep, so it only makes up the last 1/4 to 5/8 in.</div></div></div>')
