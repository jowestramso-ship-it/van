# C6: the two parts of the couch (user, 2026-11-29: 'The part with the gear on it or under it will be permanent. The couch base will sit on top and be removeable. Build that out and show me the parts of it'):
# an exploded drawing of what STAYS IN THE VAN (the gear base: the cabinet with the battery on the floor and the gear tray, the wall blocks) and what LIFTS OUT (the couch base: the frame, the deck with the gear lid, the hanging leaf), and the two parts lists.
# Exec'd by gen2.py after couchmod.py (the numbers are shelfdata.py's, the same as ia_core.js). Own helper names (_c6*) so they cannot clash with shelf.py's and couchmod.py's.
import math as _m6
_C6_S = 10.0; _C6_OX = 36; _C6_OY = 700; _C6_YM = 28
_C6_FRAME_DZ, _C6_LID_DZ, _C6_LEAF_DY = 24, 38, 16          # how far the parts are lifted or pulled out in the drawing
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

_C6_PERM = '#B98A57'; _C6_REM = '#7FA6D6'; _C6_GEAR = '#E9A04B'; _C6_BLK = '#6B3C14'; _C6_BAT = '#4A6A8A'
_G = lambda k: BOARD[k]
_c6_tray_z0, _c6_tray_z1 = SH_Z0, SH_Z1
# (tag, group, x0, x1, y0, y1, z0, z1, fill, dz, dy, label offset (dx, dy) from the part's front-top-left corner)
_c6_parts = [
 ('GB1', 'perm', SH_DIV, SH_DIV + .75, 0, CB_Y1, 0, CB_H, _C6_PERM, 0, 0, (-26, -6)),
 ('GB2', 'perm', C0, C0 + .75, 0, CB_Y1, 0, CB_H, _C6_PERM, 0, 0, (14, -6)),
 ('GB3', 'perm', SH_DIV - 1.5, SH_DIV, 0, CB_Y1, 0, .75, _C6_PERM, 0, 0, (-30, 10)),
 ('GB3', 'perm', C0 + .75, C0 + 2.25, 0, CB_Y1, 0, .75, _C6_PERM, 0, 0, None),
 ('GB13', 'perm', BAT[0], BAT[1], 7, 17, 0, 9.5, _C6_BAT, 0, 0, (-10, 14)),
 ('GB10', 'perm', BLK_X[0] - BLK_W / 2, BLK_X[0] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, _C6_BLK, 0, 0, (-4, 22)),
 ('GB10', 'perm', BLK_X[1] - BLK_W / 2, BLK_X[1] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, _C6_BLK, 0, 0, None),
 ('GB10', 'perm', BLK_X[2] - BLK_W / 2, BLK_X[2] + BLK_W / 2, 0, BLK_D, 0, BR_Z0, _C6_BLK, 0, 0, None),
 ('GB8', 'perm', SH_DIV + .75, SH_X0 + .75, SH_Y0 + .5, SH_Y0 + 1.25, SH_Z0 - 2.5, SH_Z0, _C6_PERM, 0, 0, (-18, 14)),
 ('GB8', 'perm', SH_DIV + .75, SH_X0 + .75, SH_Y1 - 1.25, SH_Y1 - .5, SH_Z0 - 2.5, SH_Z0, _C6_PERM, 0, 0, None),
 ('GB7', 'perm', SH_X1 - .75, C0, SH_Y0, SH_Y1, SH_Z0 - LEDGE_Z, SH_Z0, _C6_PERM, 0, 0, (12, 14)),
 ('GB9', 'perm', CB_X0 + CB_T, CB_X0 + CB_T + .75, .75, .75 + LEDGE_L, BR_Z0 - LEDGE_H, BR_Z0, _C6_PERM, 0, 0, (-16, 16)),
 ('GB9', 'perm', C0 - .75, C0, .75, .75 + LEDGE_L, BR_Z0 - LEDGE_H, BR_Z0, _C6_PERM, 0, 0, None),
 ('GB4', 'perm', SH_X0 + .75, SH_X1 - .75, SH_Y0, SH_Y1, SH_Z0, SH_Z1, _C6_PERM, 0, 0, (-18, 8)),
 ('GB5', 'perm', SH_X0, SH_X0 + .75, SH_Y0, SH_Y1, SH_Z0, SH_Z0 + 2.5, _C6_PERM, 0, 0, None),
 ('GB5', 'perm', SH_X1 - .75, SH_X1, SH_Y0, SH_Y1, SH_Z0, SH_Z0 + 2.5, _C6_PERM, 0, 0, None),
 ('GB6', 'perm', SH_X0 + .75, SH_X1 - .75, SH_Y0, SH_Y0 + .75, SH_Z1, SH_Z1 + .75, _C6_PERM, 0, 0, (0, -14)),
 ('GB12', 'perm', INV['x0'], INV['x1'], INV['y0'], INV['y1'], SH_Z1, SH_Z1 + INV['h'], '#7C8087', 0, 0, (-14, -8)),
 ('GB12', 'perm', BUS_R['x0'], BUS_R['x1'], BUS_R['y0'], BUS_R['y1'], SH_Z1, SH_Z1 + BUS_R['h'], '#D93025', 0, 0, None),
 ('GB12', 'perm', BUS_K['x0'], BUS_K['x1'], BUS_K['y0'], BUS_K['y1'], SH_Z1, SH_Z1 + BUS_K['h'], '#3A3A3A', 0, 0, None),
 ('GB12', 'perm', DC['x0'], DC['x1'], DC['y0'], DC['y1'], SH_Z1, SH_Z1 + DC['h'], '#5A7FA8', 0, 0, None),
 ('GB12', 'perm', CHG['x0'], CHG['x1'], CHG['y0'], CHG['y1'], SH_Z1, SH_Z1 + CHG['h'], '#7FA98A', 0, 0, None),
 ('GB12', 'perm', BRKR['x0'], BRKR['x1'], BRKR['y0'], BRKR['y1'], SH_Z1, SH_Z1 + BRKR['h'], '#8E4FC0', 0, 0, None),
 # ---- the couch base: lifted
 ('RB1', 'rem', COUCH_X0, C0, 0, .75, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (-12, -4)),
 ('RB2', 'rem', CB_X0 + CB_T, C0, .75, 1.5, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (22, 20)),
 ('RB3', 'rem', COUCH_X0, SH_DIV, FR_Y - .75, FR_Y, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (20, 18)),
 ('RB4', 'rem', COUCH_X0, COUCH_X0 + .75, .75, FR_Y - .75, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, (-24, 12)),
 ('RB4', 'rem', (COUCH_X0 + SH_DIV) / 2, (COUCH_X0 + SH_DIV) / 2 + .75, .75, FR_Y - .75, BR_Z0, DECK_U, _C6_REM, _C6_FRAME_DZ, 0, None),
 ('RB5', 'rem', POST_X[0], POST_X[0] + POST, FR_Y - POST, FR_Y, 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, (-22, 16)),
 ('RB5', 'rem', POST_X[1], POST_X[1] + POST, FR_Y - POST, FR_Y, 0, BR_Z0, '#5F86B8', _C6_FRAME_DZ, 0, None),
 ('RB6', 'rem', RL_X0, RL_X1, RL_Y0, RL_Y1, RL_Z0, RL_Z1, '#4F7FB8', _C6_FRAME_DZ, 0, (0, 16)),
 ('RB7', 'rem', COUCH_X0, LID_X0, 0, HS_Y0, DECK_U, DECK_T, '#9DBBE0', _C6_FRAME_DZ, 0, (-20, -4)),
 ('RB7', 'rem', LID_X1, C0, 0, HS_Y0, DECK_U, DECK_T, '#9DBBE0', _C6_FRAME_DZ, 0, None),
 ('RB7', 'rem', LID_X0, LID_X1, 0, LID_Y0, DECK_U, DECK_T, '#9DBBE0', _C6_FRAME_DZ, 0, None),
 ('RB15', 'rem', COUCH_X0, C0, HS_Y0, CB_Y1, DECK_U, DECK_T, '#6C93C4', _C6_FRAME_DZ, 0, (58, 38)),      # the hinge strip, the front rim of the deck
 ('RB8', 'rem', LID_X0, LID_X1, LID_Y0, LID_Y1, DECK_U, DECK_T, '#C5D8EE', _C6_LID_DZ, 0, (0, -8)),
 ('RB11', 'ghost', LEAF_X0, LEAF_X0 + LEAF_W, CB_Y1, CB_Y1 + .75, .25, DECK_U, '#6F96C8', 0, 0, (-18, 8)),
]
for _i in range(5):      # the five loose-pin hinges, on the underside of the deck edge (they go with the leaf)
    _hx = HINGE_C[_i]
    _c6_parts.append(('RB12', 'rem', _hx - HINGE_L / 2, _hx + HINGE_L / 2, HS_Y0, CB_Y1 + .1, DECK_U - .35, DECK_U + .05, '#2F2F2F', _C6_FRAME_DZ, 0, (0, 0) if _i == 2 else None))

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
    # the wheel well, under the cabinet (dashed in the real van; here a ghost)
    o.append(_c6box(42, 76, 0, 7, 0, 7.5, '#D8B79A'))
    # assembly guides: dashed lines from the seat of each lifted part to where it is lifted
    gl = []
    for gx, gy in [(SH_DIV + .35, 0), (SH_DIV + .35, CB_Y1), (C0 + .35, 0), (C0 + .35, CB_Y1)]:
        a, b = _c6p(gx, gy, DECK_U), _c6p(gx, gy, DECK_U + _C6_FRAME_DZ); gl.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#2F5E9F" stroke-width="1.1" stroke-dasharray="5 4"/>')
    for bx in BLK_X:
        a, b = _c6p(bx, .75, BR_Z0), _c6p(bx, .75, BR_Z0 + _C6_FRAME_DZ); gl.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#2F5E9F" stroke-width="1.1" stroke-dasharray="5 4"/>')
    for px in POST_X:
        a, b = _c6p(px + .75, FR_Y - .75, 0), _c6p(px + .75, FR_Y - .75, _C6_FRAME_DZ); gl.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#2F5E9F" stroke-width="1.1" stroke-dasharray="5 4"/>')
    a, b = _c6p((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_T + _C6_FRAME_DZ), _c6p((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_T + _C6_LID_DZ); gl.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#2F5E9F" stroke-width="1.1" stroke-dasharray="5 4"/>')
    o.extend(gl)
    # the parts, far to near
    order = sorted(range(len(_c6_parts)), key=lambda i: ((_c6_parts[i][4] + _c6_parts[i][5]) / 2 + (_c6_parts[i][10] if _c6_parts[i][10] else 0), _c6_parts[i][6] + _c6_parts[i][9], _c6_parts[i][2]))
    for i in order:
        t, g, x0, x1, y0, y1, z0, z1, fill, dz, dy, lab = _c6_parts[i]
        if g != 'ghost': o.append(_c6box(x0, x1, y0, y1, z0, z1, fill, dz, dy))
    for i in order:       # the leaf: drawn where it hangs, see-through, so it does not hide the cabinet (it is the first thing to come off)
        t, g, x0, x1, y0, y1, z0, z1, fill, dz, dy, lab = _c6_parts[i]
        if g == 'ghost': o.append(_c6box(x0, x1, y0, y1, z0, z1, fill, dz, dy, True))
    # the tags
    for t, g, x0, x1, y0, y1, z0, z1, fill, dz, dy, lab in _c6_parts:
        if lab is None: continue
        ax, ay = _c6p(x0, y1 + dy, z1 + dz); tx, ty = ax + lab[0], ay + lab[1]
        col = '#2F5E9F' if g in ('rem', 'ghost') else '#7A4A1E'
        o.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{col}" stroke-width="1"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="2.2" fill="{col}"/>')
        o.append(_c6tag(tx, ty, t, col))
    # the group captions
    o.append(_c6txt(520, 56, 'THE COUCH BASE: lifts straight up and out (nothing screwed)', 14, '#2F5E9F', 'middle', 700))
    o.append(_c6txt(520, 74, 'the frame, the deck with its gear lid, the hanging leaf (dashed: it comes off first) and the hinges', 11, '#2F5E9F', 'middle', 400))
    o.append(_c6txt(520, 750, 'THE GEAR BASE: stays in the van (the cabinet, the tray and the gear on it, the battery, the wall blocks)', 14, '#7A4A1E', 'middle', 700))
    o.append(_c6txt(520, 768, 'when the couch base is out, the gear and the battery are open from above', 11, '#7A4A1E', 'middle', 400))
    o.append('</svg>')
    return '\n'.join(o)

_C6_PERM_ROWS = [
 ('GB1', 'West panel (the divider)', '3/4 in plywood', f'{fr8(CB_H)} x {fr8(CB_Y1)}', '1', f'stands on the floor at {fr16(SH_DIV)} to {fr16(SH_DIV + .75)} in; the TS-30, the AC panel and the fuse block are on its outer face; two 3/8 in dowels in its top edge'),
 ('GB2', 'East panel (the closet end panel)', '3/4 in plywood', f'{fr8(CB_H)} x {fr8(CB_Y1)}', '1', 'the closet\'s side at 74 in, with a 1 in strip on its front so it is 26 deep; two dowels in its top edge'),
 ('GB3', 'Floor cleats', '3/4 x 1 1/2 in hardwood', f'{fr8(CB_Y1)} long', '2', 'one on the outer side of each panel, screwed to the panel and to the floor'),
 ('GB4', 'Tray', '1/2 in birch plywood', f'{fr16(SH_X1 - SH_X0 - 1.5)} x {fr16(SH_Y1 - SH_Y0)}', '1', f'{fr16(SH_X0)} to {fr16(SH_X1)} in along the wall, {fr8(SH_Z0)} in up (1 in over the battery)'),
 ('GB5', 'Tray end rails', '3/4 x 2 1/2 in hardwood', f'{fr16(SH_Y1 - SH_Y0)} long', '2', 'glued and screwed to the tray ends; they rest on GB7 and GB8'),
 ('GB6', 'Rear lip', '3/4 x 3/4 in hardwood', f'{fr16(SH_X1 - SH_X0 - 1.5)}', '1', 'on the tray\'s rear edge'),
 ('GB7', 'East ledger', '3/4 x 1 in hardwood', f'{fr16(SH_Y1 - SH_Y0)} long', '1', 'on the inner face of the closet panel, top at '+fr8(SH_Z0)+' in up'),
 ('GB8', 'West arms', '3/4 x 2 1/2 in hardwood, on edge', f'{fr16(ARM_L + .5)} long', '2', 'screwed to the inner face of the west panel; the tray\'s west rail rests on them'),
 ('GB9', 'Ledgers for the doubled back beam', '3/4 x 1 1/2 in hardwood', '3 long', '2', 'one on the inner face of each panel at the wall end, tops at 13 1/2 in up; the ends of RB2 rest on them'),
 ('GB10', 'Wall blocks', '2x2 (1 1/2 x 1 1/2 actual)', f'{fr8(BR_Z0)} long', f'3 (the middle one if needed)', f'stand on the floor against the wall at {BLK_X[0]}, {BLK_X[1]} and {BLK_X[2]} in, screwed through the planks into S1 and S2; the back rail rests on their tops'),
 ('GB11', 'Dowels', '3/8 x 1 in', '', '7', 'glued into the tops of the three wall blocks and of the two panels (two each), standing 1/2 in proud; the holes are in the couch base'),
 ('GB12', 'The gear on the tray', 'your real board', f'inverter {fr8(INV["x1"] - INV["x0"])} x {fr8(INV["y1"] - INV["y0"])}; DC-DC {fr8(DC["x1"] - DC["x0"])} x {fr8(DC["y1"] - DC["y0"])}; shore charger {fr8(CHG["x1"] - CHG["x0"])} x {fr8(CHG["y1"] - CHG["y0"])}', '6 pieces', 'the inverter, the red and black bus bars, the DC-DC charger, the shore charger and the 100 A breaker (from your photo, good to about 2 in)'),
 ('GB13', 'Battery', '21 x 10 x 9 1/2 in', f'{BAT[0]} to {BAT[1]} in along', '1', 'on the floor between the panels, 1 in from the closet'),
]
_C6_REM_ROWS = [
 ('RB1', 'Back rail', '3/4 x 3 1/2 in hardwood or plywood', f'{fr8(COUCH_LEN)} long', '1', f'full length, {fr8(BR_Z0)} to {fr8(DECK_U)} in up, on the wall blocks'),
 ('RB2', 'Back beam (doubler)', '3/4 x 3 1/2 in', f'{fr16(C0 - CB_X0 - CB_T)} long', '1', 'glued to the front of RB1 over the cabinet; its ends rest on GB9'),
 ('RB3', 'Front rail', '3/4 x 3 1/2 in, on edge', f'{fr16(SH_DIV - COUCH_X0)} long', '1', 'west of the cabinet, under the deck, 1 1/2 in behind its front edge'),
 ('RB4', 'End rail and cross rail', '3/4 x 3 1/2 in, on edge', f'{fr16(FR_Y - 1.5)} long', '2', 'between the back and front rails'),
 ('RB5', 'Posts', '1 1/2 x 1 1/2 in hardwood, with a T-nut and a leveling foot', f'{fr8(BR_Z0 - 1)} long', '2', f'at the front corners ({COUCH_X0} and {fr16(POST_X[1])} in)'),
 ('RB6', 'Front rail across the cabinet', '3/4 x 1 in hardwood', f'{fr16(RL_X1 - RL_X0)} long', '1', 'glued and screwed under the deck, 1 1/2 in behind its front edge, against the back of the hinge strip RB15'),
 ('RB7', 'Deck', '3/4 in plywood', f'{COUCH_LEN} x {fr8(HS_Y0)}', '3 pieces', f'around the {fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)} opening for the lid (it reaches the plywood\'s front edge, where the hinge strip RB15 closes it); glued and screwed to the rails; one 1 1/2 x 5 in hand slot in the west part'),
 ('RB8', 'Gear lid', '3/4 in plywood', f'{fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)}', '1', 'just sits in its opening, with a finger slot at the front edge; about 10 lb'),
 ('RB9', 'Hold-downs', 'turn buttons (or a strap)', '', '2', 'on the cabinet panels, swing over the deck while driving'),
 ('RB10', 'Cushions', 'foam, 5 in', 'seat 26 x 69; back 20 x 69', '2 (+ 2 pillows)', 'the seat cushion sits on the deck, the back cushion leans 12 degrees into the nook'),
 ('RB11', 'Leaf (hanging)', '3/4 in birch plywood', '20 x 68 3/4', '1', 'about 24 lb; hangs from the hinges under the hinge strip, stops 1/4 in off the floor; 4 leg slots'),
 ('RB12', 'Hinges', '3 1/2 in loose-pin butts, stainless', '', '5', 'one half screwed up into the underside of the hinge strip RB15, the other to the leaf; pull the pins and the leaf lifts off'),
 ('RB13', 'Legs', '3/8 x 1 1/4 in bar, 12 5/8 long, with a 7 3/4 in screw-out foot', '', '4', 'fold into the leaf\'s slots'),
 ('RB14', 'Leaf catches', 'turn buttons or magnets', '', '2', 'hold the leaf against the front while driving'),
 ('RB15', 'Hinge strip', '3/4 x 1 1/2 in hardwood', f'{COUCH_LEN} long', '1', f'the front rim of the deck (user, 2026-11-30: a blocking strip for the hinges), glued edge to edge to the plywood at {fr8(HS_Y0)} in out with biscuits, flush top and bottom; the five hinge halves screw up into it (#8 x 5/8 in); the leaf stays 20 in because the hinge line stays at the deck\'s underside'),
 ('RB16', 'Tie blocks', '3/4 x 1 1/2 x 3 in hardwood', '3 long', '2', f'under the hinge strip over the lid opening, at {TB_C[0]:g} and {fr16(TB_C[1])} in along: glued to the strip and to the front face of the rail RB6, screwed up into the strip; they hold the strip where there is no plywood behind it'),
]
# ---- the hardware (user, 2026-11-29: 'add the hardware sizes'): the sizes come from the plan's own text (the C4 and C5 steps and the leaf paragraph); the counts are worked out from the part sizes above (about, buy 10 percent spare); the sizes marked 'my suggestion' are not in the plan
_c6c = lambda n: _m6.ceil(n)
_hw_tray_rails = _c6c((SH_Y1 - SH_Y0) / 3) * 2
_hw_rail_to_ledger = 5
_hw_ledger_e = _c6c((SH_Y1 - SH_Y0) / 4)
_hw_arms = 6; _hw_gb9 = 4
_hw_cleat_panel = _c6c(CB_Y1 / 6) * 2; _hw_cleat_floor = 5 * 2
_hw_blocks = 4 * 3
_hw_tie = 4                                       # two #8 x 1 1/4 in up through each tie block into the hinge strip
_hw_bisc = _c6c(((LID_X0 - COUCH_X0) + (C0 - LID_X1)) / 6)      # #20 biscuits every 6 in where the hinge strip meets plywood (not across the lid opening)
_hw_deck = _c6c((COUCH_LEN + (SH_DIV - COUCH_X0) + 2 * (FR_Y - 1.5)) / 8) + _c6c((C0 - CB_X0 - CB_T) / 8) + _hw_tie
_hw_rl = _c6c((RL_X1 - RL_X0) / 6)
_hw_s8_114_stays = _hw_tray_rails + _hw_rail_to_ledger + _hw_ledger_e + _hw_arms + _hw_gb9 + _hw_cleat_panel + 8   # + 8 for the four turn buttons (2 screws each)
_C6_HW_ROWS = [
 ('HW1', 'Wood screw #8 x 3 in', 'wall blocks into the furring rails', f'{_hw_blocks}', 'stays', 'my estimate, 4 a block (two into S1 and two into S2) through the block and the planks, in pilot holes; 8 if the middle block is left out'),
 ('HW2', 'Wood screw #10 x 2 in', 'floor cleats into the subfloor', f'{_hw_cleat_floor}', 'stays', 'my estimate, about 5 for each cleat; bolts into the van\'s floor anchors or crossmembers are stronger where you can find them'),
 ('HW3', 'Wood screw #8 x 1 1/4 in', 'gear base joints and turn buttons', f'{_hw_s8_114_stays}', 'stays', f'cleats to panels {_hw_cleat_panel} (every 6 in), tray rails to the tray {_hw_tray_rails} (every 3 in), rails down into the ledger and arms {_hw_rail_to_ledger}, east ledger to the panel {_hw_ledger_e} (every 4 in), the west arms {_hw_arms} (3 each), the beam ledgers GB9 {_hw_gb9} (2 each), the four turn buttons 8'),
 ('HW4', 'Wood screw #8 x 1 1/4 in', 'deck to the rails', f'{_hw_deck}', 'lifts out', 'every 8 in along the back, front, end and cross rails and the beam, and two up through each of the two tie blocks into the hinge strip'),
 ('HW5', 'Wood screw #8 x 1 1/2 in', 'hardwood rail up into the deck', f'{_hw_rl}', 'lifts out', 'RB6, every 6 in, in pilot holes; they stop 1/4 in short of the top face; glued too'),
 ('HW6', 'Wood screw #8 x 2 1/2 in', 'end and cross rail joints', '8', 'lifts out', 'two at each end of RB4 (or pocket screws), with glue'),
 ('HW7', 'Wood screw #8 x 2 in (my suggestion)', 'posts to the front rail', '4', 'lifts out', 'two into each post, with glue (the plan only says glued and screwed)'),
 ('HW8', 'Pan head screw #10 x 3/4 in with washer (my suggestion)', 'gear units down through their mounting ears', '12', 'stays', 'about 4 for each of the inverter, the DC-DC charger and the shore charger; the real length depends on the ears and the 1/2 in tray; bus bars and breaker take their own standoffs'),
 ('HW9', 'Dowel 3/8 x 1 in', 'locating the couch base', '7', 'stays', 'glued into the tops of the three wall blocks and the two panels (two in each panel top), 1/2 in proud; the holes (3/8 in, 3/4 in deep) are in the underside of the couch base'),
 ('HW10', 'T-nut 1/4-20 and leveling foot 1/4-20', 'the two posts', '2 + 2', 'lifts out', 'the foot adds about 1 in below the post and screws out a little more to level'),
 ('HW11', 'Loose-pin butt hinge 3 1/2 x 3 1/2 in, stainless', 'the leaf', '5', 'lifts out', 'one half screwed up into the underside of the hinge strip RB15, the other on the leaf; 14 3/4 in apart, centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end of the leaf (diagram C3); the leaf stops 1/4 in off the floor'),
 ('HW12', 'Wood screw #8 x 5/8 in', 'hinge screws', '40', 'lifts out', 'in every hole, four a hinge leaf (5 hinges x 2 leaves x 4)'),
 ('HW13', 'Hairpin clip or set screw', 'one for each hinge pin', '5', 'lifts out', 'so a pin cannot walk out while driving'),
 ('HW14', 'Stainless pin 1/4 in, about 3 in long (my suggestion)', 'the leg pivots', '4', 'lifts out', 'through the leaf either side of each 1 1/2 in slot, 3 in from the free edge (the plan puts the pivot there); 3 in long = the slot plus the 3/4 in plywood either side: check against the real slot'),
 ('HW15', 'Threaded foot: 3/8 in stud, 7 3/4 in screw-out, with a rubber pad', 'the four legs', '4', 'lifts out', 'the stud screws into the end of the 3/8 x 1 1/4 in bar; longer than a usual leveling foot turns out (about 5 in): a threaded rod with a pad, or a two-piece leg'),
 ('HW16', 'Ball catch or magnet', 'holds each leg up in its slot', '4', 'lifts out', 'with a stop at the slot end so the leg cannot pass vertical'),
 ('HW17', 'Turn button (about 1 1/2 in, my suggestion)', 'two hold-downs and two leaf catches', '4', 'stays', 'on the cabinet panels; a strap and two floor eye bolts do the hold-down instead if you prefer'),
 ('HW18', 'Wood glue (waterproof) and construction adhesive', 'glued joints; the wall blocks', '1 bottle + 1 tube', 'both', 'glue on every rail and ledger joint, the doubler and the hardwood rail; a bead of adhesive on the back of each wall block'),
 ('HW19', 'Cable clamps and adhesive-lined heat shrink', 'the gear and battery cables', 'as needed', 'stays', 'tied along the east panel and the tray rail; the battery cables keep a service loop'),
 ('HW20', 'Biscuit #20 (my suggestion)', 'the joint of the hinge strip to the deck plywood', f'{_hw_bisc}', 'lifts out', 'every 6 in along the 43 7/8 in where the strip meets plywood (west of the lid opening and east of it); with waterproof glue; dowels 3/8 x 1 1/2 in do the same job'),
]
_C6_HW_TOTALS = [
 ('#8 x 3 in', f'{_hw_blocks}', '0'), ('#10 x 2 in', f'{_hw_cleat_floor}', '0'), ('#8 x 1 1/4 in', f'{_hw_s8_114_stays}', f'{_hw_deck}'), ('#8 x 1 1/2 in', '0', f'{_hw_rl}'),
 ('#8 x 2 1/2 in', '0', '8'), ('#8 x 2 in', '0', '4'), ('#8 x 5/8 in', '0', '40'), ('#10 x 3/4 in pan head with washer', '12', '0'),
 ('dowel 3/8 x 1 in', '7', '0'), ('1/4-20 T-nut', '0', '2'), ('1/4-20 leveling foot', '0', '2'), ('3 1/2 in loose-pin hinge', '0', '5'), ('hairpin clip or set screw', '0', '5'),
 ('1/4 in stainless pin, 3 in', '0', '4'), ('7 3/4 in threaded foot with pad', '0', '4'), ('ball catch or magnet', '0', '4'), ('turn button', '4', '0'), ('#20 biscuit', '0', f'{_hw_bisc}'),
]
_C6_JOINTS = [
 ('the back rail RB1 on the wall blocks GB10', 'rests on their tops; a dowel in each block top fits a hole in the rail'),
 ('the doubled beam RB2 on the ledgers GB9', 'rests on them'),
 ('the deck RB7 on the panels GB1 and GB2', 'rests on their tops; two dowels in each top fit holes in the deck'),
 ('the posts RB5 on the floor', 'the leveling feet'),
 ('the lid RB8 in the deck', 'sits in its opening, 1/8 in clear all round'),
 ('the leaf RB11 on the deck', 'five loose-pin hinges RB12: pull the pins to take it off'),
 ('held down for driving', 'two turn buttons RB9 on the panels over the deck; nothing is screwed'),
]
def _c6tot(b, c):
    try: return str(int(b) + int(c))
    except ValueError: return f'{b} and {c}'
def _c6_rows(rows):
    return ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in rows)
def _c6_html():
    th = '<tr><th>Tag</th><th>Part</th><th>Material</th><th>Size (in)</th><th>Qty</th><th>Notes</th></tr>'
    return ('<h3>Driver side: the two parts, what stays and what lifts out</h3>\n<div class="wide">' + _c6_svg() + '</div>\n'
     '<p>The part with the gear on it or under it is <b>permanent</b> (user, 2026-11-29): the two cabinet panels, the tray with the inverter, the bus bars, the DC-DC charger, the shore charger and the breaker, the battery on the floor and the three wall blocks. It stays in the van whatever happens to the couch. The <b>couch base</b> sits on top of it and is <b>removable</b>: the frame, the deck with the gear lid in it, the hanging leaf and its hinges, and the cushions. Nothing joins the two parts: the base only rests on the panel tops, the wall blocks and the ledgers (dowels stop it sliding), so it lifts straight up. With the base out, the whole gear base is open from above; with it in, the gear is reached through the lid in the deck. The drawing is made from the plan\'s own numbers: the base is lifted '+str(_C6_FRAME_DZ)+' in, the lid '+str(_C6_LID_DZ)+' in, and the hanging leaf is drawn see-through where it hangs (it comes off first); dashed lines show where each part goes back. The parts of the gear base are numbered GB1 to GB13 and the parts of the couch base RB1 to RB14 (new prefixes, so a bare number still means a distance); the detail drawings are C4 (the gear base) and C5 (the couch base), and C2 and C3 (the leaf).</p>\n'
     '<h4>The gear base: stays in the van (GB)</h4>\n<table>' + th + _c6_rows(_C6_PERM_ROWS) + '</table>\n'
     '<h4>The couch base: lifts out (RB)</h4>\n<table>' + th + _c6_rows(_C6_REM_ROWS) + '</table>\n'
     '<h4>The hardware (HW)</h4>\n<p>Sizes are the plan\'s (the C4 and C5 steps and the leaf paragraph); counts are worked out from the part sizes, so they are about, and ten percent spare is sensible. Rows marked \'my suggestion\' are not in the plan: check them against the real parts.</p>\n<table><tr><th>Tag</th><th>Item and size</th><th>Where</th><th>Qty</th><th>Goes with</th><th>Notes</th></tr>' + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in _C6_HW_ROWS) + '</table>\n'
     '<h4>What to buy: the hardware by size</h4>\n<table><tr><th>Size</th><th>Gear base (stays)</th><th>Couch base (lifts out)</th><th>Total</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{_c6tot(b, c)}</td></tr>' for a, b, c in _C6_HW_TOTALS) + '</table>\n'
     '<h4>How the two parts meet</h4>\n<table><tr><th>Joint</th><th>How</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in _C6_JOINTS) + '</table>\n'
     '<p><b>Taking the couch base out:</b> turn the hold-downs aside, take the cushions off, pull the five hinge pins and lift the leaf off (about 33 lb), lift the lid out (about 10 lb), then two people lift the frame and deck (about 36 lb) straight up and out of the rear doors, one with a hand in the slot in the west part of the deck and the other in the lid opening. Setting it back is the same in reverse.</p>\n')

_h = open((ROOT + '/sides.html')).read()
assert '<h2>2. Passenger side</h2>' in _h
_h = _h.replace('<h2>2. Passenger side</h2>', _c6_html() + '<h2>2. Passenger side</h2>', 1)
open((ROOT + '/sides.html'), 'w').write(_h)
