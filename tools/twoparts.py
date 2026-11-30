# C6: the two parts of the couch (user, 2026-11-29: 'The part with the gear on it or under it will be permanent. The couch base will sit on top and be removeable. Build that out and show me the parts of it'):
# an exploded drawing of what STAYS IN THE VAN (the gear base: the cabinet with the battery on the floor and the gear tray, the wall blocks) and what LIFTS OUT (the couch base: the frame, the deck with the gear lid, the hanging leaf), and the two parts lists.
# Exec'd by gen2.py after couchmod.py (the numbers are shelfdata.py's, the same as ia_core.js). Own helper names (_c6*) so they cannot clash with shelf.py's and couchmod.py's.
import math as _m6
_C6_S = 9.0; _C6_OX = 36; _C6_OY = 706; _C6_YM = 28
_C6_FRAME_DZ, _C6_LID_DZ, _C6_LEAF_DY = 24, 46, 16
_C6_DECK_DZ = 33                    # the deck is lifted off the rails so the rails show under it          # how far the parts are lifted or pulled out in the drawing
def _c6p(x, y, z): return (_C6_OX + _C6_S * (x + .40 * (_C6_YM - y)), _C6_OY - _C6_S * (z + .28 * (_C6_YM - y)))
def _c6shade(hexc, f):
    h = hexc.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    if f < 1: r, g, b = [int(c * f) for c in (r, g, b)]
    else: r, g, b = [int(c + (255 - c) * (f - 1)) for c in (r, g, b)]
    return f'#{r:02x}{g:02x}{b:02x}'
def _c6box(x0, x1, y0, y1, z0, z1, fill, dz=0, dy=0, ghost=False):
    z0 += dz; z1 += dz; y0 += dy; y1 += dy; P = _c6p
    front = [P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)]
    top = [P(x0, y1, z1), P(x1, y1, z1), P(x1, y0, z1), P(x0, y0, z1)]
    right = [P(x1, y1, z0), P(x1, y0, z0), P(x1, y0, z1), P(x1, y1, z1)]
    poly = lambda pts, col: '<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + (f'" fill="{col}" fill-opacity=".16" stroke="#2F5E9F" stroke-width="1.2" stroke-dasharray="6 4" stroke-linejoin="round"/>' if ghost else f'" fill="{col}" stroke="#2C2C2A" stroke-width="0.9" stroke-linejoin="round"/>')
    return poly(right, _c6shade(fill, .72)) + poly(top, _c6shade(fill, 1.25)) + poly(front, fill)
def _c6txt(x, y, s, sz=11, col='#2C2C2A', anchor='middle', w=400):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{sz}px;font-weight:{w};fill:{col};paint-order:stroke;stroke:#fff;stroke-width:3px">{s}</text>'
def _c6tag(x, y, t, col):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#fff" stroke="{col}" stroke-width="1.6"/>' + f'<text x="{x:.1f}" y="{y + 3.5:.1f}" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#2C2C2A">{t}</text>'

def _c6disc(x0, x1, cy, r, z0, fill, dz=0):
    # the half-moon backboard: a half disc standing in the plane x = const (flat edge down on z0), 3/4 in thick; seen from the right (x1) side, with the arc's top strip
    P = _c6p; n = 28; z0 += dz
    arc = lambda x: [P(x, cy + r * _m6.cos(_m6.pi * i / n), z0 + r * _m6.sin(_m6.pi * i / n)) for i in range(n + 1)]
    a0, a1 = arc(x0), arc(x1)
    poly = lambda pts, col: '<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" fill="{col}" stroke="#2C2C2A" stroke-width="0.9" stroke-linejoin="round"/>'
    out = ''.join(poly([a0[i], a1[i], a1[i + 1], a0[i + 1]], _c6shade(fill, 1.25)) for i in range(n))
    return out + poly(a1, fill)
_C6_PERM = '#B98A57'; _C6_REM = '#7FA6D6'; _C6_GEAR = '#E9A04B'; _C6_BLK = '#6B3C14'; _C6_BAT = '#4A6A8A'
_G = lambda k: BOARD[k]
_C6_FIRST = {'GB13'}          # drawn before the gear box's sides (it stands between them)
# (tag, group, x0, x1, y0, y1, z0, z1, fill, dz, dy, label offset (dx, dy) from the part's front-top-left corner)
_c6_parts = [
 ('', 'ghost', C0, C0 + 3, 0, CB_Y1 - 1, 0, 30, '#9A9A94', 0, 0, None),                                  # the closet's side (no tag)
 ('GB17', 'perm', BOX_X0 - 1.5, BOX_X0, 0, BOX_D, 0, .75, _C6_PERM, 0, 0, (-34, 10)),
 ('GB15', 'perm', BOX_X0, BOX_X0 + BOX_T, SIDE_NOTCH[0], BOX_D, 0, BOX_ZB, _C6_PERM, 0, 0, (-62, 8)),
 ('GB15', 'perm', BOX_X0, BOX_X0 + BOX_T, 0, SIDE_NOTCH[0], SIDE_NOTCH[1], BOX_ZB, _C6_PERM, 0, 0, None),
 ('GB15', 'perm', BOX_X1 - BOX_T, BOX_X1, SIDE_NOTCH[0], BOX_D, 0, BOX_ZB, _C6_PERM, 0, 0, (30, 20)),
 ('GB15', 'perm', BOX_X1 - BOX_T, BOX_X1, 0, SIDE_NOTCH[0], SIDE_NOTCH[1], BOX_ZB, _C6_PERM, 0, 0, None),
 ('GB13', 'perm', BAT[0], BAT[1], 7, 17, 0, 9.5, _C6_BAT, 0, 0, (-4, 20)),
 ('GB14', 'perm', BOX_X0, BOX_X1, 0, BOX_D, BOX_ZB, BOX_ZT, '#D6B27A', 0, 0, (-70, -30)),
 ('GB18', 'perm', CLEAT_X0, C0, CLEAT_Y0, CLEAT_Y1, CLEAT_Z0, CLEAT_Z1, '#C9A263', 0, 0, (46, -14)),
 ('GB10', 'perm', BLK_X[0] - BLK_W / 2, BLK_X[0] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, _C6_BLK, 0, 0, (-4, 22)),
 ('GB10', 'perm', BLK_X[1] - BLK_W / 2, BLK_X[1] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, _C6_BLK, 0, 0, None),
 ('GB10', 'perm', BLK_X[2] - BLK_W / 2, BLK_X[2] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, _C6_BLK, 0, 0, None),
 ('GB12', 'perm', INV['x0'], INV['x1'], INV['y0'], INV['y1'], BOX_ZT, BOX_ZT + INV['h'], '#7C8087', 0, 0, (-52, -40)),
 ('GB12', 'perm', BUS_R['x0'], BUS_R['x1'], BUS_R['y0'], BUS_R['y1'], BOX_ZT, BOX_ZT + BUS_R['h'], '#D93025', 0, 0, None),
 ('GB12', 'perm', BUS_K['x0'], BUS_K['x1'], BUS_K['y0'], BUS_K['y1'], BOX_ZT, BOX_ZT + BUS_K['h'], '#3A3A3A', 0, 0, None),
 ('GB12', 'perm', DC['x0'], DC['x1'], DC['y0'], DC['y1'], BOX_ZT, BOX_ZT + DC['h'], '#5A7FA8', 0, 0, None),
 ('GB12', 'perm', CHG['x0'], CHG['x1'], CHG['y0'], CHG['y1'], BOX_ZT, BOX_ZT + CHG['h'], '#7FA98A', 0, 0, None),
 ('GB12', 'perm', BRKR['x0'], BRKR['x1'], BRKR['y0'], BRKR['y1'], BOX_ZT, BOX_ZT + BRKR['h'], '#8E4FC0', 0, 0, None),
 # ---- the couch base: lifted
 ('RB1', 'rem', COUCH_X0, C0, 0, .75, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (-30, 4)),
 ('RB3', 'rem', COUCH_X0, C0, FR_Y - .75, FR_Y, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (60, 40)),
 ('RB4', 'rem', END_X[0], END_X[0] + .75, .75, FR_Y - .75, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (-34, -14)),
 ('RB4', 'rem', END_X[1], END_X[1] + .75, .75, FR_Y - .75, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, None),
 ('RB4', 'rem', CROSS_X[0], CROSS_X[0] + .75, .75, FR_Y - .75, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, None),
 ('RB4', 'rem', CROSS_X[1], CROSS_X[1] + .75, .75, FR_Y - .75, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, None),
 ('RB5', 'rem', POST_X[0], POST_X[0] + POST, POST_Y[0], POST_Y[1], 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, (-30, 10)),
 ('RB5', 'rem', POST_X[1], POST_X[1] + POST, POST_Y[0], POST_Y[1], 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, None),
 ('RB7', 'rem', COUCH_X0, LID_X0, 0, HS_Y0, DECK_U, DECK_T, '#9DBBE0', _C6_DECK_DZ, 0, (-42, -22)),
 ('RB7', 'rem', LID_X1, C0, 0, HS_Y0, DECK_U, DECK_T, '#9DBBE0', _C6_DECK_DZ, 0, None),
 ('RB7', 'rem', LID_X0, LID_X1, 0, LID_Y0, DECK_U, DECK_T, '#9DBBE0', _C6_DECK_DZ, 0, None),
 ('RB7', 'rem', LID_X0, LID_X1, LID_Y1, HS_Y0, DECK_U, DECK_T, '#9DBBE0', _C6_DECK_DZ, 0, None),
 ('RB15', 'rem', COUCH_X0, C0, HS_Y0, CB_Y1, DECK_U, DECK_T, '#6C93C4', _C6_DECK_DZ, 0, (-42, 8)),      # the hinge strip, the front rim of the deck
 ('RB8', 'rem', LID_X0, LID_X1, LID_Y0, LID_Y1, DECK_U, DECK_T, '#C5D8EE', _C6_LID_DZ, 0, (0, -8)),
 ('', 'rem', FSLOT_X0, FSLOT_X1, FSLOT_Y0, FSLOT_Y1, DECK_T, DECK_T + .06, '#2B2D31', _C6_LID_DZ, 0, None),      # the finger slot in the lid (drawn as a dark mark on its top)
 ('RB11', 'ghost', LEAF_X0, LEAF_X0 + LEAF_W, CB_Y1, CB_Y1 + .75, .25, DECK_U, '#6F96C8', 0, 0, (-18, 8)),
 ('RB18', 'rem', VENT_X0, VENT_X1, CB_Y1 + .12, CB_Y1 + .5, VENT_Z0, VENT_Z1, '#2B2D31', 0, 0, (20, 30)),
 ('RB19', 'disc', BB_X0, BB_X1, BB_Y0, BB_Y1, BB_Z0, BB_Z1, '#8DB1DC', _C6_DECK_DZ, 0, (-26, -26)),      # the half-moon backboard, glued to the deck at its rear end
 ('GB19', 'perm', STRAP_X[0] - .5, STRAP_X[0] + .5, STRAP_RING_Y - .5, STRAP_RING_Y + .5, 0, .5, '#2F6B4F', 0, 0, (30, 16)),       # the two floor rings (stay in the van)
 ('GB19', 'perm', STRAP_X[1] - .5, STRAP_X[1] + .5, STRAP_RING_Y - .5, STRAP_RING_Y + .5, 0, .5, '#2F6B4F', 0, 0, None),
 ('GB20', 'perm', STRAP_X[0] - .5, STRAP_X[0] + .5, 0, 1, STRAP_EYE_Z - .5, STRAP_EYE_Z + .3, '#2F6B4F', 0, 0, (-26, -18)),        # the two wall pad eyes on S3 (stay in the van)
 ('GB20', 'perm', STRAP_X[1] - .5, STRAP_X[1] + .5, 0, 1, STRAP_EYE_Z - .5, STRAP_EYE_Z + .3, '#2F6B4F', 0, 0, None),
 ('RB9', 'rem', STRAP_X[0] - STRAP_W / 2, STRAP_X[0] + STRAP_W / 2, 1, CB_Y1, DECK_T, DECK_T + .12, '#2F6B4F', _C6_DECK_DZ, 0, (-34, 30)),      # the two hold-down straps, unhooked: they ride up with the deck
 ('RB9', 'rem', STRAP_X[1] - STRAP_W / 2, STRAP_X[1] + STRAP_W / 2, 1, CB_Y1, DECK_T, DECK_T + .12, '#2F6B4F', _C6_DECK_DZ, 0, None),
 ('RB9', 'rem', STRAP_X[0] - STRAP_W / 2, STRAP_X[0] + STRAP_W / 2, CB_Y1 + .75, CB_Y1 + .87, .4, DECK_U, '#2F6B4F', _C6_DECK_DZ, 0, None),
 ('RB9', 'rem', STRAP_X[1] - STRAP_W / 2, STRAP_X[1] + STRAP_W / 2, CB_Y1 + .75, CB_Y1 + .87, .4, DECK_U, '#2F6B4F', _C6_DECK_DZ, 0, None),
]
for _k, (_lx0, _lx1, _ly0, _ly1) in enumerate(LEDGES):      # the four lid ledges, flat under the deck round the opening (they go with the deck)
    _c6_parts.append(('RB17', 'rem', _lx0, _lx1, _ly0, _ly1, DECK_U - LEDGE_T, DECK_U, '#9A6B3A', _C6_DECK_DZ, 0, (40, 40) if _k == 0 else None))
for _i in range(5):      # the five loose-pin hinges, on the underside of the deck edge (they go with the leaf)
    _hx = HINGE_C[_i]
    _c6_parts.append(('RB12', 'rem', _hx - HINGE_L / 2, _hx + HINGE_L / 2, HS_Y0, CB_Y1 + .1, DECK_U - .35, DECK_U + .05, '#2F2F2F', _C6_DECK_DZ, 0, (0, 0) if _i == 2 else None))

def _c6_svg():
    W, H = 1000, 790
    o = [f'<svg viewBox="0 0 {W} {H}" role="img"><title>The two parts of the couch: the gear base that stays in the van and the couch base that lifts out</title>']
    # floor and wall (the wall is behind: y = 0)
    for (x0, x1, y0, y1, z) in [(0, 80, 0, CB_Y1 + 4, 0)]:
        pts = [_c6p(x0, y1, z), _c6p(x1, y1, z), _c6p(x1, y0, z), _c6p(x0, y0, z)]
        o.append('<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + '" fill="#F3EFE4" stroke="#8A867A" stroke-width="1"/>')
    wall = [_c6p(0, 0, 0), _c6p(80, 0, 0), _c6p(80, 0, 70), _c6p(0, 0, 70)]
    o.append('<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in wall) + '" fill="#EDE8DA" fill-opacity=".55" stroke="#8A867A" stroke-width="1"/>')
    o.append(_c6txt(_c6p(1, 0, 66)[0], _c6p(1, 0, 66)[1], 'driver side wall (finished face)', 10.5, '#6B675C', 'start'))
    o.append(_c6txt(_c6p(1, CB_Y1 + 3, 0)[0], _c6p(1, CB_Y1 + 3, 0)[1] + 14, 'rear doors on the left, the closet on the right', 10.5, '#6B675C', 'start'))
    # the wheel well, under the back of the gear box
    o.append(_c6box(42, 76, 0, 7, 0, 7.5, '#D8B79A'))
    # assembly guides: dashed lines from the seat of each lifted part to where it is lifted
    gl = []
    def _guide(p0, p1): gl.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="#2F5E9F" stroke-width="1.1" stroke-dasharray="5 4"/>')
    for gx in (12, 40, 66):
        for gy in (1.5, FR_Y - 1.5): _guide(_c6p(gx, gy, DECK_U + _C6_FRAME_DZ), _c6p(gx, gy, DECK_U + _C6_DECK_DZ))
    for bx in BLK_X: _guide(_c6p(bx, .75, BR_Z0), _c6p(bx, .75, BR_Z0 + _C6_FRAME_DZ))
    for cy in CLEAT_DOWELS: _guide(_c6p(C0 - .375, cy, CLEAT_Z1), _c6p(C0 - .375, cy, CLEAT_Z1 + _C6_FRAME_DZ))
    for px in POST_X: _guide(_c6p(px + .75, POST_Y[1] - .75, 0), _c6p(px + .75, POST_Y[1] - .75, _C6_FRAME_DZ))
    _guide(_c6p((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_T + _C6_DECK_DZ), _c6p((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_T + _C6_LID_DZ))
    o.extend(gl)
    # the parts, far to near (the battery stands between the box's sides, so it goes first)
    order = sorted(range(len(_c6_parts)), key=lambda i: (0 if _c6_parts[i][0] in _C6_FIRST else 1, (_c6_parts[i][4] + _c6_parts[i][5]) / 2 + (_c6_parts[i][10] if _c6_parts[i][10] else 0), _c6_parts[i][6] + _c6_parts[i][9], _c6_parts[i][2]))
    for i in order:
        t, g, x0, x1, y0, y1, z0, z1, fill, dz, dy, lab = _c6_parts[i]
        if g == 'disc': o.append(_c6disc(x0, x1, BB_CY, BB_R, z0, fill, dz))
        elif g != 'ghost': o.append(_c6box(x0, x1, y0, y1, z0, z1, fill, dz, dy))
    for i in order:       # the leaf: drawn where it hangs, see-through, so it does not hide the box (it is the first thing to come off)
        t, g, x0, x1, y0, y1, z0, z1, fill, dz, dy, lab = _c6_parts[i]
        if g == 'ghost': o.append(_c6box(x0, x1, y0, y1, z0, z1, fill, dz, dy, True))
    # the tags
    for t, g, x0, x1, y0, y1, z0, z1, fill, dz, dy, lab in _c6_parts:
        if lab is None: continue
        ax, ay = _c6p(x1, BB_CY, z1 + dz) if g == 'disc' else _c6p(x0, y1 + dy, z1 + dz); tx, ty = ax + lab[0], ay + lab[1]
        col = '#2F5E9F' if g in ('rem', 'ghost', 'disc') else '#7A4A1E'
        o.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{col}" stroke-width="1"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="2.2" fill="{col}"/>')
        o.append(_c6tag(tx, ty, t, col))
    # the group captions
    o.append(_c6txt(640, 40, 'THE COUCH BASE: lifts straight up and out (nothing screwed)', 14, '#2F5E9F', 'middle', 700))
    o.append(_c6txt(640, 58, 'the frame, the deck with its backboard and gear lid, the hold-down straps, the hanging leaf (dashed: it comes off first) and the hinges', 11, '#2F5E9F', 'middle', 400))
    o.append(_c6txt(520, 750, 'THE GEAR BASE: stays in the van (the gear box and the gear on it, the battery under it, the wall blocks, the cleat on the closet)', 14, '#7A4A1E', 'middle', 700))
    o.append(_c6txt(520, 768, 'when the couch base is out, the gear and the battery are open from above', 11, '#7A4A1E', 'middle', 400))
    o.append('</svg>')
    return '\n'.join(o)

_C6_PERM_ROWS = [
 ('GB1 to GB9', 'retired (user, 2026-11-30)', 'the old two-panel cabinet: its two panels, floor cleats, tray, rails, lip, ledger, arms and beam ledgers', '', '', 'the numbers are not reused: the gear box (GB14 to GB17) replaced them'),
 ('GB10', 'Wall blocks', '2x2 (1 1/2 x 1 1/2 actual)', f'{fr8(BR_Z0)} long', f'3 (the middle one if needed)', f'stand on the floor against the wall at {BLK_X[0]}, {BLK_X[1]} and {BLK_X[2]} in, screwed through the planks into S1 and S2; the back rail rests on their tops'),
 ('GB11', 'Dowels', '3/8 x 1 in', '', '5', 'glued into the tops of the three wall blocks and the two in the cleat GB18, standing 1/2 in proud; the holes are in the couch base'),
 ('GB12', 'The gear on the plate', 'your real board', f'inverter {fr8(INV["x1"] - INV["x0"])} x {fr8(INV["y1"] - INV["y0"])}; DC-DC {fr8(DC["x1"] - DC["x0"])} x {fr8(DC["y1"] - DC["y0"])}; shore charger {fr8(CHG["x1"] - CHG["x0"])} x {fr8(CHG["y1"] - CHG["y0"])}', '6 pieces', 'the inverter, the red and black bus bars, the DC-DC charger, the shore charger and the 100 A breaker (from your photo, good to about 2 in); the TS-30, the AC panel and the fuse block are on the west side\'s outer face'),
 ('GB13', 'Battery', '21 x 10 x 9 1/2 in', f'{BAT[0]} to {BAT[1]} in along, 7 to 17 out', '1', f'on the floor under the plate, in front of the wheel well; {fr8(BOX_ZB - 9.5)} in under the plate'),
 ('GB14', 'Gear box top plate', '3/4 in plywood', f'{fr8(BOX_X1 - BOX_X0)} x {fr8(BOX_D)}', '1', f'{fr8(BOX_X0)} to {fr8(BOX_X1)} in along the wall, {fr8(BOX_ZB)} to {fr8(BOX_ZT)} in up; the board sits on it'),
 ('GB15', 'Gear box sides', '3/4 in plywood', f'{fr8(BOX_D)} x {fr8(BOX_ZB)}, with a {fr8(SIDE_NOTCH[0])} x {fr8(SIDE_NOTCH[1])} notch', '2', 'one under each end of the plate; the notch clears the wheel well; the east one stands against the closet\'s outside wall'),
 ('GB16', 'Corner strips', '3/4 x 3/4 in hardwood', f'{fr8(BOX_D)} long', '2', 'in the two inside corners where the sides meet the plate; not shown in the drawing; my suggestion'),
 ('GB17', 'Floor cleat', '3/4 x 1 1/2 in hardwood', f'{fr8(BOX_D)} long', '1', f'against the outside of the west side ({fr8(BOX_X0 - 1.5)} to {fr8(BOX_X0)} in), screwed to the side and down into the floor\'s ribs (user, 2026-11-30: "screwed to ribs"; find the ribs first)'),
 ('GB18', 'Cleat on the closet panel', '3/4 x 1 in hardwood', f'{fr8(CLEAT_Y1)} long', '1', f'on the closet\'s west face, its top {fr8(CLEAT_Z1)} in up; the east end of the couch base rests on it (two dowels in its top); glued (waterproof) and screwed to the closet\'s side panel with {CLEAT_SCREWS} #8 x 1 in screws every {CLEAT_SCREW_PITCH} in (HW25), 1/4 in into the panel, which is 1/2 in plywood (user, 2026-11-30), stopping short of the third drawer\'s slides inside; the glue line ({CLEAT_GLUE_SQIN:g} sq in) carries the load, the screws clamp it'),
 ('GB19', 'Floor rings for the hold-down straps', 'flush-mount recessed tie-down ring, 3/8 in, with a backing plate (my suggestion)', '', '2', f'in the floor {fr8(STRAP_RING_Y)} in out from the wall at {STRAP_X[0]:g} and {STRAP_X[1]:g} in along, just in front of the hanging leaf; bolted through the floor and the steel with a backing plate under it (HW26)'),
 ('GB20', 'Wall pad eyes for the hold-down straps', 'low-profile pad eye or D-ring, 3/8 in (my suggestion)', '', '2', f'on the driver wall {fr8(STRAP_EYE_Z)} in up at {STRAP_X[0]:g} and {STRAP_X[1]:g} in along, screwed through the plank into furring rail S3 (19 1/2 to 23 up) with two #10 x 2 in screws each (HW27); the seat cushion\'s back edge covers them'),
]
_C6_REM_ROWS = [
 ('RB1', 'Back rail', '3/4 x 3 1/2 in hardwood or plywood', f'{fr8(COUCH_LEN)} long', '1', f'full length, {fr8(BR_Z0)} to {fr8(DECK_U)} in up, on the wall blocks'),
 ('RB2', 'retired', 'the doubled back beam over the old cabinet', '', '', 'the number is not reused'),
 ('RB3', 'Front rail', '3/4 x 3 1/2 in, on edge', f'{fr8(COUCH_LEN)} long', '1', f'the whole length, under the deck, {fr8(HS_W)} in behind its front edge (behind the hinge strip RB15)'),
 ('RB4', 'End rails and cross rails', '3/4 x 3 1/2 in, on edge', f'{fr8(FR_Y - 1.5)} long', '4', f'between the back and front rails: an end rail at each end and a cross rail at {CROSS_X[0]:g} and {CROSS_X[1]:g} in; the east end rail rests on GB18'),
 ('RB5', 'Posts', '1 1/2 x 1 1/2 in hardwood, with a T-nut and a leveling foot', f'{fr8(BR_Z0 - 1)} long', '2', f'under the front rail at {COUCH_X0} and {fr16(POST_X[1])} in, {fr8(POST_Y[1] - FR_Y)} in proud of its face'),
 ('RB6', 'retired', 'the 3/4 x 1 rail across the old cabinet', '', '', 'the number is not reused'),
 ('RB7', 'Deck', '3/4 in plywood', f'{COUCH_LEN} x {fr8(HS_Y0)}', '4 pieces', f'around the {fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)} opening for the lid, with the hinge strip RB15 in front; glued and screwed to the rails'),
 ('RB8', 'Gear lid', '3/4 in plywood', f'{fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)}', '1', 'just sits on the four ledges RB17 in its opening, with a finger slot through it (1 1/2 x 5 in, its front edge 1 5/8 in behind the lid\'s front edge); about 10 lb'),
 ('RB9', 'Hold-down straps', 'cam-buckle strap 1 in wide with a hook at each end', f'about {_m6.ceil(STRAP_LEN + 18)} in long', '2', f'user, 2026-11-30: "show me". The frame only sits, so two straps hold it while driving: each hooks to a wall pad eye GB20 ({fr8(STRAP_EYE_Z)} up), runs across the deck under the seat cushion, over the deck\'s front edge and down the outside of the hanging leaf to a floor ring GB19; at {STRAP_X[0]:g} and {STRAP_X[1]:g} in along, between the hinges and clear of the leg slots, the vent and the lid. Undo them first when the couch comes out (they cannot stay on while the leaf comes off). My suggestion: places, sizes and hardware'),
 ('RB10', 'Cushions', 'foam, 5 in', 'seat 26 x 69; back 20 x 69', '2 (+ 2 pillows)', 'the seat cushion sits on the deck, the back cushion leans 12 degrees into the nook'),
 ('RB11', 'Leaf (hanging)', '3/4 in birch plywood', '20 x 68 3/4', '1', 'about 24 lb; hangs from the hinges under the hinge strip, stops 1/4 in off the floor; 4 leg slots'),
 ('RB12', 'Hinges', '3 1/2 in loose-pin butts, stainless', '', '5', 'one half screwed up into the underside of the hinge strip RB15, the other to the leaf; pull the pins and the leaf lifts off'),
 ('RB13', 'Legs', '3/8 x 1 1/4 in bar, 12 5/8 long, with a 7 3/4 in screw-out foot', '', '4', 'fold into the leaf\'s slots'),
 ('RB14', 'Leaf catches', 'turn buttons or magnets', '', '2', 'hold the leaf against the front while driving'),
 ('RB15', 'Hinge strip', '3/4 x 1 1/2 in hardwood', f'{COUCH_LEN} long', '1', f'the front rim of the deck (user, 2026-11-30: a blocking strip for the hinges), glued edge to edge to the plywood at {fr8(HS_Y0)} in out with biscuits, flush top and bottom; the five hinge halves screw up into it (#8 x 5/8 in); the leaf stays 20 in because the hinge line stays at the deck\'s underside'),
 ('RB16', 'retired', 'the two tie blocks under the strip over the old lid opening', '', '', 'the number is not reused: the front rail now runs the whole length behind the strip'),
 ('RB17', 'Lid ledges', '3/4 x 1 1/2 in hardwood, flat', f'two {fr8(LID_X1 - LID_X0 + 2 * LEDGE_T)} long, two {fr8(LID_Y1 - LID_Y0 - 2 * LEDGE_T)} long', '4', f'glued and screwed flat under the deck, centered on the lid opening\'s edges (3/4 in under the plywood, 3/4 in into the opening): the loose lid RB8 rests on them (my addition, 2026-11-30)'),
 ('RB18', 'Vent grille (in the leaf)', 'louvered register, 4 x 14 in opening, steel or aluminum', '4 x 14 opening (about 5 x 15 flange)', '1', f'in a {fr16(VENT_W)} x {fr16(VENT_H)} in opening in the leaf RB11, {fr16(VENT_X0)} to {fr16(VENT_X1)} in along and {fr16(VENT_Z0)} to {fr16(VENT_Z1)} up while it hangs ({fr8(VENT_DROP)} in under the hinge line), fitted from the inside face of the leaf (user, 2026-11-30: "The vent in the leaf"; the size and the place are mine)'),
 ('RB19', 'Backboard (half moon)', '3/4 in plywood, a half disc', f'{fr8(BB_Y1 - BB_Y0)} wide x {fr8(BB_R)} high', '1', f'user, 2026-11-30: "the backboard is half moon and prevents a pillow from falling between the couch and back door". Stands on the deck at its rear end ({fr8(BB_X0)} to {fr8(BB_X1)} in along, over the west end rail), as wide as the deck, flat edge down, so its top is {fr8(BB_Z1)} in up ({fr8(BB_ABOVE)} in over the seat cushion); glued to the deck and held by two steel mending plates HW24 on its rear face. Size, place and fixing are my suggestion; the cushions end against its face, so they are 3/4 in shorter; the handholds you will cut under it are not drawn'),
]
# ---- the hardware (user, 2026-11-29: 'add the hardware sizes'): the sizes come from the plan's own text (the C4 and C5 steps and the leaf paragraph); the counts are worked out from the part sizes above (about, buy 10 percent spare); the sizes marked 'my suggestion' are not in the plan
_c6c = lambda n: _m6.ceil(n)
_hw_strips = _c6c(BOX_D / 4) * 2                  # the two corner strips, a screw every 4 in
_hw_cleatbox = _c6c(BOX_D / 6)                    # the floor cleat to the west side, every 6 in
_hw_cleat_closet = CLEAT_SCREWS                   # the cleat on the closet panel, every 3 in (shelfdata.py)
_hw_east = 3                                      # the box's east side to the closet's 1/2 in panel from inside the box: #8 x 1 in (3/4 in side + 1 in = 1/4 in into the panel; anything longer would come out inside the closet)
_hw_s8_114_stays = _hw_strips + _hw_cleatbox
_hw_s8_1 = _hw_cleat_closet + _hw_east                  # #8 x 1 in into the closet's 1/2 in panel: the cleat's nine and the box's east side's three
_hw_box = _c6c(BOX_D / 4) * 2                     # plate down into the two sides every 4 in (#8 x 1 5/8, into the 3/4 in side's top edge)
_hw_floor = 5                                     # the box's floor cleat into the subfloor
_hw_blocks = 4 * 3
_hw_bisc = _c6c(COUCH_LEN / 6)                    # #20 biscuits every 6 in along the whole hinge strip
_hw_deck = _c6c(COUCH_LEN / 8) * 2 + _c6c((FR_Y - 1.5) / 8) * 4 + _c6c(2 * ((LID_X1 - LID_X0 + 2 * LEDGE_T) + (LID_Y1 - LID_Y0 - 2 * LEDGE_T)) / 6)      # every 8 in down into the back and front rails and the four short ones, and every 6 in up into the four lid ledges
_hw_rails = 4 * 2 * 2                             # two #8 x 2 1/2 in at each end of the four short rails
_C6_HW_ROWS = [
 ('HW1', 'Wood screw #8 x 3 in', 'wall blocks into the furring rails', f'{_hw_blocks}', 'stays', 'my estimate, 4 a block (two into S1 and two into S2) through the block and the planks, in pilot holes; 8 if the middle block is left out'),
 ('HW2', 'Wood screw #10 x 2 in', 'the box\'s floor cleat down into the floor\'s ribs', f'{_hw_floor}', 'stays', 'user, 2026-11-30: "screwed to ribs"; about 5, my estimate: find the ribs first (a stud finder or a test hole); if they are bare steel use self-tapping or self-drilling screws of the same size through the floor, with a little sealant in each hole'),
 ('HW3', 'Wood screw #8 x 1 1/4 in', 'gear base joints', f'{_hw_s8_114_stays}', 'stays', f'the two corner strips {_hw_strips} (every 4 in) and the floor cleat to the west side {_hw_cleatbox} (every 6 in); the screws into the closet\'s panel are #8 x 1 in (HW25)'),
 ('HW4', 'Wood screw #8 x 1 1/4 in', 'deck to the rails, and the lid ledges to the deck', f'{_hw_deck}', 'lifts out', 'every 8 in down into the back and front rails and the four short rails, and every 6 in up through the four lid ledges RB17 into the deck'),
 ('HW5', 'retired', 'the screws of the old 3/4 x 1 rail under the deck', '', '', 'the number is not reused'),
 ('HW6', 'Wood screw #8 x 2 1/2 in', 'end and cross rail joints', f'{_hw_rails}', 'lifts out', 'two at each end of each of the four short rails RB4 (or pocket screws), with glue'),
 ('HW7', 'Pocket-hole screw #8 x 1 1/4 in, fine thread (my suggestion)', 'posts to the front rail', '4', 'lifts out', 'two for each post, drilled up from the post\'s back face into the rail\'s bottom edge, with glue: the deck, rails and posts are one permanent piece (user, 2026-11-30: "the deck can be put on permanent to the legs"); it replaces my earlier #8 x 2 in, which had no way in'),
 ('HW8', 'Pan head screw #10 x 3/4 in with washer (my suggestion)', 'gear units down through their mounting ears', '12', 'stays', 'about 4 for each of the inverter, the DC-DC charger and the shore charger; the real length depends on the ears and the 3/4 in plate; bus bars and breaker take their own standoffs'),
 ('HW9', 'Dowel 3/8 x 1 in', 'locating the couch base', '5', 'stays', 'glued into the tops of the three wall blocks and the two in the cleat GB18, 1/2 in proud; the holes (3/8 in, 3/4 in deep) are in the underside of the couch base'),
 ('HW10', 'T-nut 1/4-20 and leveling foot 1/4-20', 'the two posts', '2 + 2', 'lifts out', 'the foot adds about 1 in below the post and screws out a little more to level'),
 ('HW11', 'Loose-pin butt hinge 3 1/2 x 3 1/2 in, stainless', 'the leaf', '5', 'lifts out', 'one half screwed up into the underside of the hinge strip RB15, the other on the leaf; 14 3/4 in apart, centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end of the leaf (diagram C3); the leaf stops 1/4 in off the floor'),
 ('HW12', 'Wood screw #8 x 5/8 in', 'hinge screws', '40', 'lifts out', 'in every hole, four a hinge leaf (5 hinges x 2 leaves x 4)'),
 ('HW13', 'Hairpin clip or set screw', 'one for each hinge pin', '5', 'lifts out', 'so a pin cannot walk out while driving'),
 ('HW14', 'Stainless pin 1/4 in, about 3 in long (my suggestion)', 'the leg pivots', '4', 'lifts out', 'through the leaf either side of each 1 1/2 in slot, 3 in from the free edge (the plan puts the pivot there); 3 in long = the slot plus the 3/4 in plywood either side: check against the real slot'),
 ('HW15', 'Threaded foot: 3/8 in stud, 7 3/4 in screw-out, with a rubber pad', 'the four legs', '4', 'lifts out', 'the stud screws into the end of the 3/8 x 1 1/4 in bar; longer than a usual leveling foot turns out (about 5 in): a threaded rod with a pad, or a two-piece leg'),
 ('HW16', 'Ball catch or magnet', 'holds each leg up in its slot', '4', 'lifts out', 'with a stop at the slot end so the leg cannot pass vertical'),
 ('HW17', 'Turn button (about 1 1/2 in, my suggestion)', 'the two leaf catches', '2', 'lifts out', 'on the two front posts (my suggestion); the hold-downs are now straps (HW21)'),
 ('HW18', 'Wood glue (waterproof) and construction adhesive', 'glued joints; the wall blocks', '1 bottle + 1 tube', 'both', 'glue on every rail joint, the corner strips and the hinge strip; a bead of adhesive on the back of each wall block'),
 ('HW19', 'Cable clamps and adhesive-lined heat shrink', 'the gear and battery cables', 'as needed', 'stays', 'tied along the plate and the sides; the battery cables keep a service loop'),
 ('HW20', 'Biscuit #20 (my suggestion)', 'the joint of the hinge strip to the deck plywood', f'{_hw_bisc}', 'lifts out', f'every 6 in along the {COUCH_LEN} in strip (it meets plywood the whole way; the front piece of the deck is in front of the lid opening); with waterproof glue; dowels 3/8 x 1 1/2 in do the same job'),
 ('HW21', 'Cam-buckle strap 1 in x about 6 ft, with a hook at each end (my suggestion)', 'the two hold-down straps RB9', '2', 'lifts out', f'about {_m6.ceil(STRAP_LEN)} in between the hooks (wall pad eye to floor ring, over the deck and down the leaf), so a 6 ft strap leaves the buckle and a tail; they unhook from GB20 and GB19 first when the couch comes out'),
 ('HW22', 'Wood screw #8 x 1 5/8 in', 'the gear box', f'{_hw_box}', 'stays', f'down through the 3/4 in plate into the top edge of each side every 4 in ({_c6c(BOX_D / 4) * 2}); the three that fix the east side to the closet\'s panel are #8 x 1 1/4 (HW3)'),
 ('HW23', 'Pan head screw #6 x 5/8 in (my suggestion)', 'the vent grille in the leaf', '4', 'lifts out', 'through the grille\'s flange holes into the inside face of the leaf (3/4 in plywood), in pilot holes; the flange is on the inside face, so no screw shows from the aisle'),
 ('HW24', 'Flat steel mending plate 1 1/2 x 6 in, zinc, with eight #8 x 5/8 in screws (my suggestion)', 'the backboard RB19', '2', 'lifts out', f'on its rear (door side) face at {BB_PLATE_Y[0]:g} and {BB_PLATE_Y[1]:g} in out from the wall, each straddling the joint with the west end rail: 4 screws, two into the plywood above the deck (22 1/4 and 23 1/4 up) and two into the rail\'s face below (18 3/4 and 19 3/4 up); the screws are counted with the #8 x 5/8 in of HW12'),
 ('HW25', 'Wood screw #8 x 1 in', 'the cleat on the closet\'s panel, and the box\'s east side to it', f'{_hw_s8_1}', 'stays', f'{_hw_cleat_closet} through the cleat every {CLEAT_SCREW_PITCH} in and {_hw_east} through the box\'s east side (user, 2026-11-30: the closet\'s side panel is 1/2 in plywood): 3/4 in wood + 1 in screw = 1/4 in into the panel, stopping 1/4 in short of its inside face; countersunk, in pilot holes; the glue (HW18) carries the load'),
 ('HW26', 'Flush-mount recessed tie-down ring 3/8 in, with a backing plate and two 1/4 in bolts (my suggestion)', 'the two floor rings GB19', '2', 'stays', 'bolted through the floor and the steel with the backing plate under it; the ring folds flat so nothing stands up in the aisle'),
 ('HW27', 'Low-profile pad eye 3/8 in, or a D-ring with a base, and two #10 x 2 in screws each (my suggestion)', 'the two wall pad eyes GB20', '2 + 4', 'stays', 'screwed through the plank into furring rail S3 (19 1/2 to 23 up), the heads of the screws in the rail\'s middle; the strap\'s hook closes on it'),
]
_C6_HW_TOTALS = [
 ('#8 x 3 in', f'{_hw_blocks}', '0'), ('#10 x 2 in', f'{_hw_floor}', '0'), ('#8 x 1 1/4 in', f'{_hw_s8_114_stays}', f'{_hw_deck}'), ('#8 x 1 in', f'{_hw_s8_1}', '0'), ('#8 x 1 5/8 in', f'{_hw_box}', '0'),
 ('#8 x 2 1/2 in', '0', f'{_hw_rails}'), ('#8 x 1 1/4 in pocket-hole, fine thread', '0', '4'), ('#8 x 5/8 in', '0', '48'), ('#10 x 3/4 in pan head with washer', '12', '0'),
 ('dowel 3/8 x 1 in', '5', '0'), ('1/4-20 T-nut', '0', '2'), ('1/4-20 leveling foot', '0', '2'), ('3 1/2 in loose-pin hinge', '0', '5'), ('hairpin clip or set screw', '0', '5'),
 ('1/4 in stainless pin, 3 in', '0', '4'), ('7 3/4 in threaded foot with pad', '0', '4'), ('ball catch or magnet', '0', '4'), ('turn button', '0', '2'), ('#6 x 5/8 in pan head', '0', '4'), ('4 x 14 in louvered grille (RB18)', '0', '1'), ('#20 biscuit', '0', f'{_hw_bisc}'),
 ('cam-buckle strap 1 in x 6 ft with hooks', '0', '2'), ('recessed floor ring 3/8 in with backing plate', '2', '0'), ('wall pad eye 3/8 in (and 4 #10 x 2 in)', '2', '0'), ('mending plate 1 1/2 x 6 in', '0', '2'),
]
_C6_JOINTS = [
 ('the back rail RB1 on the wall blocks GB10', 'rests on their tops; a dowel in each block top fits a hole in the rail'),
 ('the east end rail RB4 on the cleat GB18', 'rests on it; two dowels in the cleat fit holes in the rail'),
 ('the deck RB7, the rails RB1, RB3 and RB4 and the posts RB5', 'PERMANENT: glued and screwed (the posts glued and pocket-screwed to the front rail): one piece that lifts out; nothing to take apart'),
 ('the posts RB5 on the floor', 'the leveling feet'),
 ('the couch base and the gear box GB14 to GB17', 'they do not touch: the deck is 3 1/4 in over the tallest unit'),
 ('the lid RB8 in the deck', 'sits in its opening, 1/8 in clear all round, on the four ledges RB17 under the deck'),
 ('the leaf RB11 on the deck', 'five loose-pin hinges RB12: pull the pins to take it off'),
 ('held down for driving', 'two cam-buckle straps RB9: wall pad eye GB20, across the deck, down the leaf, floor ring GB19; nothing is screwed to the base'),
 ('the backboard RB19 on the deck', 'glued to the deck over the west end rail and held by two mending plates HW24 on its rear face: it is part of the one piece that lifts out'),
]
def _c6tot(b, c):
    try: return str(int(b) + int(c))
    except ValueError: return f'{b} and {c}'
def _c6_rows(rows):
    return ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in rows)
def _c6_html():
    th = '<tr><th>Tag</th><th>Part</th><th>Material</th><th>Size (in)</th><th>Qty</th><th>Notes</th></tr>'
    return ('<h3>Driver side: the two parts, what stays and what lifts out</h3>\n<div class="wide">' + _c6_svg() + '</div>\n'
     '<p>The part with the gear on it or under it is <b>permanent</b> (user, 2026-11-29): since 2026-11-30 it is the <b>gear box</b>, a top plate on two plywood sides with the inverter, the bus bars, the DC-DC charger, the shore charger and the breaker on top, the TS-30, the AC panel and the fuse block on its west face, and the battery on the floor under it; with the three wall blocks and the cleat on the closet\'s west face it stays in the van whatever happens to the couch. The <b>couch base</b> is <b>removable</b>: the frame (a ladder of rails), the deck with the gear lid in it, the hanging leaf and its hinges, and the cushions. It stands on the wall blocks, two posts and the cleat, and <b>does not touch the box</b>; nothing joins the two parts, and dowels stop the base sliding, so it lifts straight up. With the base out, the whole gear box is open from above; with it in, the gear is reached through the lid in the deck. The drawing is made from the plan\'s own numbers: the base is lifted '+str(_C6_FRAME_DZ)+' in, the lid '+str(_C6_LID_DZ)+' in, and the hanging leaf is drawn see-through where it hangs (it comes off first); dashed lines show where each part goes back. The parts of the gear base are numbered GB10 to GB18 (GB1 to GB9 belonged to the old cabinet and are retired) and the parts of the couch base RB1 to RB18 (RB2, RB6 and RB16 are retired, RB17 the lid ledges and RB18 the vent grille are new); numbers are never reused, and the hardware is HW1 to HW23 (HW5 is retired).</p>\n'
     '<h4>The gear base: stays in the van (GB)</h4>\n<table>' + th + _c6_rows(_C6_PERM_ROWS) + '</table>\n'
     '<h4>The couch base: lifts out (RB)</h4>\n<table>' + th + _c6_rows(_C6_REM_ROWS) + '</table>\n'
     '<h4>The hardware (HW)</h4>\n<p>Sizes are the plan\'s (the C4 and C5 steps and the leaf paragraph); counts are worked out from the part sizes, so they are about, and ten percent spare is sensible. Rows marked \'my suggestion\' are not in the plan: check them against the real parts.</p>\n<table><tr><th>Tag</th><th>Item and size</th><th>Where</th><th>Qty</th><th>Goes with</th><th>Notes</th></tr>' + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in _C6_HW_ROWS) + '</table>\n'
     '<h4>What to buy: the hardware by size</h4>\n<table><tr><th>Size</th><th>Gear base (stays)</th><th>Couch base (lifts out)</th><th>Total</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{_c6tot(b, c)}</td></tr>' for a, b, c in _C6_HW_TOTALS) + '</table>\n'
     '<h4>How the two parts meet</h4>\n<table><tr><th>Joint</th><th>How</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in _C6_JOINTS) + '</table>\n'
     '<p><b>Taking the couch base out:</b> unhook the two hold-down straps, take the cushions off, pull the five hinge pins and lift the leaf off (about 33 lb), lift the lid out (about 10 lb), then two people lift the whole couch base (the frame, the deck and the half-moon backboard, about 40 lb) straight up and out of the rear doors, one with a hand in the handhold under the backboard (the handholds are not drawn) and the other in the lid opening. Setting it back is the same in reverse.</p>\n')

_h = open((ROOT + '/sides.html')).read()
assert '<h2>2. Passenger side</h2>' in _h
_h = _h.replace('<h2>2. Passenger side</h2>', _c6_html() + '<h2>2. Passenger side</h2>', 1)
open((ROOT + '/sides.html'), 'w').write(_h)
