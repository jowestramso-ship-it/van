# C6: the two parts of the couch (user, 2026-11-29: 'The part with the gear on it or under it will be permanent. The couch base will sit on top and be removeable. Build that out and show me the parts of it'):
# an exploded drawing of what STAYS IN THE VAN (the gear base: the gear box with the battery on the floor) and what LIFTS OUT (the couch base: the frame, the deck with the gear lid, the hanging leaf), and the two parts lists.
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
 ('GB21', 'perm', SOCK_X0, SOCK_X1, SOCK_Y0, SOCK_Y1, 0, SOCK_T, '#C9A263', 0, 0, (46, -14)),
 ('RB20', 'rem', BLK_X[0] - BLK_W / 2, BLK_X[0] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, (-30, 22)),      # the three back legs: legs of the couch base now (user, 2026-12-01), screwed to the wall, they lift out with it
 ('RB20', 'rem', BLK_X[1] - BLK_W / 2, BLK_X[1] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, None),
 ('RB20', 'rem', BLK_X[2] - BLK_W / 2, BLK_X[2] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, None),
 ('GB12', 'perm', INV['x0'], INV['x1'], INV['y0'], INV['y1'], BOX_ZT, BOX_ZT + INV['h'], '#7C8087', 0, 0, (-52, -40)),
 ('GB12', 'perm', BUS_R['x0'], BUS_R['x1'], BUS_R['y0'], BUS_R['y1'], BOX_ZT, BOX_ZT + BUS_R['h'], '#D93025', 0, 0, None),
 ('GB12', 'perm', BUS_K['x0'], BUS_K['x1'], BUS_K['y0'], BUS_K['y1'], BOX_ZT, BOX_ZT + BUS_K['h'], '#3A3A3A', 0, 0, None),
 ('GB12', 'perm', DC['x0'], DC['x1'], DC['y0'], DC['y1'], BOX_ZT, BOX_ZT + DC['h'], '#5A7FA8', 0, 0, None),
 ('GB12', 'perm', CHG['x0'], CHG['x1'], CHG['y0'], CHG['y1'], BOX_ZT, BOX_ZT + CHG['h'], '#7FA98A', 0, 0, None),
 ('GB12', 'perm', BRKR['x0'], BRKR['x1'], BRKR['y0'], BRKR['y1'], BOX_ZT, BOX_ZT + BRKR['h'], '#8E4FC0', 0, 0, None),
 # ---- the couch base: lifted
 ('RB1', 'rem', COUCH_X0, C0, 0, RAIL_T, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (-30, 4)),
 ('RB3', 'rem', COUCH_X0, C0, FR_Y - RAIL_T, FR_Y, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (60, 40)),
 ('RB4', 'rem', END_X[0], END_X[0] + RAIL_T, RAIL_T, FR_Y - RAIL_T, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (-34, -14)),
 ('RB4', 'rem', END_X[1], END_X[1] + RAIL_T, RAIL_T, FR_Y - RAIL_T, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, None),
 ('RB4', 'rem', CROSS_X[0], CROSS_X[0] + RAIL_T, RAIL_T, FR_Y - RAIL_T, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, None),
 ('RB4', 'rem', CROSS_X[1], CROSS_X[1] + RAIL_T, RAIL_T, FR_Y - RAIL_T, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, None),
 ('RB5', 'rem', POST_X[0], POST_X[0] + POST, POST_Y[0], POST_Y[1], 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, (-30, 10)),
 ('RB5', 'rem', POST_X[1], POST_X[1] + POST, POST_Y[0], POST_Y[1], 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, None),
 ('RB5', 'rem', POST_X[2], POST_X[2] + POST, POST_Y[0], POST_Y[1], 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, None),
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
]
for _k, ((_lx0, _lx1, _ly0, _ly1), _lh) in enumerate(zip(LEDGES, LEDGE_H)):      # the four lid ledges: front and west flat under the deck, back and east on edge on the rails' faces (they go with the deck)
    _c6_parts.append(('RB17', 'rem', _lx0, _lx1, _ly0, _ly1, DECK_U - _lh, DECK_U, '#9A6B3A', _C6_DECK_DZ, 0, (40, 40) if _k == 0 else None))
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
    for bx in BLK_X: _guide(_c6p(bx, .75, 0), _c6p(bx, .75, _C6_FRAME_DZ))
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
    o.append(_c6txt(640, 40, 'THE COUCH BASE: lifts straight up and out once the back legs\' wall screws are out', 14, '#2F5E9F', 'middle', 700))
    o.append(_c6txt(640, 58, 'the frame, the three back legs, the deck with its backboard and gear lid, the hanging leaf (dashed: it comes off first) and the hinges', 11, '#2F5E9F', 'middle', 400))
    o.append(_c6txt(520, 750, 'THE GEAR BASE: stays in the van (the gear box and the gear on it, the battery under it, the floor socket for the east post)', 14, '#7A4A1E', 'middle', 700))
    o.append(_c6txt(520, 768, 'when the couch base is out, the gear and the battery are open from above', 11, '#7A4A1E', 'middle', 400))
    o.append('</svg>')
    return '\n'.join(o)

_C6_PERM_ROWS = [
 ('GB1 to GB9', 'retired (user, 2026-11-30)', 'the old two-panel cabinet: its two panels, floor cleats, tray, rails, lip, ledger, arms and beam ledgers', '', '', 'the numbers are not reused: the gear box (GB14 to GB17) replaced them'),
 ('GB10', 'retired (user, 2026-12-01)', 'the three wall blocks', '', '', 'the number is not reused: they are now the back legs of the couch base, RB20, screwed to the wall furring rails'),
 ('GB11', 'retired (user, 2026-12-12)', 'the two dowels in the closet cleat', '', '', 'the number is not reused: the cleat on the closet was dropped for the floor socket GB21'),
 ('GB12', 'The gear on the plate', 'your real board', f'inverter {fr8(INV["x1"] - INV["x0"])} x {fr8(INV["y1"] - INV["y0"])}; DC-DC {fr8(DC["x1"] - DC["x0"])} x {fr8(DC["y1"] - DC["y0"])}; shore charger {fr8(CHG["x1"] - CHG["x0"])} x {fr8(CHG["y1"] - CHG["y0"])}', '6 pieces', 'the inverter, the red and black bus bars, the DC-DC charger, the shore charger and the 100 A breaker (from your photo, good to about 2 in); the TS-30, the AC panel and the fuse block are on the west side\'s outer face'),
 ('GB13', 'Battery', '21 x 10 x 9 1/2 in', f'{BAT[0]} to {BAT[1]} in along, 7 to 17 out', '1', f'on the floor under the plate, in front of the wheel well; {fr8(BOX_ZB - 9.5)} in under the plate'),
 ('GB14', 'Gear box top plate', '3/4 in plywood', f'{fr8(BOX_X1 - BOX_X0)} x {fr8(BOX_D)}', '1', f'{fr8(BOX_X0)} to {fr8(BOX_X1)} in along the wall, {fr8(BOX_ZB)} to {fr8(BOX_ZT)} in up; the board sits on it'),
 ('GB15', 'Gear box sides', '3/4 in plywood', f'{fr8(BOX_D)} x {fr8(BOX_ZB)}, with a {fr8(SIDE_NOTCH[0])} x {fr8(SIDE_NOTCH[1])} notch', '2', 'one under each end of the plate; the notch clears the wheel well; the east one stands against the closet\'s outside wall'),
 ('GB16', 'Corner strips', '3/4 x 3/4 in hardwood', f'{fr8(BOX_D)} long', '2', 'in the two inside corners where the sides meet the plate; not shown in the drawing; my suggestion'),
 ('GB17', 'Floor cleat', '3/4 x 1 1/2 in hardwood', f'{fr8(BOX_D)} long', '1', f'against the outside of the west side ({fr8(BOX_X0 - 1.5)} to {fr8(BOX_X0)} in), screwed to the side and down into the floor\'s ribs (user, 2026-11-30: "screwed to ribs"; find the ribs first)'),
 ('GB18', 'retired (user, 2026-12-12)', 'the cleat on the closet panel', '', '', 'the number is not reused: the east end of the couch base no longer rests on the closet; the east front post stands in the floor socket GB21'),
 ('GB19', 'retired (user, 2026-12-01)', 'floor rings for the hold-down straps', '', '', 'the number is not reused: the straps were dropped when the back legs were screwed to the wall'),
 ('GB20', 'retired (user, 2026-12-01)', 'wall pad eyes for the hold-down straps', '', '', 'the number is not reused: the straps were dropped when the back legs were screwed to the wall'),
 ('GB21', 'Floor socket for the east post', f'3/4 in hardwood block, {fr8(SOCK_W)} x {fr8(SOCK_W)} in', f'{fr8(SOCK_HOLE)} in round hole', '1', f'(user, 2026-12-12: "a way to contain the front leg next to the cabinet to the ground"; my design, nothing tested) on the floor against the closet\'s west face ({fr8(SOCK_X0)} to {fr8(SOCK_X1)} in along, {fr8(SOCK_Y0)} to {fr8(SOCK_Y1)} out), centered under the east post RB5 ({fr8(SOCK_CX)} along, {fr8(SOCK_CY)} out); the hole goes right through the block and the post\'s leveling foot (base {fr8(POST_FOOT_BASE)} in) stands in it on the floor, so the post cannot slide; screwed down with {SOCK_SCREWS} #10 x 2 in screws (HW2) in the four corners of the block, into the floor\'s ribs; lift the base straight up and the foot comes out of the hole'),
]
_C6_REM_ROWS = [
 ('RB1', 'Back rail', '2x4 pine (1 1/2 x 3 1/2 in actual), on edge', f'{fr8(COUCH_LEN)} long', '1', f'full length, {fr8(BR_Z0)} to {fr8(DECK_U)} in up, on the wall blocks'),
 ('RB2', 'retired', 'the doubled back beam over the old cabinet', '', '', 'the number is not reused'),
 ('RB3', 'Front rail', '2x4 pine (1 1/2 x 3 1/2 in actual), on edge', f'{fr8(COUCH_LEN)} long', '1', f'the whole length, under the deck, {fr8(HS_W)} in behind its front edge (behind the hinge strip RB15)'),
 ('RB4', 'End rails and cross rails', '2x4 pine (1 1/2 x 3 1/2 in actual), on edge', f'{fr8(RAIL_SHORT)} long', '4', f'between the back and front rails: an end rail at each end and a cross rail at {CROSS_X[0]:g} and {CROSS_X[1]:g} in along the wall ({CROSS_X[0]-COUCH_X0:g} and {CROSS_X[1]-COUCH_X0:g} in from the west end of the board, measured to each rail\'s west face); the east end rail rests on GB18'),
 ('RB5', 'Posts', '1 1/2 x 1 1/2 in hardwood, with a 3/8-16 T-nut and a heavy-duty leveling foot', f'{fr8(BR_Z0 - 1)} long', '3', f'under the front rail at {COUCH_X0}, {fr16(POST_X[1])} and {fr16(POST_X[2])} in (the last at the east front corner in front of the gear box: user, 2026-12-01), {fr8(POST_Y[1] - FR_Y)} in proud of its face'),
 ('RB6', 'retired', 'the 3/4 x 1 rail across the old cabinet', '', '', 'the number is not reused'),
 ('RB7', 'Deck', '3/4 in plywood', f'{COUCH_LEN} x {fr8(HS_Y0)}', '4 pieces', f'around the {fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)} opening for the lid, with the hinge strip RB15 in front; glued and screwed to the rails'),
 ('RB8', 'Gear lid', '3/4 in plywood', f'{fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)}', '1', 'just sits on the four ledges RB17 in its opening, with a finger slot through it (1 1/2 x 5 in, its front edge 1 5/8 in behind the lid\'s front edge); about 10 lb'),
 ('RB9', 'retired (user, 2026-12-01)', 'the hold-down straps (and, before them, the hold-downs)', '', '', 'the number is not reused: the base is attached to the van by the back legs\' wall screws (RB20)'),
 ('RB10', 'Cushions', 'foam, 5 in', 'seat 26 x 69; back 20 x 69', '2 (+ 2 pillows)', 'the seat cushion sits on the deck, the back cushion leans 12 degrees into the nook'),
 ('RB11', 'Leaf (hanging)', '3/4 in birch plywood', '19 1/2 x 68 3/4', '1', 'about 24 lb; hangs from the hinges under the hinge strip, stops 1/4 in off the floor; a plain slab, no slots (user, 2026-12-01: the four legs lie on its back)'),
 ('RB12', 'Hinges', '3 1/2 in loose-pin butts, stainless', '', '5', 'one half screwed up into the underside of the hinge strip RB15, the other to the leaf; the hinges\' own pins are not used: two stainless rods (HW13) go through the knuckles instead, the long one through hinges 1 to 3 and the short one through hinges 4 and 5; pull the two rods and the leaf lifts off'),
 ('RB13', 'Legs (pine)', '1x2 pine, 3/4 x 1 1/2 in as sold (user, 2026-12-01: wood legs; 2026-12-03: 1x2), with a short leveling foot', f'{LEG_CUT:g} long ({fr16(LEG_BAR)} below the pin), foot about {LEG_FOOT:g}', '4', 'lie FLAT on the back of the leaf along the free edge on the brackets RB21 and drop by gravity once the leaf is level (user, 2026-12-01: \'go ahead and change the plan to this\'); 1/4 in hole 3/8 in from the rounded top end; used as it comes (nothing to rip or plane); straight, knot-free pine; legs 1, 2 and 3 fold east, leg 4 west'),
 ('RB14', 'Leaf catches', 'two blocks, each two 2 in pieces of 1x2 hardwood glued face to face (1 1/2 x 1 1/2 x 2 in), with a pot magnet HW17', '', '2', 'user, 2026-12-04: the leaf hangs about 1 3/4 in in front of the posts, so a turn button cannot reach it (it was turn buttons or magnets). One block on the front face of the west post and one on the east post, centered 12 in up (11 to 13), glued and screwed with two #8 x 1 1/4 in screws each; each magnet catches a 1 1/2 in steel plate on the leaf\'s back face, so the leaf is pulled against the blocks and held there while driving (the blocks stand about 3/16 in short of the plates until the magnets pull them in; my suggestion)'),
 ('RB15', 'Hinge strip', '3/4 x 1 1/2 in hardwood', f'{COUCH_LEN} long', '1', f'the front rim of the deck (user, 2026-11-30: a blocking strip for the hinges), glued edge to edge to the plywood at {fr8(HS_Y0)} in out and held with {len(HS_SCREW_X)} screws from its front face (HW33), flush top and bottom; the five hinge halves screw up into it (#8 x 5/8 in); the leaf stays 19 1/2 in because the hinge line stays at the deck\'s underside'),
 ('RB16', 'retired', 'the two tie blocks under the strip over the old lid opening', '', '', 'the number is not reused: the front rail now runs the whole length behind the strip'),
 ('RB17', 'Lid ledges', '3/4 x 1 1/2 in hardwood', f'two {fr8(LID_X1 - LID_X0 + LEDGE_T)} long, two {fr8(LID_Y1 - LID_Y0 - 2 * LEDGE_T)} long', '4', f'the loose lid RB8 rests on them (my addition, 2026-11-30). The front and west ledges lie flat under the deck, centered on the opening\'s edges (3/4 in under the plywood, 3/4 in into the opening); the back and east ledges (since the rails are 2x4, 2026-12-02: the opening\'s back and east edges are the rails\' faces) stand on edge against the back rail\'s front face and the east end rail\'s west face, 3/4 in proud and 1 1/2 in tall, screwed into the rail (HW34)'),
 ('RB18', 'Vent grille (in the leaf)', 'louvered register, 4 x 12 in opening, steel or aluminum, no screw holes (user, 2026-12-05)', '4 x 12 opening (measure the flange and the depth of the one you have)', '1', f'in a {fr16(VENT_W)} x {fr16(VENT_H)} in opening in the leaf RB11, {fr16(VENT_X0)} to {fr16(VENT_X1)} in along and {fr16(VENT_Z0)} to {fr16(VENT_Z1)} up while it hangs ({fr8(VENT_DROP)} in under the hinge line), fitted from the inside face of the leaf (user, 2026-11-30: "The vent in the leaf"; the size and the place are mine)'),
 ('RB19', 'Backboard (half moon)', '3/4 in plywood, a half disc', f'{fr8(BB_Y1 - BB_Y0)} wide x {fr8(BB_R)} high', '1', f'user, 2026-11-30: "the backboard is half moon and prevents a pillow from falling between the couch and back door". Stands on the deck at its rear end ({fr8(BB_X0)} to {fr8(BB_X1)} in along, over the west end rail), as wide as the deck, flat edge down, so its top is {fr8(BB_Z1)} in up ({fr8(BB_ABOVE)} in over the seat cushion); glued to the deck and held by two steel mending plates HW24 on its rear face. Size, place and fixing are my suggestion; the cushions end against its face, so they are 3/4 in shorter; the handholds you will cut under it are not drawn'),
 ('RB20', 'Back legs (the old wall blocks)', '2x2 (1 1/2 x 1 1/2 in actual) hardwood, with a 3/8-16 T-nut and a heavy-duty 3/8-16 leveling foot', f'{fr8(BR_Z0 - 1)} long', '3 (the middle one if needed)', f'user, 2026-12-01: "the three wall blocks are what I mean, instead of wall blocks, they\'ll be legs that I will screw into the furring strip on the wall. I\'ll unscrew it if the couch needs to be removed". Under the back rail at {BLK_X[0]}, {BLK_X[1]} (if needed) and {BLK_X[2]} in, against the wall, glued to the rail\'s bottom edge and pocket-screwed like the posts RB5 (HW7); part of the base. Each is screwed through the planks into the furring rails S1 (3 up) and S2 (12 up) with 4 #8 x 3 in screws (HW1): that attaches the base to the van and stops it moving; unscrew them to take the couch out'),
 ('RB21', 'Leg brackets (two pieces of angle each)', f'1 x 1 x 1/8 in angle, aluminum (hardware store) or stainless (user, 2026-12-04: "go ahead with B"; my suggestion, check it against the real parts; see the Bracket 3D page)', f'8 pieces, each {fr16(BRK_EAR_W)} long, the upright trimmed to {fr16(BRK_EAR_H)} tall; {BRK_STOCK_FT} ft of angle', '4 brackets (8 pieces)', f'one bracket for each leg RB13, two pieces with the feet outward screwed to the back of the leaf RB11 at the pins (x = {", ".join(fr16(x) for x in LEG_X)}; {fr8(LEG_U[0])} and {fr8(LEG_U[1])} in in from the free edge), the uprights {fr16(BRK_GAP)} in apart; {fr16(BRK_SPAN_U)} in across, foot tip to foot tip; the pin bolt is {fr16(LEG_PIN_DROP)} in under the leaf and a second bolt {fr16(BRK_STOP_OFF)} in beside it is the stop at 90 degrees (HW14); every load on a leg pushes the bracket into the leaf'),
 ('RB22', 'The cord set', 'low-stretch cord 1/8 in, a wood knob, a cam cleat and the ring eyes (HW29 to HW32)', f'about {ftin(sum(CORD_CUT) + CORD_PULL_CUT)} of cord', '1', f'one cord from each leg\'s foot (tied with the leg standing) through its ring eye in the corridor {fr8(CORR_U)} in in from the free edge, east to the turn-around eye at {fr16(CORD_X)} in and back to the knob (tied together, {fr8(CORD_X - CORD_J0)} in west of the turn-around eye at rest); a pull cord from the knob through the cam cleat at {fr16(CCL_X)} in and the tail eye at {fr16(CORD_TAIL_X)} in to a stopper knot; pull the knob {CORD_PULL} in west to fold all four legs, lift the cord out of the cleat to drop them (user, 2026-12-01: everything from the hallway at the east end; the rigging steps with pictures are in step 12 of the Couch base steps, user 2026-12-06)'),
]
# ---- the hardware (user, 2026-11-29: 'add the hardware sizes'): the sizes come from the plan's own text (the C4 and C5 steps and the leaf paragraph); the counts are worked out from the part sizes above (about, buy 10 percent spare); the sizes marked 'my suggestion' are not in the plan
_c6c = lambda n: _m6.ceil(n)
_hw_strips = _c6c(BOX_D / 4) * 2                  # the two corner strips, a screw every 4 in
_hw_cleatbox = _c6c(BOX_D / 6)                    # the floor cleat to the west side, every 6 in
_hw_sock = SOCK_SCREWS                            # the floor socket for the east post, one #10 x 2 in screw in each corner (shelfdata.py)
_hw_east = 3                                      # the box's east side to the closet's 1/2 in panel from inside the box: #8 x 1 in (3/4 in side + 1 in = 1/4 in into the panel; anything longer would come out inside the closet)
_hw_s8_114_stays = _hw_strips + _hw_cleatbox
_hw_s8_1 = _hw_east                               # #8 x 1 in into the closet's 1/2 in panel: only the box's east side's three
_hw_box = _c6c(BOX_D / 4) * 2                     # plate down into the two sides every 4 in (#8 x 1 5/8, into the 3/4 in side's top edge)
_hw_floor = 5 + _hw_sock                          # the box's floor cleat into the subfloor, and the floor socket's four
_hw_blocks = 4 * 3
_hw_hs = len(HS_SCREW_X)                          # #8 x 2 1/2 in screws through the hinge strip's front face into the plywood edge, between the hinge halves (shelfdata.py HS_SCREW_X; they replaced the #20 biscuits, user 2026-12-02: no biscuit joiner)
_hw_deck = _c6c(COUCH_LEN / 8) * 2 + _c6c(RAIL_SHORT / 8) * 4 + _c6c((LID_X1 - LID_X0 + LEDGE_T) / 6) + _c6c((LID_Y1 - LID_Y0 - 2 * LEDGE_T) / 6)      # every 8 in down into the back and front rails and the four short ones, and every 6 in up through the two flat lid ledges (front and west) into the deck
_hw_ledge_edge = _c6c((LID_X1 - LID_X0 + LEDGE_T) / 6) + _c6c((LID_Y1 - LID_Y0 - 2 * LEDGE_T) / 6)      # the back and east ledges, on edge on the rails' faces: #8 x 1 1/2 in every 6 in
_hw_rails = 4 * 2 * 2                             # two #8 x 3 in at each end of the four short rails (through a 1 1/2 in rail into the end grain of the next: 1 1/2 in in)
_C6_HW_ROWS = [
 ('HW1', 'Wood screw #8 x 3 in', 'the back legs RB20 into the furring rails S1 and S2', f'{_hw_blocks}', 'both', 'user, 2026-12-01: they screw the legs to the wall and unscrew them to take the couch out; 4 a leg (two into S1 at 3 up and two into S2 at 12 up) through the leg and the 3/8 in planks, in pilot holes, 1/2 in either side of the leg\'s middle; 8 if the middle leg is left out; the holes in S1 and S2 stay'),
 ('HW2', 'Wood screw #10 x 2 in', 'the box\'s floor cleat and the floor socket GB21 down into the floor\'s ribs', f'{_hw_floor}', 'stays', 'user, 2026-11-30: "screwed to ribs"; about 5, my estimate: find the ribs first (a stud finder or a test hole); if they are bare steel use self-tapping or self-drilling screws of the same size through the floor, with a little sealant in each hole; 5 for the box\'s floor cleat and 4 for the floor socket GB21 (one in each corner of the block)'),
 ('HW3', 'Wood screw #8 x 1 1/4 in', 'gear base joints', f'{_hw_s8_114_stays}', 'stays', f'the two corner strips {_hw_strips} (every 4 in) and the floor cleat to the west side {_hw_cleatbox} (every 6 in); the screws into the closet\'s panel are #8 x 1 in (HW25)'),
 ('HW4', 'Wood screw #8 x 1 1/4 in', 'deck to the rails, and the flat lid ledges to the deck', f'{_hw_deck}', 'lifts out', 'every 8 in down into the back and front rails and the four short rails (a screw through the 3/4 in plywood bites 1/2 in into a 1 1/2 in rail), and every 6 in up through the front and west lid ledges RB17 into the deck'),
 ('HW5', 'retired', 'the screws of the old 3/4 x 1 rail under the deck', '', '', 'the number is not reused'),
 ('HW6', 'Wood screw #8 x 3 in', 'end and cross rail joints', f'{_hw_rails}', 'lifts out', 'two at each end of each of the four short rails RB4, through the back or front rail (1 1/2 in) into the end grain (1 1/2 in in; the rails are 2x4 since 2026-12-02, they were #8 x 2 1/2 in into 3/4 in rails), or pocket screws, with glue'),
 ('HW7', 'Pocket-hole screw #8 x 2 1/2 in, fine thread (my suggestion)', 'the posts to the front rail and the back legs to the back rail', '12', 'lifts out', 'two for each of the three posts and the three back legs, drilled up from the leg\'s face at about 15 degrees (a pocket-hole jig set for 1 1/2 in stock makes the angled pocket; 2 1/2 in is the screw for 1 1/2 in stock, a 1 1/4 in screw would barely reach the rail; user, 2026-12-04: "so these screws are put in at an angle?") into the rail\'s bottom edge, with glue: the deck, rails and posts are one permanent piece (user, 2026-11-30: "the deck can be put on permanent to the legs"); it replaces my earlier #8 x 2 in, which had no way in'),
 ('HW8', 'Pan head screw #10 x 3/4 in with washer (my suggestion)', 'gear units down through their mounting ears', '12', 'stays', 'about 4 for each of the inverter, the DC-DC charger and the shore charger; the real length depends on the ears and the 3/4 in plate; bus bars and breaker take their own standoffs'),
 ('HW9', 'retired (user, 2026-12-12)', 'the two dowels that located the east end of the couch base on the closet cleat', '', '', 'the number is not reused: the cleat is gone, the floor socket GB21 holds the east post'),
 ('HW10', 'T-nut 3/8-16 and heavy-duty leveling foot 3/8-16 (a kit of 4 with T-nuts)', 'the three posts and the three back legs', '6 + 6', 'lifts out', 'user, 2026-12-03: "I\'m using these Adjustable Leveling Feet ... Support 1320 LBs, T-Nut Kit 3/8-16 Thread, Large Base - 4 Pack, Black" (it was 1/4-20): the listings give a base about 1 3/8 in across and about 1/2 in thick (so it sits inside the 1 1/2 in post and the back legs still stand flat against the wall) and a height of about 3/4 to 1 3/4 in, so the foot adds about 1 in below the leg and screws out or in to level; the stem length and the T-nut barrel were not in the listings: drill the hole to the barrel (about 7/16 in); two 4-packs make the 6 (5 without the middle back leg); the folding leaf legs keep the small 1/4-20 feet (HW15)'),
 ('HW11', 'Loose-pin butt hinge 3 1/2 x 3 1/2 in, stainless', 'the leaf', '5', 'lifts out', 'one half screwed up into the underside of the hinge strip RB15, the other on the leaf; 14 3/4 in apart, centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end of the leaf (diagram C3); the leaf stops 1/4 in off the floor'),
 ('HW12', 'Wood screw #8 x 5/8 in', 'hinge screws', '40', 'lifts out', 'in every hole, four a hinge leaf (5 hinges x 2 leaves x 4)'),
 ('HW13', f'Hinge rods: 1/4 in stainless steel rod (my suggestion; user, 2026-12-02: "a couple long rods that go through more than one hinge", "one can pull out one way and the other the other way"), cut about {fr8(ROD_W_L)} in and about {fr8(ROD_E_L)} in long, each with a 90 degree bend {fr8(ROD_HANDLE)} in long at its pulling end', 'the five hinges, in place of their own loose pins', '2', 'lifts out', f'the LONG rod ({fr8(ROD_W_X0)} to {fr8(ROD_W_X1)} in along) goes through hinges 1 to 3 and pulls out toward the rear doors (it must slide {fr8(ROD_W_PULL)} in to clear them, so its tail sticks out behind the van); the SHORT rod ({fr8(ROD_E_X0)} to {fr8(ROD_E_X1)} in along) goes through hinges 4 and 5 and pulls out toward the closet, {fr8(ROD_E_PULL)} in along the front of the closet (the hinge axis is about 1 1/8 in in front of its face and about 20 in up: check the closet\'s drawer pulls clear it); one 6 ft rod makes both, or buy two 4 ft; the bend is the handle and stops the rod going further in; a shaft collar HW36 on the inner end stops it sliding out; the diameter must match the pin hole of the hinges bought (measure their own pin: 1/4 in is common, 3/16 and 5/16 exist); mount the hinges with the rods already through all the knuckles so they line up; the hinges\' own pins are kept as spares'),
 ('HW14', 'Stainless bolt 1/4-20 x 2 1/4 in with a nyloc nut (my suggestion)', 'the leg pins and the leg stops in the brackets RB21', '8', 'lifts out', 'one pin through each bracket\'s two uprights and its leg (snug but not tight, so the leg swings freely) and one stop beside it on the side away from the fold; 1/4 in holes through both uprights drilled together, 1/2 in up from the foot; the uprights are 1.81 in apart outside, so a 2 in bolt is too short; check the length against the real parts'),
 ('HW15', 'Leveling foot, ready-made, with a wood-screw stem (about 1/4 in across, 1 in long) and a base 3/4 in across or smaller (my suggestion; user, 2026-12-03: "Im not using the t-nut anymore", "The leaf legs, I\'ll use feet that screw into wood")', 'the four legs', '4', 'lifts out', f'screwed straight into a 3/16 in pilot hole 1 in deep in the leg\'s bottom end (match it to the foot\'s thread; it leaves about 1/4 in of pine each side of the 3/4 in leg), a drop of epoxy on the thread, shoulder against the end; it sticks out about {LEG_FOOT:g} in, SET ONCE with the leaf level with the foot\'s own adjuster (it lies along the leaf when folded, so nothing needs turning each time); its base must be 3/4 in across or smaller or it would poke into the leaf when the leg folds; the leg\'s weight pushes the foot into the wood, so do not drag the leg sideways by its foot; a small screw eye in the side of the leg takes the cord (HW29); check against the real parts'),
 ('HW16', 'retired (user, 2026-12-01)', 'the ball catches that held each leg up in its slot', '', '', 'the number is not reused: the legs lie on the back of the leaf and the cord (RB22) holds them folded'),
 ('HW17', 'Pot magnet 1 in, about 40 lb pull (my suggestion)', 'the two leaf catches RB14', '2', 'lifts out', 'epoxied flush in a 1 in x 1/4 in recess in the face of each block; the strike plate is a 1 1/2 in square cut from a zinc mending plate (304 stainless is not magnetic), screwed to the leaf\'s back face with two #6 x 1/2 in screws, directly in front of the magnet (12 in above the floor, at 5 3/4 and 72 1/2 in along the wall)'),
 ('HW18', 'Wood glue (waterproof) and construction adhesive', 'glued joints', '1 bottle + 1 tube', 'both', 'glue on every rail joint, the legs, the corner strips and the hinge strip; the adhesive is for the lid ledges (nothing is glued to the wall: the back legs are screwed to it)'),
 ('HW19', 'Cable clamps and adhesive-lined heat shrink', 'the gear and battery cables', 'as needed', 'stays', 'tied along the plate and the sides; the battery cables keep a service loop'),
 ('HW20', 'retired (user, 2026-12-02)', 'the #20 biscuits for the hinge strip', '', '', 'the number is not reused: no biscuit joiner, so the strip is held by glue and the screws HW33 instead'),
 ('HW21', 'retired (user, 2026-12-01)', 'the cam-buckle hold-down straps', '', '', 'the number is not reused: the straps were dropped when the back legs were screwed to the wall'),
 ('HW22', 'Wood screw #8 x 1 5/8 in', 'the gear box', f'{_hw_box}', 'stays', f'down through the 3/4 in plate into the top edge of each side every 4 in ({_c6c(BOX_D / 4) * 2}); the three that fix the east side to the closet\'s panel are #8 x 1 1/4 (HW3)'),
 ('HW23', 'Construction adhesive, polyurethane, or 2-part epoxy (my suggestion)', 'the vent grille in the leaf', '1 tube', 'lifts out', 'a bead on the inside face of the leaf round the opening, the grille\'s flange pressed on and taped until it cures (user, 2026-12-05: the register has no screw holes; it was four #6 x 5/8 pan head screws); the flange is on the inside face, so nothing shows from the aisle and nothing is proud on the sleeping surface; the grille\'s body must be no deeper than the 3/4 in plywood'),
 ('HW24', 'Flat steel mending plate 1 1/2 x 6 in, zinc, with eight #8 x 5/8 in screws (my suggestion)', 'the backboard RB19', '2', 'lifts out', f'on its rear (door side) face at {BB_PLATE_Y[0]:g} and {BB_PLATE_Y[1]:g} in out from the wall, each straddling the joint with the west end rail: 4 screws, two into the plywood above the deck (22 1/4 and 23 1/4 up) and two into the rail\'s face below (18 3/4 and 19 3/4 up); the screws are counted with the #8 x 5/8 in of HW12'),
 ('HW25', 'Wood screw #8 x 1 in', 'the box\'s east side to the closet\'s panel', f'{_hw_s8_1}', 'stays', f'{_hw_east} through the box\'s east side from inside the box (user, 2026-11-30: the closet\'s side panel is 1/2 in plywood): 3/4 in wood + 1 in screw = 1/4 in into the panel, stopping 1/4 in short of its inside face; countersunk, in pilot holes (the closet cleat that used to take nine more is gone, 2026-12-12)'),
 ('HW26', 'retired (user, 2026-12-01)', 'the flush floor rings for the straps', '', '', 'the number is not reused: the straps were dropped when the back legs were screwed to the wall'),
 ('HW27', 'retired (user, 2026-12-01)', 'the wall pad eyes for the straps', '', '', 'the number is not reused: the straps were dropped when the back legs were screwed to the wall'),
 ('HW28', 'Stainless pan head screw #6 x 1/2 in (my suggestion)', 'the leg brackets RB21 to the back of the leaf', '16', 'lifts out', f'two in each foot (four in each bracket), centered on the foot ({fr16(BRK_FOOT / 2)} in out from the upright), {fr16(BRK_SCREW_X[0])} and {fr16(BRK_SCREW_X[1])} in from the fold-side end; {BRK_FOOT_HOLE} in clearance holes in the foot, {BRK_SCREW_PILOT} in pilot holes in the plywood; 3/8 in into the 3/4 in plywood, so nothing comes through to the sleeping face'),
 ('HW29', 'Ring eyes, small stainless (about 3/8 in ring), and small screw eyes', 'the cord: six ring eyes in the corridor, the tail eye and four screw eyes in the sides of the legs', '11 (buy 13)', 'lifts out', f'ring eyes at x = {", ".join(fr16(e) for e in EYES_X)} in (the last is the turn-around eye, legs 3 and 4 share the fifth), the tail eye at {fr16(CORD_TAIL_X)} in for the pull cord (a small eye next to the fourth, 3/8 in, my suggestion) and a screw eye in the side of each leg, {fr8(LEG_EYE_UP)} in above the end of the wood, on the face toward the corridor (user, 2026-12-06: an eye in the end grain would hit the floor before the foot; a screw in the side grain also holds better); rings or tiny pulleys keep the friction low, so a 6 oz leg can pull the cord back through them (not tested); the turn-around eye is a bigger ring, about 5/8 in, because eight strands (four cords going and coming back) pass through it; the other five are about 3/8 in (found on the Cord 3D page)'),
 ('HW30', 'Cam cleat, small (for 1/8 in cord)', 'the knob\'s pull cord', '1', 'lifts out', f'on the back of the leaf at {fr16(CCL_X)} in along and {fr8(CORR_U)} in in from the free edge, 2 screws #6 x 1/2 (HW28); lets the cord run west when you pull and grips it when it tries to run back'),
 ('HW31', 'Wood ball or bead, about 1 1/2 in', 'the knob', '1', 'lifts out', 'with a 3/8 in hole, where the four cords and the pull cord are tied in one double overhand knot against its west face (five strands through the hole); the pull cord runs through the cam cleat and the tail eye and has a figure-eight stopper knot just west of the tail eye'),
 ('HW32', 'Low-stretch cord, 1/8 in (polyester or Dyneema)', 'the four leg cords and the pull cord', f'about {ftin(sum(CORD_CUT) + CORD_PULL_CUT)}', 'lifts out', f'cut lengths (my estimate, they include 12 in of knots and adjustment): leg 1 {ftin(CORD_CUT[0])}, leg 2 {ftin(CORD_CUT[1])}, leg 3 {ftin(CORD_CUT[2])}, leg 4 {ftin(CORD_CUT[3])}, pull cord {ftin(CORD_PULL_CUT)}; a low-stretch cord, or the stretch eats the 14 in pull'),
 ('HW33', 'Wood screw #8 x 2 1/2 in (my suggestion)', 'the hinge strip RB15 to the deck plywood', f'{_hw_hs}', 'lifts out', f'replaces the biscuits (user, 2026-12-02: no biscuit joiner): straight back from the strip\'s front (aisle) face, through its 1 1/2 in and 1 in into the plywood\'s front edge, centered in the {fr8(HS_T)} in thickness ({fr8(HS_SCREW_Z - DECK_U)} in up from the underside), countersunk in a 1/8 in pilot hole in the plywood with a 5/32 in clearance hole through the strip so it draws up tight; at {", ".join(fr8(x - COUCH_X0) for x in HS_SCREW_X)} in from the rear end, in the gaps between the hinge halves (none in line with a hinge screw); with waterproof glue on the joint; dowels 3/8 x 1 1/2 in or pocket-hole screws from the strip\'s underside would also do'),
 ('HW34', 'Wood screw #8 x 1 1/2 in (my suggestion)', 'the back and east lid ledges to the rails', f'{_hw_ledge_edge}', 'lifts out', 'through each of the two on-edge ledges RB17 (back and east) into the face of the rail behind it, every 6 in, from the opening side, in pilot holes, countersunk, with glue (the ledge is 3/4 thick, so the screw bites 3/4 in into the 1 1/2 in rail)'),
 ('HW35', 'retired (user, 2026-12-02)', 'the screw eyes for the quick-release pins\' lanyards', '', '', 'the number is not reused: the quick-release pins were replaced by two rods the same day'),
 ('HW36', 'Set-screw shaft collar, stainless, 1/4 in bore (my suggestion)', 'the inner end of each hinge rod HW13', '2', 'lifts out', 'one on each rod, clamped 1/2 in past its last knuckle (hinge 3 for the long rod, hinge 4 for the short one) so the rod cannot slide out toward its handle; loosen it with a hex key to pull the rod (it cannot pass through a knuckle), reachable from the front in the gap between hinges 3 and 4; or drill a 3/32 in hole and use an R-clip instead (no tool to pull it)'),
]
_C6_HW_TOTALS = [
 ('#8 x 3 in', '0', f'{_hw_blocks + _hw_rails}'), ('#10 x 2 in', f'{_hw_floor}', '0'), ('#8 x 1 1/4 in', f'{_hw_s8_114_stays}', f'{_hw_deck + 4}'), ('#8 x 1 in', f'{_hw_s8_1}', '0'), ('#8 x 1 5/8 in', f'{_hw_box}', '0'),
 ('#8 x 2 1/2 in', '0', f'{_hw_hs}'), ('#8 x 1 1/2 in', '0', f'{_hw_ledge_edge}'), ('#8 x 2 1/2 in pocket-hole, fine thread', '0', '12'), ('#8 x 5/8 in', '0', '48'), ('#10 x 3/4 in pan head with washer', '12', '0'),
 ('3/8-16 T-nut (posts and back legs)', '0', '6'), ('3/8-16 heavy-duty leveling foot, base about 1 3/8 in (posts and back legs)', '0', '6'), ('3 1/2 in loose-pin hinge', '0', '5'), ('stainless rod 1/4 in: about 38 in and 22 3/4 in (one 6 ft rod)', '0', '2'), ('set-screw shaft collar 1/4 in bore, stainless', '0', '2'),
 ('1 x 1 x 1/8 in angle, aluminum or stainless, 2 ft (leg brackets, 8 pieces)', '0', '1'), ('1/4-20 x 2 1/4 in stainless bolt with nyloc nut', '0', '8'), ('leveling foot with a wood-screw stem, base 3/4 in or smaller (leaf legs)', '0', '4'), ('1 in pot magnet, about 40 lb pull (leaf catches)', '0', '2'), ('construction adhesive, 1 tube (vent grille HW23)', '0', '1'), ('#6 x 1/2 in stainless pan head (leg brackets 16, cam cleat 2, leaf catch plates 4)', '0', '22'), ('ring eye or screw eye, small stainless', '0', '11'), ('small cam cleat', '0', '1'), ('wood ball 1 1/2 in', '0', '1'), ('low-stretch cord 1/8 in (feet)', '0', '25'), ('4 x 12 in louvered grille, no screw holes (RB18)', '0', '1'),
 ('mending plate 1 1/2 x 6 in (two for the backboard, one cut into the two catch plates)', '0', '3'),
]
_C6_JOINTS = [
 ('the back legs RB20 and the wall', 'the legs stand on their feet on the floor against the wall and are screwed through the planks into the furring rails S1 and S2 (4 screws each, HW1): the only thing that attaches the base to the van; unscrew them to take the couch out'),
 ('the east front post RB5 on the floor socket GB21', 'its leveling foot stands in the 1 1/2 in hole of the socket on the floor, so the post cannot slide; nothing is screwed between them; the east end rail just clears the closet by 3/4 in'),
 ('the deck RB7, the rails RB1, RB3 and RB4, the posts RB5 and the back legs RB20', 'PERMANENT: glued and screwed (the posts glued and pocket-screwed to the front rail): one piece that lifts out; nothing to take apart'),
 ('the posts RB5 on the floor', 'the leveling feet'),
 ('the couch base and the gear box GB14 to GB17', 'they do not touch: the deck is 2 3/4 in over the tallest unit'),
 ('the lid RB8 in the deck', 'sits in its opening, 1/8 in clear all round, on the four ledges RB17 (two flat under the deck, two on edge on the rails\' faces)'),
 ('the leaf RB11 on the deck', 'five loose-pin hinges RB12 on two rods HW13: pull the long rod out toward the rear doors and the short one out toward the closet to take it off'),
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
     '<p>The part with the gear on it or under it is <b>permanent</b> (user, 2026-11-29): since 2026-11-30 it is the <b>gear box</b>, a top plate on two plywood sides with the inverter, the bus bars, the DC-DC charger, the shore charger and the breaker on top, the TS-30, the AC panel and the fuse block on its west face, and the battery on the floor under it; with its floor cleat and the socket on the floor beside the closet it stays in the van whatever happens to the couch. The <b>couch base</b> is <b>removable</b>: the frame (a ladder of rails), the deck with the gear lid in it, the hanging leaf and its hinges, and the cushions. It stands on three back legs (screwed to the wall furring rails: you unscrew them to take it out), three posts (the east one stands in a floor socket that stops it sliding), and <b>does not touch the box</b>; nothing joins the two parts, so once the legs\' screws are out it lifts straight up. With the base out, the whole gear box is open from above; with it in, the gear is reached through the lid in the deck. The drawing is made from the plan\'s own numbers: the base is lifted '+str(_C6_FRAME_DZ)+' in, the lid '+str(_C6_LID_DZ)+' in, and the hanging leaf is drawn see-through where it hangs (it comes off first); dashed lines show where each part goes back. The parts of the gear base are numbered GB12 to GB17 and GB21 (GB1 to GB9 belonged to the old cabinet, GB10 the wall blocks, GB11 the dowels, GB18 the cleat on the closet, GB19 and GB20 the straps\' rings and eyes are retired; GB21, the floor socket for the east post, is new) and the parts of the couch base RB1 to RB20 (RB2, RB6, RB9 and RB16 are retired; RB17 the lid ledges, RB18 the vent grille, RB19 the backboard and RB20 the back legs are new); numbers are never reused, and the hardware is HW1 to HW27 (HW5, HW21, HW26 and HW27 are retired).</p>\n'
     '<h4>The gear base: stays in the van (GB)</h4>\n<table>' + th + _c6_rows(_C6_PERM_ROWS) + '</table>\n'
     '<h4>The couch base: lifts out (RB)</h4>\n<table>' + th + _c6_rows(_C6_REM_ROWS) + '</table>\n'
     '<h4>The hardware (HW)</h4>\n<p>Sizes are the plan\'s (the C4 and C5 steps and the leaf paragraph); counts are worked out from the part sizes, so they are about, and ten percent spare is sensible. Rows marked \'my suggestion\' are not in the plan: check them against the real parts.</p>\n<table><tr><th>Tag</th><th>Item and size</th><th>Where</th><th>Qty</th><th>Goes with</th><th>Notes</th></tr>' + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in _C6_HW_ROWS) + '</table>\n'
     '<h4>What to buy: the hardware by size</h4>\n<table><tr><th>Size</th><th>Gear base (stays)</th><th>Couch base (lifts out)</th><th>Total</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{_c6tot(b, c)}</td></tr>' for a, b, c in _C6_HW_TOTALS) + '</table>\n'
     '<h4>How the two parts meet</h4>\n<table><tr><th>Joint</th><th>How</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in _C6_JOINTS) + '</table>\n'
     '<p><b>Taking the couch base out:</b> unscrew the three back legs from the wall (4 screws each), take the cushions off, pull the two hinge rods (the long one out toward the rear doors, the short one out toward the closet) and lift the leaf off (about 33 lb), lift the lid out (about 10 lb), then two people lift the whole couch base (the frame, the deck and the half-moon backboard, about 45 lb) straight up and out of the rear doors, one with a hand in the handhold under the backboard (the handholds are not drawn) and the other in the lid opening. Setting it back is the same in reverse.</p>\n')

_h = open((ROOT + '/sides.html')).read()
assert '<h2>2. Passenger side</h2>' in _h
_h = _h.replace('<h2>2. Passenger side</h2>', _c6_html() + '<h2>2. Passenger side</h2>', 1)
open((ROOT + '/sides.html'), 'w').write(_h)
