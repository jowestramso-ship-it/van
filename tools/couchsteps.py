"""The Couch base steps page of the build guide (user, 2026-11-30: 'create step by step instructions for building the couch base and use illustrations'):
the removable couch base (diagram C6, parts RB1 to RB18 and hardware HW) built in order, one drawing for each step, from the plan's own numbers.
Used by buildguide.py (the page 'Couch base steps', after the couch bed); run on its own it writes ../couch-base-steps.html for a quick look.
The numbers are shelfdata.py's (the same as ia_core.js); the drawings are made here with a small oblique-projection helper (_CSFig, same projection as C6 in twoparts.py).
Nothing here is new design: it is C5, C3 and C6 put in building order with a picture for each step. Where the steps add something the plan had not said (the order, the tips, the tools),
it is marked 'my suggestion'."""
import os, math as _mcs
if 'COUCH_X0' not in globals():
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shelfdata.py')).read())

_CS_INK = '#2C2C2A'; _CS_HI = '#E8782A'; _CS_HIF = '#F7B77A'; _CS_WOOD = '#E6CC96'; _CS_PLY = '#EAD9AF'; _CS_HARD = '#C9A263'; _CS_CTX = '#C9CCD1'; _CS_DK = '#3C3F44'
_CS_RED = '#B3261E'; _CS_BLU = '#2F5E9F'; _CS_MUT = '#6B675C'; _CS_AMB = '#E0A94B'


def _cs_shade(hx, f):
    h = hx.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    if f < 1: r, g, b = [int(c * f) for c in (r, g, b)]
    else: r, g, b = [int(c + (255 - c) * (f - 1)) for c in (r, g, b)]
    return f'#{r:02x}{g:02x}{b:02x}'


def _cs_t(x, y, s, sz=11.5, col=_CS_INK, anchor='start', w=500):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{sz}px;font-weight:{w};fill:{col};paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round">{s}</text>'


def _cs_l(x1, y1, x2, y2, col=_CS_INK, sw=1.2, dash=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'


def _cs_r(x, y, w, h, fill='none', stroke=_CS_INK, sw=1.2, dash='', op=1, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'


def _cs_dim(x1, y1, x2, y2, text, off=14, col=_CS_INK, sz=11.5):
    """a dimension line between two screen points, pushed off by `off` px sideways (its sign picks the side), with the text beside it"""
    dx, dy = x2 - x1, y2 - y1; n = _mcs.hypot(dx, dy) or 1; nx, ny = -dy / n * off, dx / n * off
    a, b = (x1 + nx, y1 + ny), (x2 + nx, y2 + ny)
    o = [_cs_l(x1, y1, a[0], a[1], col, .8), _cs_l(x2, y2, b[0], b[1], col, .8), _cs_l(a[0], a[1], b[0], b[1], col, 1.3)]
    for (px, py), sg in ((a, 1), (b, -1)):
        ux, uy = dx / n * sg * 7, dy / n * sg * 7
        o.append(_cs_l(px, py, px + ux + uy * .4, py + uy - ux * .4, col, 1.3)); o.append(_cs_l(px, py, px + ux - uy * .4, py + uy + ux * .4, col, 1.3))
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    if abs(dx) >= abs(dy): o.append(_cs_t(mx, my + (-5 if off < 0 else 13), text, sz, col, 'middle', 600))
    else: o.append(_cs_t(mx + (-6 if off < 0 else 6), my + 4, text, sz, col, 'end' if off < 0 else 'start', 600))
    return ''.join(o)


class _CSFig:
    """oblique projection: x along the wall (right), y out from the wall (toward the viewer, lower left), z up; the same projection as C6"""
    def __init__(s, w, h, S, ox, oy, ym=28, kx=.40, kz=.28):
        s.w, s.h, s.S, s.ox, s.oy, s.ym, s.kx, s.kz = w, h, S, ox, oy, ym, kx, kz
        s.boxes = []; s.over = []; s.under = []; s.discs = []

    def p(s, x, y, z): return (s.ox + s.S * (x + s.kx * (s.ym - y)), s.oy - s.S * (z + s.kz * (s.ym - y)))

    def box(s, x0, x1, y0, y1, z0, z1, fill, mode='n', dx=0, dy=0, dz=0):
        s.boxes.append((x0 + dx, x1 + dx, y0 + dy, y1 + dy, z0 + dz, z1 + dz, fill, mode))

    def disc(s, x0, x1, cy, r, z0, fill, mode='n', dz=0, dy=0):
        s.discs.append((x0, x1, cy + dy, r, z0 + dz, fill, mode))

    def parts(s, names, hl=(), **kw):
        for n in names: _cs_scene(s, n, 'h' if n in hl else kw.get('mode', 'n'), kw.get('dz', {}).get(n, 0) if isinstance(kw.get('dz'), dict) else 0, kw.get('dy', {}).get(n, 0) if isinstance(kw.get('dy'), dict) else 0)

    def line(s, a, b, col=_CS_INK, sw=1.2, dash='', under=False):
        pa, pb = s.p(*a), s.p(*b); (s.under if under else s.over).append(_cs_l(pa[0], pa[1], pb[0], pb[1], col, sw, dash))

    def arrow(s, a, b, col=_CS_HI, sw=2.4):
        pa, pb = s.p(*a), s.p(*b); dx, dy = pb[0] - pa[0], pb[1] - pa[1]; n = _mcs.hypot(dx, dy) or 1; ux, uy = dx / n, dy / n
        s.over.append(_cs_l(pa[0], pa[1], pb[0], pb[1], col, sw))
        s.over.append(f'<polygon points="{pb[0]:.1f},{pb[1]:.1f} {pb[0] - ux * 10 - uy * 5:.1f},{pb[1] - uy * 10 + ux * 5:.1f} {pb[0] - ux * 10 + uy * 5:.1f},{pb[1] - uy * 10 - ux * 5:.1f}" fill="{col}"/>')

    def label(s, x, y, z, text, dx=40, dy=-30, sz=11.5, col=_CS_INK, w=600):
        px, py = s.p(x, y, z); tx, ty = px + dx, py + dy
        s.over.append(_cs_l(px, py, tx, ty, col, 1) + f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.4" fill="{col}"/>')
        lines = text.split('|')
        for i, ln in enumerate(lines): s.over.append(_cs_t(tx + (4 if dx >= 0 else -4), ty + 4 + 14 * i, ln, sz, col, 'start' if dx >= 0 else 'end', w if i == 0 else 400))

    def note(s, px, py, text, sz=12, col=_CS_INK, anchor='start', w=600):
        for i, ln in enumerate(text.split('|')): s.over.append(_cs_t(px, py + 15 * i, ln, sz, col, anchor, w if i == 0 else 400))

    def render(s, title=''):
        o = [f'<svg viewBox="0 0 {s.w} {s.h}" role="img" xmlns="http://www.w3.org/2000/svg"><title>{title}</title><rect width="{s.w}" height="{s.h}" fill="#fff"/>']
        o.extend(s.under)
        order = sorted(range(len(s.boxes)), key=lambda i: ((s.boxes[i][2] + s.boxes[i][3]) / 2, (s.boxes[i][4] + s.boxes[i][5]) / 2, s.boxes[i][0]))
        for i in order:
            x0, x1, y0, y1, z0, z1, fill, mode = s.boxes[i]; P = s.p
            front = [P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)]; top = [P(x0, y1, z1), P(x1, y1, z1), P(x1, y0, z1), P(x0, y0, z1)]; right = [P(x1, y1, z0), P(x1, y0, z0), P(x1, y0, z1), P(x1, y1, z1)]
            if mode == 'h': fill = _CS_HIF; st = _CS_HI; sw = 2.0; op = 1; dash = ''
            elif mode == 'g': st = _CS_BLU; sw = 1.2; op = .13; dash = ' stroke-dasharray="6 4"'
            else: st = _CS_INK; sw = .9; op = 1; dash = ''
            poly = lambda pts, col: '<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" fill="{col}" fill-opacity="{op}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"{dash}/>'
            o.append(poly(right, _cs_shade(fill, .74)) + poly(top, _cs_shade(fill, 1.22)) + poly(front, fill))
        for x0, x1, cy, r, z0, fill, mode in s.discs:      # half discs (the backboard): the arc strip and the side face
            if mode == 'h': fill = _CS_HIF; st = _CS_HI; sw = 2.0
            else: st = _CS_INK; sw = .9
            n = 28; arc = lambda x: [s.p(x, cy + r * _mcs.cos(_mcs.pi * i / n), z0 + r * _mcs.sin(_mcs.pi * i / n)) for i in range(n + 1)]
            a0, a1 = arc(x0), arc(x1)
            pl = lambda pts, col: '<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" fill="{col}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"/>'
            o.append(''.join(pl([a0[i], a1[i], a1[i + 1], a0[i + 1]], _cs_shade(fill, 1.22)) for i in range(n)) + pl(a1, fill))
        o.extend(s.over); o.append('</svg>')
        return ''.join(o)


def _cs_scene(f, name, mode='n', dz=0, dy=0):
    """the couch base and its surroundings, part by part (the numbers are shelfdata.py's)"""
    b = lambda *a, fill=_CS_WOOD: f.box(*a, fill, mode, dz=dz, dy=dy)
    if name == 'back': b(COUCH_X0, C0, 0, RAIL_T, BR_Z0, DECK_U)
    elif name == 'end':
        for x in END_X: b(x, x + RAIL_T, RAIL_T, FR_Y - RAIL_T, BR_Z0, DECK_U)
    elif name == 'cross':
        for x in CROSS_X: b(x, x + RAIL_T, RAIL_T, FR_Y - RAIL_T, BR_Z0, DECK_U)
    elif name == 'front': b(COUCH_X0, C0, FR_Y - RAIL_T, FR_Y, BR_Z0, DECK_U)
    elif name == 'posts':
        for px in POST_X: b(px, px + POST, POST_Y[0], POST_Y[1], .6, BR_Z0, fill=_CS_HARD); f.box(px + .15, px + POST - .15, POST_Y[0] + .15, POST_Y[1] - .15, 0, .6, _CS_DK, mode, dz=dz, dy=dy)
    elif name == 'deck':
        for x0, x1, y0, y1 in ((COUCH_X0, LID_X0, 0, HS_Y0), (LID_X1, C0, 0, HS_Y0), (LID_X0, LID_X1, 0, LID_Y0), (LID_X0, LID_X1, LID_Y1, HS_Y0)): b(x0, x1, y0, y1, DECK_U, DECK_T, fill=_CS_PLY)
    elif name == 'strip': b(COUCH_X0, C0, HS_Y0, CB_Y1, DECK_U, DECK_T, fill=_CS_HARD)
    elif name == 'lid':
        b(LID_X0 + .125, LID_X1 - .125, LID_Y0 + .125, LID_Y1 - .125, DECK_U, DECK_T, fill='#F3E6C2'); b(FSLOT_X0, FSLOT_X1, FSLOT_Y0, FSLOT_Y1, DECK_T, DECK_T + .06, fill='#2B2D31')      # with its finger slot (a dark mark on top)
    elif name in ('ledges', 'ledgesf', 'ledgesr'):      # all four, or only the flat ones (front, west: they go with the deck) or only the two on edge on the rails' faces (back, east: they stay on the frame)
        for (x0, x1, y0, y1), lh, onr in zip(LEDGES, LEDGE_H, LEDGE_ON_RAIL):
            if (name == 'ledgesf' and onr) or (name == 'ledgesr' and not onr): continue
            b(x0, x1, y0, y1, DECK_U - lh, DECK_U, fill='#9A6B3A')
    elif name == 'hinges':
        for hc in HINGE_C: b(hc - HINGE_L / 2, hc + HINGE_L / 2, HS_Y0, CB_Y1 + .1, DECK_U - .35, DECK_U, fill='#55595F')
    elif name == 'leaf': b(LEAF_X0, LEAF_X0 + LEAF_W, CB_Y1 + .12, CB_Y1 + .87, .25, DECK_U - .12, fill=_CS_AMB)
    elif name == 'box':       # the gear box: two sides (notched at the back for the wheel well) and the top plate
        for sx in (BOX_X0, BOX_X1 - BOX_T):
            f.box(sx, sx + BOX_T, SIDE_NOTCH[0], BOX_D, 0, BOX_ZB, '#8A6B4D', mode, dz=dz, dy=dy); f.box(sx, sx + BOX_T, 0, SIDE_NOTCH[0], SIDE_NOTCH[1], BOX_ZB, '#8A6B4D', mode, dz=dz, dy=dy)
        f.box(BOX_X0, BOX_X1, 0, BOX_D, BOX_ZB, BOX_ZT, '#D6B27A', mode, dz=dz, dy=dy)
    elif name == 'backboard': f.disc(BB_X0, BB_X1, BB_CY, BB_R, BB_Z0, '#C9A263', mode, dz=dz, dy=dy)
    elif name == 'cleat': f.box(CLEAT_X0, C0, CLEAT_Y0, CLEAT_Y1, CLEAT_Z0, CLEAT_Z1, _CS_HARD, mode, dz=dz, dy=dy)
    elif name == 'closet': f.box(C0, C0 + 3, 0, CB_Y1 - 1, 0, 28, '#C9CCD1', 'g', dz=dz, dy=dy)
    elif name == 'legs':      # the three back legs: legs of the couch base (user, 2026-12-01), screwed to the wall, with the same T-nut and foot as the posts
        for bx in BLK_X:
            f.box(bx - BLK_W / 2, bx + BLK_W / 2, 0, BLK_D, .6, BR_Z0, _CS_HARD, mode, dz=dz, dy=dy); f.box(bx - BLK_W / 2 + .15, bx + BLK_W / 2 - .15, .15, BLK_D - .15, 0, .6, _CS_DK, mode, dz=dz, dy=dy)
    elif name == 'gear':      # the gear on the box's plate, for context
        for u, c in ((INV, '#7C8087'), (DC, '#5A7FA8'), (CHG, '#7FA98A')): f.box(u['x0'], u['x1'], u['y0'], u['y1'], BOX_ZT, BOX_ZT + u['h'], c, 'n', dz=dz, dy=dy)
    elif name == 'floor':
        f.under.append('<polygon points="' + ' '.join('%.1f,%.1f' % f.p(x, y, 0) for x, y in ((0, 0), (78, 0), (78, 30), (0, 30))) + '" fill="#F3EFE4" stroke="#B5B0A0" stroke-width="1"/>')
        f.under.append('<polygon points="' + ' '.join('%.1f,%.1f' % f.p(x, 0, z) for x, z in ((0, 0), (78, 0), (78, 30), (0, 30))) + '" fill="#EDE8DA" fill-opacity=".55" stroke="#B5B0A0" stroke-width="1"/>')


_CS_FRAME = ('back', 'end', 'cross', 'front')
_CS_BASE = ('back', 'end', 'cross', 'front', 'posts', 'deck', 'strip', 'ledges', 'lid', 'hinges')


# ---------------------------------------------------------------- the drawings, one for each step
def _cs_base_fig(w=940, h=470, S=9.4, oy=420):
    return _CSFig(w, h, S, 36, oy)


def _cs_f_cut():
    """step 1: where each piece comes from: the plywood sheet and the boards"""
    W, H = 940, 700; o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>Cut layout: the plywood sheet and the boards</title><rect width="{W}" height="{H}" fill="#fff"/>']
    S = 6.0; X0, Y0 = 30, 52
    o.append(_cs_t(X0, 30, '3/4 in birch plywood, one 4 x 8 ft sheet (long sides along the 8 ft edge)', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(X0, Y0, 96 * S, 48 * S, '#F4EEDF', _CS_INK, 1.5))
    dk = COUCH_LEN; dh = HS_Y0; lf = LEAF_W
    o.append(_cs_r(X0, Y0, dk * S, dh * S, _CS_HIF, _CS_HI, 2)); o.append(_cs_t(X0 + 8, Y0 + 20, 'RB7  deck blank  69 x 24 1/2', 13, _CS_INK, 'start', 700))
    ox0, ox1, oy0, oy1 = LID_X0 - COUCH_X0, LID_X1 - COUCH_X0, LID_Y0, LID_Y1
    o.append(_cs_r(X0 + ox0 * S, Y0 + oy0 * S, (ox1 - ox0) * S, (oy1 - oy0) * S, '#fff', _CS_RED, 1.4, '5 3'))
    o.append(_cs_t(X0 + (ox0 + ox1) / 2 * S, Y0 + (oy0 + oy1) / 2 * S - 4, f'opening {fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)}', 12, _CS_RED, 'middle', 600)); o.append(_cs_t(X0 + (ox0 + ox1) / 2 * S, Y0 + (oy0 + oy1) / 2 * S + 12, 'lid blank (RB8)', 11.5, _CS_RED, 'middle', 400))
    o.append(_cs_t(X0 + (dk + 1.5) * S, Y0 + 40, 'the opening is cut out of the middle', 11.5, _CS_MUT, 'start', 400)); o.append(_cs_t(X0 + (dk + 1.5) * S, Y0 + 55, 'of the blank (plunge cut)', 11.5, _CS_MUT, 'start', 400))
    kerf = .5
    o.append(_cs_r(X0, Y0 + (dh + kerf) * S, lf * S, 20 * S, _CS_HIF, _CS_HI, 2)); o.append(_cs_t(X0 + 8, Y0 + (dh + kerf) * S + 20, 'RB11  leaf  68 3/4 x 20', 13, _CS_INK, 'start', 700))
    o.append(_cs_t(X0 + 8, Y0 + (dh + kerf) * S + 38, '(vent opening, bracket places, hinge holes and edge banding come later: the leaf steps)', 11.5, _CS_MUT, 'start', 400))
    o.append(_cs_t(X0 + 96 * S - 10, Y0 + 48 * S - 8, 'scrap', 11.5, _CS_MUT, 'end', 400))
    o.append(_cs_dim(X0, Y0 + 48 * S, X0 + 96 * S, Y0 + 48 * S, '96', 18, _CS_MUT)); o.append(_cs_dim(X0 + 96 * S, Y0, X0 + 96 * S, Y0 + 48 * S, '48', -18, _CS_MUT))
    # the boards
    B0 = 404; S2 = 5.4; o.append(_cs_t(X0, B0 - 14, 'Boards: 2x4 pine rails, 1x2 pine legs, hardwood (poplar, oak or maple) for the rest; each piece at its length, 1/8 in saw cut allowed', 13, _CS_INK, 'start', 700))
    rows = [('2x4 x 8 ft  (1)', 96, [('RB1  back rail', 69), ('RB4  rail', RAIL_SHORT)]), ('2x4 x 8 ft  (2)', 96, [('RB3  front rail', 69), ('RB4  rail', RAIL_SHORT)]), ('2x4 x 8 ft  (3)', 96, [('RB4  rail', RAIL_SHORT), ('RB4  rail', RAIL_SHORT)]),
            ('1x2 x 8 ft  (1)', 96, [('RB15  hinge strip', 69)]), ('1x2 x 8 ft  (2)', 96, [('RB17  ledge', LID_X1 - LID_X0 + LEDGE_T), ('RB17  ledge', LID_X1 - LID_X0 + LEDGE_T), ('ledge', LID_Y1 - LID_Y0 - 2 * LEDGE_T), ('ledge', LID_Y1 - LID_Y0 - 2 * LEDGE_T)]), ('1x2 pine x 8 ft  (3)', 96, [('RB13  leg', LEG_CUT), ('RB13  leg', LEG_CUT), ('RB13  leg', LEG_CUT), ('RB13  leg', LEG_CUT)]), ('2x2 x 8 ft', 96, [('RB5  post', 15.75), ('RB5  post', 15.75), ('RB5  post', 15.75), ('RB20  back leg', 15.75), ('RB20  back leg', 15.75), ('RB20  back leg', 15.75)])]
    y = B0
    for name, total, pcs in rows:
        hh = 20; o.append(_cs_t(X0, y + 14, name, 11.5, _CS_MUT, 'start', 600)); x = X0 + 112
        o.append(_cs_r(x, y, total * S2, hh, '#F4EEDF', _CS_INK, 1))
        xx = x
        for k, (lab, ln) in enumerate(pcs):
            o.append(_cs_r(xx, y, ln * S2, hh, _CS_HIF, _CS_HI, 1.6)); fits = ln * S2 > len(lab) * 5.6
            if fits: o.append(_cs_t(xx + 4, y + 14, lab, 11, _CS_INK, 'start', 600))
            o.append(_cs_t(xx + ln * S2 - 3, y + hh + 11, fr8(ln), 10, _CS_MUT, 'end', 400))
            xx += ln * S2 + .125 * S2
        y += 36
    o.append(_cs_t(X0, y + 14, 'Left over: about 5 in of 2x4 on boards (1) and (2), about 52 in of 2x4 on board (3) and about 19 in of the third 1x2. The cleat and the gear box are on the earlier pages.', 11.5, _CS_MUT, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_ladder():
    f = _cs_base_fig(); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front'], hl=_CS_FRAME)
    f.label(40, 0.4, DECK_U, 'back rail RB1: 69 long, 2x4 on edge', dx=80, dy=-34)
    f.label(COUCH_X0 + .4, 12, DECK_U, 'end rail RB4 (one at each end)', dx=34, dy=-40)
    f.label(CROSS_X[0] + .4, 12, DECK_U, 'cross rail RB4 (at 26 and 46)', dx=10, dy=-52)
    f.label(20, FR_Y, DECK_U, 'front rail RB3: 69 long', dx=-30, dy=62)
    a, b = f.p(COUCH_X0 - 2.2, 0, DECK_U + .3), f.p(COUCH_X0 - 2.2, FR_Y, DECK_U + .3)
    f.over.append(_cs_dim(a[0], a[1], b[0], b[1], '24 1/2', -12, _CS_BLU))
    f.note(560, 372, 'Tops flush. The front rail\'s front face is 24 1/2 in from the|back face of the back rail. Check that both diagonals of the|whole ladder (corner to corner) are the same length.', 12)
    return f.render('The ladder: back rail, end rails, cross rails and front rail')


def _cs_f_posts():
    f = _cs_base_fig(h=520, oy=420); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front'])
    f.parts(['posts', 'legs'], hl=('posts', 'legs'))
    f.label(BLK_X[2] + .75, .75, 7, 'back leg RB20 (3): the old wall blocks,|against the wall, under the back rail', dx=-20, dy=88, sz=11.5)
    f.label(POST_X[0] + .7, POST_Y[1] - .7, 7, 'post RB5 (3): 15 3/4 long, 1 1/2 square,|under the corner of the end and front rails', dx=60, dy=104, sz=11.5)
    f.label(POST_X[1] + .75, POST_Y[1] - .7, 7, 'the second post: at 41 1/2 to 43 in along', dx=60, dy=70)
    f.label(POST_X[2] + .75, POST_Y[1] - .7, 7, 'the third post, at the east front corner:|71 3/4 to 73 1/4 in along, in front of the gear box', dx=-60, dy=104, sz=11.5)
    f.label(POST_X[1] + .75, POST_Y[1] - .75, .3, '3/8-16 T-nut and leveling foot', dx=70, dy=52)
    # the inset: the foot
    x0, y0 = 650, 40
    o = [_cs_r(x0, y0, 250, 190, '#fff', '#B5B0A0', 1)]
    o.append(_cs_t(x0 + 10, y0 + 20, 'The foot, in section', 12, _CS_INK, 'start', 700))
    px, pw = x0 + 95, 60
    o.append(_cs_r(px, y0 + 36, pw, 100, _CS_HARD, _CS_INK, 1.3)); o.append(_cs_t(px + pw / 2, y0 + 90, 'post', 12, _CS_INK, 'middle', 600))
    o.append(_cs_r(px + pw / 2 - 12, y0 + 122, 24, 14, '#8A8F96', _CS_INK, 1.2)); o.append(_cs_l(px + pw / 2, y0 + 136, px + pw / 2, y0 + 168, '#8A8F96', 5))
    o.append(_cs_r(px + pw / 2 - 22, y0 + 168, 44, 8, _CS_DK, _CS_INK, 1)); o.append(_cs_t(px + pw + 12, y0 + 133, '3/8-16 T-nut', 11, _CS_INK, 'start', 600)); o.append(_cs_t(px + pw + 12, y0 + 172, 'leveling foot', 11, _CS_INK, 'start', 600))
    f.over.append(''.join(o))
    f.note(40, 490, 'Fit the T-nut and the foot before you glue: drill a 7/16 in hole in the bottom end of each post, tap the T-nut in,', 12, _CS_INK, 'start', 400); f.note(40, 506, 'then screw the foot in until the post and foot together are about 16 3/4 in long.', 12, _CS_INK, 'start', 400)
    return f.render('The three posts and three back legs with their T-nuts and feet')


_hs_pos = ', '.join(fr16(x - COUCH_X0) for x in HS_SCREW_X[:-1]) + ' and ' + fr16(HS_SCREW_X[-1] - COUCH_X0)
def _cs_f_deck():
    """step 4: the deck blank from above, with the opening measured from the west end and the back edge (user, 2026-12-04: 'where is the opening going to be?'), the ledges and the hinge strip"""
    W, H = 940, 540; S = 10.2; X0, Y0 = 120, 112
    X = lambda x: X0 + S * (x - COUCH_X0); Y = lambda y: Y0 + S * y
    A, B, C, D = X(COUCH_X0), X(LID_X0), X(LID_X1), X(C0)
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The deck from above: where the opening goes, strip, ledges</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(_cs_t(X0 - 90, 26, 'The deck plywood from above (69 x 24 1/2): measure from its WEST end and from its BACK edge', 13, _CS_INK, 'start', 700))
    o.append(_cs_t(A, 50, 'WEST end = the rear-door end', 11.5, _CS_RED, 'start', 700)); o.append(_cs_t(D, 50, 'EAST end = the closet end', 11.5, _CS_RED, 'end', 700))
    o.append(_cs_l(X0 - 6, Y0 - 6, X(C0) + 6, Y0 - 6, _CS_INK, 4)); o.append(_cs_t(A, Y0 - 12, 'wall = the BACK edge of the deck', 11, _CS_MUT, 'start', 400))
    o.append(_cs_r(A, Y(0), S * COUCH_LEN, S * HS_Y0, _CS_PLY, _CS_INK, 1.4))
    o.append(_cs_r(A, Y(HS_Y0), S * COUCH_LEN, S * HS_W, _CS_HIF, _CS_HI, 2))
    o.append(_cs_r(B, Y(LID_Y0), S * (LID_X1 - LID_X0), S * (LID_Y1 - LID_Y0), '#fff', _CS_RED, 1.6, '6 4'))
    for lx0, lx1, ly0, ly1 in LEDGES: o.append(_cs_r(X(lx0), Y(ly0), S * (lx1 - lx0), S * (ly1 - ly0), '#9A6B3A', '#3E230B', 1, '', .55))
    o.append(_cs_t((B + C) / 2, Y((LID_Y0 + LID_Y1) / 2), 'opening for the gear lid', 12.5, _CS_RED, 'middle', 700)); o.append(_cs_t((B + C) / 2, Y((LID_Y0 + LID_Y1) / 2) + 17, f'{fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)}', 12, _CS_RED, 'middle', 400))
    # the chain along the back edge (from the west end): 45, 22 1/2, 1 1/2, and the chain down the west end (from the back edge): 1 1/2, 20, 3
    for x0, x1, t in ((A, B, fr16(LID_X0 - COUCH_X0)), (B, C, fr16(LID_X1 - LID_X0)), (C, D, fr16(C0 - LID_X1))): o.append(_cs_dim(x0, Y(0), x1, Y(0), t, -30, _CS_RED if t != fr16(LID_X1 - LID_X0) else _CS_INK, 12.5))
    for y0, y1, t in ((0, LID_Y0, fr16(LID_Y0)), (LID_Y0, LID_Y1, fr16(LID_Y1 - LID_Y0)), (LID_Y1, HS_Y0, fr16(HS_Y0 - LID_Y1))): o.append(_cs_dim(A, Y(y0), A, Y(y1), t, 40, _CS_RED if t != fr16(LID_Y1 - LID_Y0) else _CS_INK, 12.5))
    for x in (B, C): o.append(_cs_l(x, Y(LID_Y0), x, Y(0) - 30, _CS_RED, 1, '3 3'))
    for y in (LID_Y0, LID_Y1): o.append(_cs_l(A - 40, Y(y), B, Y(y), _CS_RED, 1, '3 3'))
    o.append(_cs_t(B - 10, Y(LID_Y1) + 16, 'brown: the 4 lid ledges (2 flat under the deck, 2 on the rails)', 11, '#5A3A00', 'end', 600))
    # the screws through the strip's front face into the plywood edge (HW33), between the hinge halves
    for bx in HS_SCREW_X:
        o.append(_cs_l(X(bx), Y(HS_Y0 + HS_W), X(bx), Y(HS_Y0 - 1), _CS_INK, 1.6, '4 2')); o.append(f'<circle cx="{X(bx):.1f}" cy="{Y(HS_Y0 + HS_W):.1f}" r="3.4" fill="{_CS_INK}"/>')
    for hx in HINGE_C: o.append(_cs_r(X(hx - HINGE_L / 2), Y(HS_Y0), S * HINGE_L, S * HS_W, 'none', _CS_MUT, 1, '3 3'))
    for k, tx in enumerate(['black dots: the 10 screws (HW33), driven back through', "the strip's front face 1 in into the plywood edge;", 'dotted boxes: where the five hinge halves go later,', 'so no screw is in line with one']):
        o.append(_cs_t(A + 16, Y(9) + 16 * k, tx, 11.5, _CS_INK if k < 2 else _CS_MUT, 'start', 400))
    o.append(_cs_t(A, Y(26) + 18, 'FRONT edge = the aisle side: hinge strip RB15, 3/4 x 1 1/2 hardwood (orange), glued on after the opening is cut', 12, _CS_INK, 'start', 700))
    o.append(_cs_dim(A, Y(26), D, Y(26), '69', 36, _CS_MUT)); o.append(_cs_dim(D, Y(HS_Y0), D, Y(26), '1 1/2', 14, _CS_MUT))
    o.append(_cs_t(A, Y(26) + 70, 'The numbers in red are what you measure on the bench: the opening starts 45 in from the west end and 1 1/2 in from the back edge,', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(A, Y(26) + 88, 'and leaves 1 1/2 in at the east end and 3 in at the front edge. (In the van that is 50 to 72 1/2 in along the wall, because the couch starts at 5.)', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(A, Y(26) + 106, 'There is no hand slot in the deck: the handholds go under your rear backboard.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_deckon():
    f = _cs_base_fig(h=620, oy=565); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front', 'posts', 'ledgesr'])      # the back and east ledges are already on the rails' faces
    lift = 9
    f.parts(['deck', 'strip', 'ledgesf'], hl=('deck', 'strip'), dz={'deck': lift, 'strip': lift, 'ledgesf': lift})
    for x in (14, 30, 46, 62):
        f.line((x, .4, DECK_U + lift - .2), (x, .4, DECK_U), '#6B675C', 1, '4 3', under=True)
    f.line((COUCH_X0 + .4, 12, DECK_U + lift), (COUCH_X0 + .4, 12, DECK_U + .2), _CS_BLU, 1.4, '5 4'); f.line((C0 - .4, 12, DECK_U + lift), (C0 - .4, 12, DECK_U + .2), _CS_BLU, 1.4, '5 4')
    _cs_scene(f, 'backboard', 'h', dz=lift)
    f.arrow((40, 12, DECK_U + lift + 3.2), (40, 12, DECK_U + lift + 1.3 - 1.0))
    f.label(BB_X0 + .4, BB_CY, BB_Z1 + lift - 1, 'backboard RB19 (half moon), glued on|the deck over the west end rail', dx=40, dy=-12)
    f.label(60, 3, DECK_T + lift, 'deck RB7 with the hinge strip RB15 glued on', dx=-130, dy=-30)
    f.label(24, FR_Y - .4, DECK_U - .2, 'the front rail stands 1 1/2 in back:|the strip overhangs it', dx=70, dy=100)
    f.label(LID_X1, LID_Y1, DECK_U + lift - .4, 'lid ledges RB17: two flat under the deck,|two on edge on the back and east rails', dx=-10, dy=60)
    f.note(600, 455, 'Glue the rail tops, then screw down:|#8 x 1 1/4 in every 8 in, pilot holes,|countersunk, into every rail', 12)
    f.note(40, 600, 'The deck\'s back edge is flush with the back face of the back rail. Keep the glue off the underside of the strip.', 12, _CS_INK, 'start', 400)
    return f.render('The deck laid on the frame')


def _cs_f_dry():
    """step 6: set the base in the van: the cleat, the back legs screwed to the wall, the dowels and paint marks"""
    f = _cs_base_fig(h=560, oy=500); f.parts(['floor']); f.parts(['closet', 'box', 'gear', 'cleat'])
    lift = 12
    for n in _CS_BASE + ('legs',): _cs_scene(f, n, 'n', dz=lift)
    # the dowels: red pegs on the cleat top
    def peg(x, y, ztop): f.box(x - .19, x + .19, y - .19, y + .19, ztop, ztop + 1, _CS_RED, 'n')
    for y in CLEAT_DOWELS: peg(C0 - .375, y, CLEAT_Z1)
    f.arrow((26, 12, DECK_U + lift + 3), (26, 12, DECK_U + lift + .2), _CS_HI)
    for bx in BLK_X:
        for z in BLK_SCREW_Z: f.line((bx - .5, 0, z + lift), (bx + .5, 0, z + lift), _CS_RED, 3)
    f.label(BLK_X[1], .75, BLK_SCREW_Z[1] + lift, 'after lowering: 4 screws #8 x 3 in in each back leg|into S1 (3 up) and S2 (12 up)', dx=-20, dy=-20, col=_CS_RED)
    f.label(C0 - .375, CLEAT_DOWELS[0], CLEAT_Z1 + 1, '2 dowels in the cleat|(6 and 18 in out from the wall)', dx=-30, dy=-70, col=_CS_RED)
    f.note(40, 520, 'Dab paint on each dowel tip, lower the base straight down, lift it, and the paint marks where the two holes go.', 12, _CS_INK, 'start', 600)
    f.note(40, 538, 'Drill 3/8 in holes 3/4 in deep in the underside of the east end rail over the cleat. Then lower it again and screw the back legs to the wall.', 12, _CS_INK, 'start', 400)
    return f.render('Lowering the couch base into the van: the dowel holes and the back legs screwed to the wall')


def _cs_f_lid():
    f = _cs_base_fig(h=520, oy=410); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front', 'posts', 'deck', 'strip', 'ledges'])
    f.parts(['lid'], hl=('lid',), dz={'lid': 9})
    f.line(((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_U + 9), ((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_U + .3), _CS_BLU, 1.4, '5 4', under=True)
    f.label(LID_X0 + 4, LID_Y1, DECK_T + 9, 'gear lid RB8: 1/8 in clearance all round,|finger slot 1 1/2 x 5 near the front edge', dx=-100, dy=-46)
    f.note(40, 480, 'Cut the lid from the piece that came out of the opening: trim 1/8 in off every edge, ease the edges, cut the finger slot (1 1/2 x 5 in, rounded ends, centered across the lid,', 12, _CS_INK, 'start', 400)
    f.note(40, 496, 'its front edge 1 5/8 in behind the lid\'s front edge) and finish it like the deck. It must lie flat on the four ledges under the deck, flush with the deck, and not rock.', 12, _CS_INK, 'start', 400)
    return f.render('The gear lid in its opening')


def _cs_f_leaf():
    """the leaf, seen from the back (inside) face with the hinge edge at the top: hinges, vent, the four bracket places and the cord corridor (user, 2026-12-01: there are no leg slots now)"""
    W, H = 940, 440; S = 12.0; X0, Y0 = 50, 84
    X = lambda v: X0 + S * v; Y = lambda d: Y0 + S * d          # v: along the leaf from its rear end; d: down from the hinge edge
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The leaf: hinges at the top edge, the vent and the four bracket places</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(_cs_t(X0, 28, 'The leaf RB11 from its back face, hanging: hinge edge at the top, no slots', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(X(0), Y(0), S * LEAF_W, S * 20, _CS_AMB, _CS_INK, 1.6, '', .85))
    for k, hc in enumerate((5, 19.75, 34.5, 49.25, 63.75)):
        o.append(_cs_r(X(hc - 1.75), Y(0), S * 3.5, S * 1.5, '#55595F', '#111', 1.2)); o.append(_cs_t(X(hc), Y(0) - 8, f'hinge {k + 1}', 11, _CS_INK, 'middle', 600))
    vv0, vv1 = VENT_X0 - LEAF_X0, VENT_X1 - LEAF_X0
    o.append(_cs_r(X(vv0), Y(VENT_DROP), S * (vv1 - vv0), S * VENT_H, '#fff', _CS_RED, 1.6, '', 1, 6)); o.append(_cs_t(X((vv0 + vv1) / 2), Y(VENT_DROP + VENT_H / 2) + 4, 'vent opening 4 x 14', 12, _CS_RED, 'middle', 700))
    o.append(_cs_t(X((vv0 + vv1) / 2), Y(VENT_DROP + VENT_H) + 15, '14 wide, top 3 in under the hinge edge', 11, _CS_MUT, 'middle', 400))
    o.append(_cs_r(X(1), Y(20 - CORR_U - 1.3), S * (CORD_X + .7 - LEAF_X0 - 1), S * 2.6, _CS_RED, _CS_RED, 1, '4 3', .07))
    o.append(_cs_t(X(1) + 4, Y(20 - CORR_U) + 4, f'cord corridor, {fr8(CORR_U)} in up from the free edge (the next step)', 11.5, _CS_RED, 'start', 600))
    for i in range(4):
        c = LEG_X[i] - LEAF_X0; d = 20 - LEG_U[i]
        o.append(_cs_r(X(min(c, c + LEG_DIR[i] * LEG_L)), Y(d - LEG_W / 2), S * LEG_L, S * LEG_W, '#D6B56F', _CS_INK, 1, '4 3', .35))
        o.append(_cs_r(X(c - BRK_PLATE_W / 2), Y(d - BRK_PLATE_U / 2), S * BRK_PLATE_W, S * BRK_PLATE_U, '#9AA1A8', '#555', 1.2))
        o.append(f'<circle cx="{X(c):.1f}" cy="{Y(d):.1f}" r="3.5" fill="{_CS_INK}"/>'); o.append(_cs_t(X(c) + (-BRK_PLATE_W / 2 * S if i == 0 else (-BRK_PLATE_W / 2 * S - 4 if i == 3 else 0)), Y(d - BRK_PLATE_U / 2) + 15 if i % 2 == 0 else Y(d - BRK_PLATE_U / 2) - 5, f'leg {i + 1}: pin at {fr16(c)}', 11, _CS_INK, 'start' if i == 0 else ('end' if i == 3 else 'middle'), 700))
    o.append(_cs_t(X(8), Y(20) + 46, 'dashed: where each folded leg lies (legs 1, 2 and 3 fold toward the closet, leg 4 toward the rear doors)', 11.5, _CS_MUT, 'start', 400))
    o.append(_cs_dim(X(0), Y(20), X(LEAF_W), Y(20), '68 3/4', 18, _CS_MUT)); o.append(_cs_dim(X(LEAF_W), Y(0), X(LEAF_W), Y(20), '20', 26, _CS_MUT))
    o.append(_cs_dim(X(0), Y(0) - 30, X(5), Y(0) - 30, '5', -2, _CS_MUT, 10.5)); o.append(_cs_dim(X(5), Y(0) + 30, X(19.75), Y(0) + 30, '14 3/4 between hinges', 12, _CS_MUT, 10.5))
    o.append(_cs_dim(X(0) - 18, Y(20 - LEG_U[0]), X(0) - 18, Y(20), '', -2, _CS_MUT)); o.append(_cs_t(X(0) - 24, Y(20 - LEG_U[0] / 2) + 4, fr8(LEG_U[0]), 11, _CS_MUT, 'end', 600))
    o.append(_cs_t(X0, Y(20) + 66, f'Mark the four pins {fr16(LEG_X[0] - LEAF_X0)}, {fr16(LEG_X[1] - LEAF_X0)}, {fr16(LEG_X[2] - LEAF_X0)} and {fr16(LEG_X[3] - LEAF_X0)} in from the rear end, in two rows: {fr8(LEG_U[0])} in up from the free edge (legs 1 and 3), {fr8(LEG_U[1])} in (legs 2 and 4).', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(X0, Y(20) + 82, 'Band the edges (iron-on birch banding: my suggestion), sand to 150 and finish like the deck. Both faces stay flat: the legs, brackets and cords are on the back face.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_leg():
    """a leg on its bracket: lying flat on the back of the hanging leaf (left) and dropped to upright with the leaf level (right), sections from the rear"""
    W, H = 940, 380; S = 11.0
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>A leg on its bracket, lying flat and standing</title><rect width="{W}" height="{H}" fill="#fff"/>']
    gx = 40
    o.append(_cs_t(gx, 28, 'Day: the leaf hangs, the legs lie flat on its back (end-on)', 13, _CS_INK, 'start', 700))
    x0, top, ht = 250, 54, 20 * S
    o.append(_cs_r(x0, top, .75 * S, ht, _CS_AMB, _CS_INK, 1.5, '', .9))
    for u in sorted(set(LEG_U)):
        yc = top + ht - u * S
        o.append(_cs_r(x0 - BRK_PLATE_T * S, yc - BRK_PLATE_U / 2 * S, BRK_PLATE_T * S, BRK_PLATE_U * S, '#9AA1A8', '#555', 1))
        for sg in (-1, 1): o.append(_cs_r(x0 - (BRK_PLATE_T + .6) * S, yc + sg * (LEG_W / 2 + .03) * S - (BRK_EAR_T * S if sg > 0 else 0), .6 * S, BRK_EAR_T * S, '#9AA1A8', '#555', 1))
        o.append(_cs_r(x0 - (LEG_PIN_DROP + LEG_T / 2) * S, yc - LEG_W / 2 * S, LEG_T * S, LEG_W * S, '#D6B56F', _CS_INK, 1.2))
        o.append(_cs_l(x0 - LEG_PIN_DROP * S, yc - (BRK_PLATE_U / 2 + .15) * S, x0 - LEG_PIN_DROP * S, yc + (BRK_PLATE_U / 2 + .15) * S, _CS_INK, 2.2))
    o.append(_cs_t(gx, top + ht - LEG_U[1] * S - 10, 'legs 2 and 4: 8 in up', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(gx, top + ht - LEG_U[0] * S + 4, 'legs 1 and 3: 3 1/2 in up', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_t(gx, top + 20, 'the pin (the dark line) points up', 11.5, _CS_INK, 'start', 400)); o.append(_cs_t(gx, top + 34, 'the leaf: upright while it hangs,', 11.5, _CS_INK, 'start', 400)); o.append(_cs_t(gx, top + 48, 'so gravity cannot drop a leg', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_t(x0 + 22, top + 10, 'hinge', 11, _CS_MUT, 'start', 600)); o.append(_cs_l(gx, top + ht, 420, top + ht, _CS_INK, 2)); o.append(_cs_t(x0 + 22, top + ht - 8, 'floor, 1/4 in under the free edge', 11, _CS_MUT, 'start', 400))
    ox = 520; floor = top + ht
    o.append(_cs_t(ox, 28, 'Night: the leaf is level, the legs stand', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(ox, top, 20 * S, .75 * S, _CS_AMB, _CS_INK, 1.5, '', .9))
    for u, op in ((LEG_U[1], .5), (LEG_U[0], 1)):
        px = ox + (20 - u) * S
        o.append(_cs_r(px - LEG_T / 2 * S, top + (.75 + LEG_PIN_DROP - LEG_PIN_END) * S, LEG_T * S, (LEG_BAR + LEG_PIN_END) * S, '#D6B56F', _CS_INK, 1, '', op))
        o.append(_cs_l(px, top + (.75 + LEG_PIN_DROP + LEG_BAR) * S, px, floor - 4, '#8A8F96', 4)); o.append(_cs_r(px - LEG_PAD_R * S, floor - 4, 2 * LEG_PAD_R * S, 4, _CS_DK, _CS_INK, 1))
        o.append(f'<circle cx="{px:.1f}" cy="{top + (.75 + LEG_PIN_DROP) * S:.1f}" r="4" fill="#fff" stroke="{_CS_INK}" stroke-width="1.6"/>')
    px1 = ox + (20 - LEG_U[0]) * S
    o.append(_cs_t(px1 + 22, top + 5 * S, 'pine leg, 18 3/4 below the pin', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(px1 + 22, top + 15 * S, 'foot sticks out about 1 in, set once', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_l(ox - 40, floor, ox + 20 * S + 50, floor, _CS_INK, 2)); o.append(_cs_t(ox + 2, top - 6, 'hinge', 11, _CS_MUT, 'start', 600)); o.append(_cs_t(px1 + 4, top - 6, f'land {fr8(46 - LEG_U[0])} and {fr8(46 - LEG_U[1])} in out', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_t(gx, 340, 'Each leg swings on a 1/4 in bolt through the bracket\'s ears; a second bolt beside it, on the side away from the fold, stops the leg at 90 degrees.', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(gx, 358, 'Folded, a leg and its bracket take about 7/8 in off the back of the leaf; the leaf stays flat on both faces.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_cord():
    """the cord: the back of the leaf from underneath, legs folded with the knob pulled, and legs down with the knob at rest (the same drawing as C3)"""
    W, H = 940, 560
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The cord, the knob and the cam cleat, seen from underneath</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(leaf_back_panel(60, True, 9.4, 60))
    o.append(leaf_back_panel(310, False, 9.4, 60))
    o.append(_cs_t(60, 540, 'Reach in under the free edge at the east end (right): the knob and the cleat are within about 18 in of it, 5 3/4 in in from the edge.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_hinges():
    W, H = 940, 560; S = 12.4; X0 = 36
    X = lambda x: X0 + S * (x - COUCH_X0); Y = lambda y: 170 + S * (y - 22)
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The five hinge halves on the underside of the hinge strip</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(_cs_t(X0, 28, 'The hinge strip seen from below (rear doors on the left, closet on the right)', 13, _CS_INK, 'start', 700)); o.append(_cs_t(X0, 46, 'five hinge halves, centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end of the leaf (it starts 1/8 in in from the couch end)', 12, _CS_MUT, 'start', 400))
    o.append(_cs_r(X(COUCH_X0), Y(HS_Y0), S * COUCH_LEN, S * HS_W, _CS_HARD, '#5A3A00', 1.6))
    o.append(_cs_r(X(COUCH_X0), Y(FR_Y - RAIL_T), S * COUCH_LEN, S * RAIL_T, _CS_WOOD, _CS_INK, 1))
    for px in POST_X: o.append(_cs_r(X(px), Y(POST_Y[0]), S * POST, S * (POST_Y[1] - POST_Y[0]), _CS_HARD, _CS_INK, 1))
    for k, hc in enumerate(HINGE_C):
        o.append(_cs_r(X(hc - HINGE_L / 2), Y(HS_Y0), S * HINGE_L, S * HS_W, _CS_HIF, _CS_HI, 2.2)); o.append(_cs_t(X(hc), Y(26) + 18, f'hinge {k + 1}', 11.5, _CS_INK, 'middle', 700)); o.append(_cs_t(X(hc), Y(26) + 32, fr16(hc), 10.5, _CS_MUT, 'middle', 400))
    o.append(_cs_t(X(COUCH_X0) + 6, Y(FR_Y - RAIL_T) - 6, 'front rail RB3, right behind the strip (nothing is in the way of any hinge)', 11, _CS_INK, 'start', 600))
    # the section of one hinge
    S2 = 52; bx, by = 120, 470
    sx = lambda y: bx + S2 * (y - 24.0); sz = lambda z: by - S2 * (z - 19.4)
    o.append(_cs_t(30, 360, 'One hinge, in section', 12.5, _CS_INK, 'start', 700))
    o.append(_cs_r(sx(24), sz(DECK_T), S2 * (HS_Y0 - 24.0), S2 * .75, _CS_PLY, _CS_INK, 1)); o.append(_cs_r(sx(HS_Y0), sz(DECK_T), S2 * HS_W, S2 * .75, _CS_HARD, '#5A3A00', 1.6))
    o.append(_cs_r(sx(HS_Y0), sz(DECK_U), S2 * 1.45, S2 * .1, '#55595F', '#111', 1)); o.append(f'<circle cx="{sx(CB_Y1 + .1):.1f}" cy="{sz(DECK_U - .1):.1f}" r="{S2 * .17:.1f}" fill="#55595F" stroke="#111" stroke-width="1.2"/>')
    o.append(_cs_r(sx(CB_Y1 + .12), sz(DECK_U - .12), S2 * .75, 90, _CS_AMB, '#5A3A00', 1.4, '', .9))
    o.append(_cs_t(sx(CB_Y1) + 52, sz(DECK_U) - 10, 'hinge half screwed up into the strip', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(sx(CB_Y1) + 52, sz(DECK_U) + 6, '(#8 x 5/8 in, four screws a half)', 11.5, _CS_INK, 'start', 400)); o.append(_cs_t(sx(CB_Y1) + 52, sz(DECK_U) + 40, 'other half on the leaf, which hangs below', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_t(sx(24) + 2, sz(DECK_T) - 6, 'deck 3/4', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(sx(HS_Y0) + 2, sz(DECK_T) - 6, 'strip', 11.5, '#5A3A00', 'start', 700))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_hang():
    f = _cs_base_fig(h=500, oy=410); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front', 'posts', 'deck', 'strip', 'ledges', 'hinges'])
    f.parts(['leaf'], hl=('leaf',), dy={'leaf': 0})
    for rx0, rx1 in ((ROD_W_X0, ROD_W_X1), (ROD_E_X0, ROD_E_X1)): f.line((rx0, CB_Y1 + .05, DECK_U - .12), (rx1, CB_Y1 + .05, DECK_U - .12), _CS_RED, 3.4)      # the two hinge rods (user, 2026-12-02)
    f.arrow((COUCH_X0 - 3.0, CB_Y1 + .5, DECK_U + 1.6), (COUCH_X0 + 3.2, CB_Y1 + .5, DECK_U - .1), _CS_RED, 2.2)      # the long rod goes in from the rear-door end
    f.arrow((C0 + 3.0, CB_Y1 + .5, DECK_U + 1.6), (C0 - 3.4, CB_Y1 + .5, DECK_U - .1), _CS_RED, 2.2)      # the short rod goes in from the closet end
    f.label(HINGE_C[1], CB_Y1 + .5, DECK_U - .12, 'long rod (about 38 in) through hinges 1 to 3,|pushed in from the rear-door end', dx=-10, dy=-86, col=_CS_RED)
    f.label(HINGE_C[4], CB_Y1 + .5, DECK_U - .12, 'short rod (about 23 in) through hinges 4 and 5,|pushed in from the closet end', dx=-20, dy=-86, col=_CS_RED)
    f.label(40, CB_Y1 + .9, 10, 'leaf RB11: hangs 1/4 in off the floor,|legs lying flat on its back', dx=-60, dy=46)
    f.note(40, 436, 'Hang the leaf on the five hinge halves, line the knuckles up, push the long rod in from the rear-door end|through hinges 1 to 3 and the short rod in from the closet end through hinges 5 and 4, clamp a collar on each|rod\'s inner end, swing it up, fold the legs down, and check it is level and the bed does not rock. Then two catches.', 12, _CS_INK, 'start', 400)
    return f.render('The leaf hung on its five hinges with the two rods in')


def _cs_f_test():
    """step 12: a side section: the person test, and the back legs screwed to the wall"""
    W, H = 940, 440; S = 10.5; Y = lambda y: 80 + S * y; Z = lambda z: 390 - S * z
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The couch base in place: the load test and the back legs screwed to the wall</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(_cs_t(40, 28, 'In place over the gear box, seen from the end (wall on the left, aisle on the right)', 13, _CS_INK, 'start', 700))
    o.append(_cs_l(Y(0), Z(0), Y(34), Z(0), _CS_INK, 2.4)); o.append(_cs_l(Y(0), Z(0), Y(0), Z(24), _CS_INK, 4))
    o.append(_cs_r(Y(-1.5), Z(12 + 1.75), S * 1.5, S * 3.5, '#7A4A1E', '#3E230B', 1.1, '', .9)); o.append(_cs_r(Y(-1.5), Z(3 + 1.75), S * 1.5, S * 3.5, '#7A4A1E', '#3E230B', 1.1, '', .9)); o.append(_cs_t(Y(-1.7), Z(12) + 4, 'S2', 11, '#3E230B', 'end', 600)); o.append(_cs_t(Y(-1.7), Z(3) + 4, 'S1', 11, '#3E230B', 'end', 600))
    o.append(_cs_r(Y(0), Z(BR_Z0 + 0), S * BLK_D, S * BR_Z0, _CS_HARD, '#5A3A00', 1.2, '', .95)); o.append(_cs_t(Y(1.8), Z(7), 'back leg RB20', 11.5, '#5A3A00', 'start', 700))
    for zz in BLK_SCREW_Z: o.append(_cs_l(Y(BLK_D + .5), Z(zz), Y(-1.2), Z(zz), _CS_RED, 2.6))
    o.append(_cs_t(Y(BLK_D + .8), Z(12) - 6, '2 screws #8 x 3 into S2', 11, _CS_RED, 'start', 700)); o.append(_cs_t(Y(BLK_D + .8), Z(3) - 6, '2 screws #8 x 3 into S1', 11, _CS_RED, 'start', 700))
    o.append(_cs_r(Y(0), Z(DECK_U), S * RAIL_T, S * BR_H, _CS_WOOD, _CS_INK, 1.2)); o.append(_cs_r(Y(FR_Y - RAIL_T), Z(DECK_U), S * RAIL_T, S * BR_H, _CS_WOOD, _CS_INK, 1.2)); o.append(_cs_t(Y(FR_Y - RAIL_T) - 4, Z(DECK_U - 1.75) + 4, 'front rail', 11, _CS_INK, 'end', 600))
    o.append(_cs_r(Y(0), Z(DECK_T), S * HS_Y0, S * .75, _CS_PLY, _CS_INK, 1.2)); o.append(_cs_r(Y(HS_Y0), Z(DECK_T), S * HS_W, S * .75, _CS_HARD, '#5A3A00', 1.5))
    o.append(_cs_r(Y(0), Z(SEAT_T), S * CB_Y1, S * CUSH, '#E6E1F3', '#7B3FA0', 1, '', .6)); o.append(_cs_t(Y(10), Z(PLAT + 2.5) + 3, 'seat cushion', 11.5, '#7B3FA0', 'middle', 600))
    o.append(_cs_r(Y(CB_Y1 + .12), Z(DECK_U - .12), S * .75, S * (DECK_U - .37), _CS_AMB, '#5A3A00', 1.2, '', .9))
    o.append(_cs_r(Y(0), Z(BOX_ZT), S * BOX_D, S * BOX_T, '#D6B27A', _CS_INK, 1)); o.append(_cs_r(Y(INV['y0']), Z(BOX_ZT + INV['h']), S * (INV['y1'] - INV['y0']), S * INV['h'], '#7C8087', _CS_INK, 1, '', .7)); o.append(_cs_t(Y(BOX_D) + 6, Z(BOX_ZT) + 4, 'gear box plate (does not touch the deck)', 11, _CS_MUT, 'start', 400))
    o.append(f'<polygon points="{Y(23):.1f},{Z(SEAT_T) - 4:.1f} {Y(23) - 7:.1f},{Z(SEAT_T) - 22:.1f} {Y(23) + 7:.1f},{Z(SEAT_T) - 22:.1f}" fill="{_CS_HI}"/>'); o.append(_cs_l(Y(23), Z(SEAT_T) - 22, Y(23), Z(SEAT_T) - 56, _CS_HI, 3))
    o.append(_cs_t(Y(23) + 14, Z(SEAT_T) - 44, 'a person sits on the front edge', 12, _CS_HI, 'start', 700)); o.append(_cs_t(Y(23) + 14, Z(SEAT_T) - 29, 'before the cushions go on: it should feel solid, about 1/16 in of give', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_dim(Y(CB_Y1 + 1.5), Z(0), Y(CB_Y1 + 1.5), Z(DECK_U - .25), '', 0, _CS_MUT))
    o.append(_cs_t(40, 424, 'The back legs are screwed to the wall (S1 and S2) and the two dowels in the cleat hold the east end; nothing is screwed to the gear box or the closet but the cleat.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_out():
    """step 13: taking the whole couch base out, in four pictures (user, 2026-11-30: 'show how the whole couch base can be lifted away')"""
    PW, PH = 470, 385; W, H = 2 * PW, 2 * PH + 56
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>Taking the whole couch base out: back legs unscrewed, leaf, lid, then the base lifts up and out</title><rect width="{W}" height="{H}" fill="#fff"/>']
    titles = ('1  Unscrew the back legs from the wall, cushions off', '2  Pull the two hinge rods, lift the leaf off', '3  Lift the gear lid out', '4  Two people lift the whole base up and out')
    base = ('back', 'end', 'cross', 'front', 'posts', 'legs', 'deck', 'strip', 'ledges', 'hinges')
    for k in range(4):
        ox, oy0 = (k % 2) * PW, (k // 2) * PH
        f = _CSFig(PW, PH, 4.9, 14, 318)
        _cs_scene(f, 'floor'); _cs_scene(f, 'closet'); _cs_scene(f, 'box'); _cs_scene(f, 'gear'); _cs_scene(f, 'cleat')
        if k == 0:
            for n in base + ('lid', 'leaf'): _cs_scene(f, n, 'g' if n == 'leaf' else 'n')
            _cs_scene(f, 'backboard'); _cs_scene(f, 'legs', 'h')
            for bx in BLK_X:
                for z in BLK_SCREW_Z: f.line((bx - .5, 0, z), (bx + .5, 0, z), _CS_RED, 3)
            f.label(BLK_X[1], .75, BLK_SCREW_Z[1], '4 screws in each back leg|(into S1 and S2): out first', dx=40, dy=-96, col=_CS_RED)
            f.note(14, PH - 14, 'orange: the three back legs (RB20), along the wall at ' + ', '.join(fr16(x) for x in BLK_X[:-1]) + ' and ' + fr16(BLK_X[-1]) + ' in', 11.5, _CS_RED, 'start', 700)
        elif k == 1:
            for n in base: _cs_scene(f, n)
            _cs_scene(f, 'backboard'); _cs_scene(f, 'lid'); _cs_scene(f, 'leaf', 'h', dz=15, dy=10)
            f.label(LEAF_X0 + LEAF_W / 2, CB_Y1 + 10, DECK_U + 15, 'the leaf (about 33 lb with its legs)|comes off its five hinges', dx=-60, dy=-30)
        elif k == 2:
            for n in base: _cs_scene(f, n)
            _cs_scene(f, 'backboard'); _cs_scene(f, 'lid', 'h', dz=9)
            f.label((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_T + 9, 'the lid (about 10 lb): fingers in|the slot, straight up', dx=-60, dy=-40)
        else:
            lift = 12
            for n in base: _cs_scene(f, n, 'h', dz=lift)
            _cs_scene(f, 'backboard', 'h', dz=lift)
            for x in BLK_X: f.line((x, .75, lift), (x, .75, 0), '#6B675C', 1, '4 3', under=True)
            f.arrow((COUCH_X0 + 3, 12, DECK_U + lift - 1), (COUCH_X0 + 3, 12, DECK_U + lift + 5.5))
            f.arrow((LID_X0 + 8, 12, DECK_U + lift - 1), (LID_X0 + 8, 12, DECK_U + lift + 5.5))
            f.label(COUCH_X0 + 3, 12, DECK_U + lift + 5.5, 'a hand in the handhold|under the backboard', dx=-6, dy=-30)
            f.label(LID_X0 + 8, 12, DECK_U + lift + 5.5, 'the other hand in the|lid opening', dx=10, dy=-30)
            f.arrow((COUCH_X0 + 22, 6, DECK_T + lift + 15), (COUCH_X0 - 4, 6, DECK_T + lift + 15), col=_CS_RED)
            f.note(PW - 30, 56, 'then out end first|through the rear doors', 11.5, _CS_RED, 'end', 700)
            f.note(14, PH - 14, 'the three back legs come up with the base; only the screw holes stay in S1 and S2', 11.5, _CS_INK, 'start', 600)
        body = f.render(titles[k]); body = body[body.index('<rect'):body.rindex('</svg>')]
        o.append(f'<g transform="translate({ox},{oy0})">' + body.replace(f'<rect width="{PW}" height="{PH}" fill="#fff"/>', '') + '</g>')
        o.append(_cs_t(ox + 14, oy0 + 24, titles[k], 13, _CS_INK, 'start', 700))
    o.append(_cs_l(PW, 8, PW, 2 * PH, '#D8D4C6', 1)); o.append(_cs_l(8, PH, W - 8, PH, '#D8D4C6', 1))
    o.append(_cs_t(30, H - 30, 'To put it back, do it in the reverse order: the base lowered over the dowels, the lid on its ledges, the leaf hung on its hinges', 12, _CS_INK, 'start', 400)); o.append(_cs_t(30, H - 14, 'and the two rods pushed in, the cushions on; and the back legs screwed to the wall again.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- the page: the steps, in building order
def _cs_steps():
    I = lambda v: fr16(v)
    return [
        ('Cut the wood', _cs_f_cut(), [
            'Mark every piece with its tag (RB1, RB3 and so on, as in the parts list of diagram C6) in pencil as you cut it. Saw kerf is about 1/8 in: the layout above allows for it.',
            '<b>Plywood:</b> from the one 3/4 in birch sheet cut the deck blank, 69 x 24 1/2 in, and the leaf, 68 3/4 x 20 in. The sheet is 48 in wide, so both fit with about 3 in to spare. Cut the long pieces along the 8 ft edge.',
            '<b>Boards:</b> the rails are 2x4 (user, 2026-12-02: "for the front and back rail and sides I\'ll use 2x4"; pine studs, 1 1/2 x 3 1/2 in actual: pick straight, dry ones). From the first 2x4 (8 ft) cut RB1, the back rail (69 in), and one RB4 (21 1/2 in). From the second 2x4 cut RB3, the front rail (69 in), and a second RB4 (21 1/2 in). From the third 2x4 cut the last two RB4 (21 1/2 in each). From the first 1x2 cut RB15, the hinge strip (69 in). From the second 1x2 cut the four lid ledges, RB17: two 23 1/4 in and two 18 1/2 in. From a third 1x2, pine (user, 2026-12-03: "i\'ll buy 1x2 pine"), cut the four leaf legs, RB13, 19 1/8 in each (about 19 in is left over). From the 8 ft 2x2 cut three posts, RB5, and three back legs, RB20 (the old wall blocks), 15 3/4 in each: six pieces, which just fit with the saw cuts.',
            '<b>Check:</b> every piece square and the right length. Lay them out by tag against the parts list; the cuts decide how well every joint closes.']),
        ('Build the ladder: back rail, end rails, cross rails and front rail', _cs_f_ladder(), [
            f'Work on a flat bench with the rails on edge. Stand the back rail (RB1) on edge. Glue and screw an end rail (RB4, 21 1/2 in) to each end of it (flush with the two ends of the 69 in back rail: the west one at 5 to 6 1/2 in along the wall and the east one at 72 1/2 to 74) and the two cross rails at 26 and 46 in along the wall, which is 21 and 41 in from the west end of the back rail, measured to their west faces (each 1 1/2 in thick): glue on the end grain and two #8 x 3 in screws through the back rail into each (pilot holes, or use pocket screws). Then glue and screw the front rail (RB3, 69 in) across the other ends of the four rails the same way.',
            'The front rail\'s front face ends up 24 1/2 in from the back face of the back rail (1 1/2 + 21 1/2 + 1 1/2 in, because every rail is 1 1/2 in thick): the rails stand 1 1/2 in back from where the deck\'s front edge will be, which leaves room for the hinges. Keep all the tops flush.',
            '<b>Check:</b> measure both diagonals of the whole ladder (69 x 24 1/2 in). If they differ, rack it square before the glue sets.']),
        ('Fit the posts, the back legs and their feet', _cs_f_posts(), [
            'Drill a 7/16 in hole in the bottom end of each post (check the barrel of the T-nuts in your kit and drill to match), tap in a 3/8-16 T-nut and screw in a heavy-duty 3/8-16 leveling foot (user, 2026-12-03: the 3/8-16 T-nut kit with a large base, about 1 3/8 in across, which sits inside the 1 1/2 in post). The foot adds about 1 in (its height range is about 3/4 to 1 3/4 in), so post and foot together reach the floor from the underside of the rails (16 3/4 in up).',
            f'Stand the first post under the corner where the west end rail meets the front rail (5 to 6 1/2 in along the wall: at the west end of the front rail). Stand the second under the front rail at 41 1/2 to 43 in along the wall (36 1/2 to 38 in from its west end), and the third (user, 2026-12-01: "Put another leg in front corner of the couch where the gear box is") at the east front corner, 71 3/4 to 73 1/4 in along the wall (66 3/4 to 68 1/4 in from the front rail\'s west end), just west of where the closet cleat will be and in front of the gear box (the box is 20 in deep, so its front edge is 3 1/2 in behind the post). Each stands 1/2 in proud of the front rail\'s face (23 1/2 to 25 in out from the wall), so the lawn chairs clear it. The posts are fixed permanently (user, 2026-11-30: "the deck can be put on permanent to the legs"): glue each post to the rail bottom and fix it with two pocket-hole screws (#8 x 1 1/4 in, fine thread for hardwood) drilled up from the post\'s back face into the rail\'s bottom edge (my suggestion: it makes the joint real; the plan only said glued and screwed). They are not removable legs: only the screw-out feet turn.',
            f'<b>The three back legs (RB20; user, 2026-12-01: "the three wall blocks are what I mean, instead of wall blocks, they\'ll be legs that I will screw into the furring strip on the wall. I\'ll unscrew it if the couch needs to be removed"):</b> make them exactly like the posts (the same T-nut and foot), and fix each under the back rail with glue and two pocket-hole screws drilled up from its aisle face: against the wall (flush with the back face of the back rail), centered at {BLK_X[0]}, {BLK_X[1]} and {BLK_X[2]} in from the back mark ({BLK_X[0]-COUCH_X0:g}, {BLK_X[1]-COUCH_X0:g} and {BLK_X[2]-COUCH_X0:g} in from the west end of the back rail). The one at {BLK_X[1]} in is the one you said "maybe, if needed": fit it only if the frame feels springy. They are part of the base and lift out with it; step 6 screws them to the wall.',
            'Stand the frame on its feet and turn the feet until the tops of all the rails are level.']),
        ('Cut the deck: lid opening, lid ledges and hinge strip', _cs_f_deck(), [
            'The deck is the 69 x 24 1/2 in blank. The plan draws it as four plywood pieces around the lid opening; cutting the opening out of the middle of one blank gives the same thing (my suggestion), and the piece that falls out is the lid.',
            '<b>No hand slot:</b> the plan no longer has one in the deck (user, 2026-11-30: "I don\'t need the hand slot. I will have a piece of plywood at the end by the back door that will be like a backboard for the couch and the hand slots will be under that."). The handholds for lifting the base go under your rear backboard, which you make yourself: it is not drawn here and its size and fixing were not given. The gear lid opening is the other handhold.',
            f'<b>Lid opening:</b> {fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)} in. Measured on the deck blank (69 x 24 1/2 in): from its west end {fr16(LID_X0 - COUCH_X0)} to {fr16(LID_X1 - COUCH_X0)} in, which leaves {fr16(C0 - LID_X1)} in at the east end; from its back edge {fr16(LID_Y0)} to {fr16(LID_Y1)} in, which leaves {fr16(HS_Y0 - LID_Y1)} in at the front edge. (In the plan\'s numbers along the van\'s wall that is {fr16(LID_X0)} to {fr16(LID_X1)} in along, {fr16(LID_Y0)} to {fr16(LID_Y1)} in out.) Drill a hole in each corner, then cut the four sides with a jigsaw or a track saw plunged in. The piece that falls out is the lid blank (step 7).',
            f'<b>Lid ledges (RB17):</b> the four 3/4 x 1 1/2 in ledges are what the loose lid rests on, each with its top at the plywood\'s underside. With the 2x4 rails the opening\'s back edge is the back rail\'s front face and its east edge is the east end rail\'s west face (user, 2026-12-02: 2x4 rails), so those two ledges do not go under the plywood: <b>the back ledge (23 1/4 in) and the east ledge (18 1/2 in) stand on edge against the rails\' faces</b>, 3/4 in proud into the opening and 1 1/2 in tall, glued and screwed through into the rail (#8 x 1 1/2 in every 6 in, from the opening side, pilot holes; do this after the rails are built and before the deck goes on, with the top of the ledge flush with the top of the rail). <b>The front ledge (23 1/4 in) and the west ledge (18 1/2 in) lie flat under the plywood</b>, centered on the opening\'s edges: 3/4 in under the plywood and 3/4 in into the opening, #8 x 1 1/4 in screws every 6 in up from below, in pilot holes. They clear the first cross rail and the front rail.',
            f"<b>Hinge strip (RB15):</b> spread waterproof glue on the front edge of the plywood and the strip's back edge, clamp the strip flush with the plywood top and bottom and flush at both ends, and wipe the squeeze-out off the underside before it sets. While it is clamped, drive the 10 #8 x 2 1/2 in screws (HW33) straight back through the strip's front face into the plywood edge, 3/8 in up from the underside, at {_hs_pos} in from the rear end: each in a 1/8 in pilot hole in the plywood and a 5/32 in clearance hole through the strip, countersunk, then filled or plugged. They fall in the gaps between the five hinge halves, so none is in the way of a hinge screw. (No biscuit joiner needed, user 2026-12-02: my suggestion; 3/8 in dowels would also do.) The deck is now 69 x 26 in."]),
        ('Glue and screw the deck to the frame (permanent)', _cs_f_deckon(), [
            'Put glue on the top edges of every rail, lay the deck on with its back edge flush with the back face of the back rail, and clamp. Drive #8 x 1 1/4 in screws down through the deck into the rails every 8 in (pilot holes, countersunk), keeping clear of the lid ledges.',
            'The strip overhangs the front rail by 1 1/2 in; that is on purpose, it is where the hinges go. Keep glue off the underside of the strip.',
            'This joint is permanent (user, 2026-11-30: "the deck can be put on permanent to the legs"): from now on the deck, the rails, the three posts and the back legs are ONE piece, glued and screwed, with nothing to take apart. Only that whole piece lifts out of the van, after the leaf and the lid have come off.',
            f'<b>The backboard (RB19):</b> user, 2026-11-30: "the backboard is half moon and prevents a pillow from falling between the couch and back door". Cut a half disc from 3/4 in plywood, 26 in wide and 13 in high (a 13 in radius from the middle of a 26 in edge, marked with a pencil on a string, cut with a jigsaw; sand and seal the edges). Once the deck glue has set, stand it on the deck at its rear end ({fr8(BB_X0)} to {fr8(BB_X1)} in along the wall, that is the first 3/4 in of the deck from its west end, right over the west end rail, its rear face flush with the deck\'s end), flat edge down, on waterproof glue, and screw two flat steel mending plates (1 1/2 x 6 in) on its rear face at {BB_PLATE_Y[0]:g} and {BB_PLATE_Y[1]:g} in out from the wall: two #8 x 5/8 screws into the plywood above the deck and two into the end rail\'s face below it, in pilot holes. Its top is {fr8(BB_Z1)} in up, {fr8(BB_ABOVE)} in over the seat cushion. The size and the fixing are my suggestion; the handholds you will cut under it are not drawn.',
            '<b>Check:</b> the deck sits flat on every rail and the frame is still square; stand it on its feet and look along the front edge. Let the glue set a day before you move the base.']),
        ('Set it in the van, drill the dowel holes and screw the back legs to the wall', _cs_f_dry(), [
            'This step needs the gear box and the cleat on the closet\'s west face (glued and screwed with 9 #8 x 1 in screws, diagram C5 part 8) built and in the van (the previous pages), with the two 3/8 x 1 in dowels glued into the top of the cleat, 6 and 18 in out from the wall, standing 1/2 in proud.',
            'Dab paint on both dowel tips. Lower the base straight down: the back legs on the floor against the wall, the east end rail onto the cleat, the front posts on the floor. Lift it off: each dowel left a paint mark. Drill a 3/8 in hole, 3/4 in deep, at each mark in the underside of the east end rail (a depth stop, drilled from below).',
            f'<b>Screw the back legs to the wall</b> (user, 2026-12-01: legs that you screw into the furring strip and unscrew to take the couch out; this is what attaches the base to the van): lower the base again so the dowels find their holes, turn the feet until the tops of the rails are level, then drive two #8 x 3 in screws into S1 (3 up) and two into S2 (12 up) through each back leg and the 3/8 in planks, 1/2 in either side of the leg\'s middle, in pilot holes, heads below the leg\'s face. That is 12 screws (8 if you leave the middle leg out). The furring rails are glued to the steel only at their dots (S1 at 6 and 17 3/4, S2 at 15 and 40), so tighten each screw until the leg is snug and stop before it pulls the rail off the wall.',
            '<b>Check:</b> the base sits flat on the legs, the cleat and the posts and cannot be moved by hand; the lid opening is over the gear box\'s plate; the deck is 3 1/4 in over the tallest unit and touches nothing of the box; nothing is screwed to the box or the closet.']),
        ('Make the gear lid', _cs_f_lid(), [
            'Take the lid blank that fell out of the opening and cut it 1/8 in smaller on every edge, so it lies in the opening with 1/8 in clearance all round. Ease the edges and finish the lid like the deck. <b>Finger slot:</b> a through-slot 1 1/2 x 5 in with rounded ends (drill a 1 1/2 in hole at each end and join them with a jigsaw), centered across the lid (' + fr16(FSLOT_X0 - LID_X0) + ' to ' + fr16(FSLOT_X1 - LID_X0) + ' in from the lid\'s west edge; ' + fr16(FSLOT_X0) + ' to ' + fr16(FSLOT_X1) + ' in along the wall), with its front edge 1 5/8 in behind the lid\'s front edge (' + fr16(FSLOT_Y0) + ' to ' + fr16(FSLOT_Y1) + ' in out from the wall): set back like that, the front ledge is under only the last 5/8 in of the lid, so there is 1 in of the lid\'s underside in front of the slot for your fingertips to hook under (my size and place). Ease the slot\'s top edge with a 1/4 in roundover.',
            '<b>Check:</b> the lid lies flat on the four ledges, flush with the deck, and does not rock; hook your fingers in the slot, pull straight up, and it comes out with no prying (the seat cushion covers the slot).']),
        ('Make the leaf: vent, hinge and leg positions', _cs_f_leaf(), [
            'The leaf is a plain 3/4 in plywood slab, 20 x 68 3/4 in. <b>There are no leg slots now</b> (user, 2026-12-01: the legs lie flat on its back and fold by themselves, see the next steps), so the leaf stays flat on both faces and stays as strong as plywood can be. Mark the four leg pins on its back face (the one that will face the couch): ' + ', '.join(fr16(LEG_X[i] - LEAF_X0) for i in range(4)) + f' in from the rear end, legs 1 and 3 {fr8(LEG_U[0])} in up from the free edge and legs 2 and 4 {fr8(LEG_U[1])} in up.',
            f'<b>Vent (RB18, user, 2026-11-30: "The vent in the leaf"):</b> a {fr16(VENT_W)} x {fr16(VENT_H)} in opening for the louvered 4 x 14 in grille, {fr16(VENT_X0 - LEAF_X0)} to {fr16(VENT_X1 - LEAF_X0)} in along the leaf from its rear end (53 to 67 in along the wall) and {fr8(VENT_DROP)} to {fr8(VENT_DROP + VENT_H)} in down from the hinge edge, leaving {fr8(VENT_DROP)} in of solid plywood at the hinges and {fr8(VENT_Z0 - .25 - LEG_U[1] - LEG_W / 2)} in clear of the row of legs 2 and 4. Drill a 1/2 in hole in each corner and join them with a jigsaw (or round the corners to match the grille), keeping to the lines.',
            'Band the edges (iron-on birch banding; my suggestion) round the vent opening as well, sand, and finish the leaf the same as the deck and the lid before the hardware goes on. Fit the grille from the back face of the leaf (the face toward the gear) with four #6 x 5/8 in pan head screws in pilot holes (my suggestion): the flange is then on the underside of the bed and nothing is proud on the sleeping surface.',
            'The five hinge positions are marked on the hinge (top) edge: 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end.']),
        ('Fit the legs and their brackets', _cs_f_leg(), [
            f'Each leg is pine (user, 2026-12-01: "I don\'t want to use metal legs", "wood legs and Im using pine"; 2026-12-03: "i\'ll buy 1x2 pine"): 3/4 x 1 1/2 in, {fr16(LEG_CUT)} in long with a rounded top end and a 1/4 in hole {fr16(LEG_PIN_END)} in from it, so there are {fr16(LEG_BAR)} in of wood from the pin to the foot end. Use a 1x2 as it comes (3/4 x 1 1/2 in actual; nothing to rip or plane; if a board measures thinner, that only adds clearance). Pick the straightest, knot-free pieces (buy a spare): a knot at the pin hole or in the middle of a leg is a weak spot, and pine splits more easily than hardwood. Seal every face.',
            f'<b>The foot</b> (user, 2026-12-03: "I\'ll use ikea style round part that goes in then you screw into it", "Cant i buy them already made?", then "Im not using the t-nut anymore" and "The leaf legs, I\'ll use feet that screw into wood"; my sizes, check them against the real parts): buy ready-made leveling feet with a WOOD-SCREW stem (a coarse wood thread about 1/4 in across and 1 in long) and a base 3/4 in across or smaller (a base as wide as 1 in or more would poke into the leaf when the leg folds). Drill a pilot hole in the bottom end of each leg, centered, 1 in deep and the size the foot\'s thread calls for (about 3/16 in: try the stem in a scrap of pine first; a 3/16 in hole leaves about 1/4 in of pine each side of the 3/4 in leg). Put a drop of epoxy on the thread and screw the foot in straight until its shoulder is against the end of the leg (a crooked foot will not stand level). Pine end grain holds a wood thread only moderately, but the leg\'s weight pushes the foot into the wood rather than pulling it out, so do not drag the leg sideways by its foot. About {fr16(LEG_FOOT)} in should stick out, set ONCE with the leaf level (turn the foot\'s own adjuster; if it has none, shorten the leg a little); it lies along the leaf when the leg folds and is never turned again. Then drill a 1/16 in pilot hole 5/8 in deep in the end grain {LEG_EYE_OFF:g} in beside the foot, on the side toward the cord, and turn a small screw eye into it with a dab of epoxy: the cord is tied to it. The screw eye goes on the side that faces the cord corridor (legs 1 and 3: the hinge side; legs 2 and 4: the free-edge side).',
            f'<b>The brackets (RB21, my sketch: check it against the real parts):</b> screw each base plate (1/16 in stainless sheet with two 1/8 in ears, 1 1/2 in long) to the back of the leaf at its pin mark (four #6 x 1/2 in stainless screws, one at each corner, clear of the path of the folded leg, 1/2 in into the 3/4 in plywood so nothing comes through; the bracket is drawn on the Bracket 3D page), with its ears standing toward the leg. Slide the leg between the ears so that it lies flat on the back of the leaf along the free edge, legs 1, 2 and 3 pointing toward the closet and leg 4 toward the rear doors, and put the 1/4-20 x 2 1/4 in stainless pin bolt through the ears and the leg ({fr16(LEG_PIN_DROP)} in under the leaf), with a nyloc nut, snug but not tight so the leg swings freely. Put a second bolt {fr16(BRK_STOP_OFF)} in away from the pin, on the side away from the fold, as the stop.',
            '<b>Check:</b> each leg swings freely from lying flat to upright and rests on its stop exactly at 90 degrees (lay the leaf on the bench, back face up, and prop it level to see them drop); folded, the legs of one row never touch (the two rows are 4 1/2 in apart); and a folded leg with its bracket stands about 7/8 in off the back of the leaf, so the leaf will still hang about 1/4 in clear of the three front posts (tightest where leg 2 passes the middle post and where leg 4 starts in front of the east post). If a leg touches a post, trim the post\'s face or move that bracket 1/4 in.']),
        ('Run the cord, the knob and the cam cleat', _cs_f_cord(), [
            f'<b>Ring eyes (HW29):</b> screw six small ring eyes into the back of the leaf along the cord corridor, {fr8(CORR_U)} in up from the free edge: at ' + ', '.join(fr16(e) for e in EYES_X[:-1]) + f' in along the wall, and the last, the turn-around eye, at {fr16(CORD_X)} in ({fr8(LEAF_X1 - CORD_X)} in from the east end of the leaf). Legs 1 and 2 use the first and the third eye, legs 3 and 4 share the fifth; the others are guides. The turn-around eye is a bigger ring, about 5/8 in, because eight strands (the four cords going and coming back) pass through it; the other five are about 3/8 in. Use eyes with a smooth inside, or tiny pulleys: the legs weigh only about 6 oz each, so the cord has to run very freely (the Cord 3D page shows how the cords run).',
            f'<b>The cords (HW32):</b> cut four pieces of low-stretch 1/8 in cord about 5 ft long. Tie each to the screw eye in the end of its leg, with the leg folded flat, run it through its ring eye, east along the corridor through the guide eyes and the turn-around eye at {fr16(CORD_X)} in, and back west along the corridor to the knob. Tie the four ends to the knob (a wood ball or bead, HW31) with the knob {fr8(CORD_X - CORD_J0)} in west of the turn-around eye and the legs folded flat and taut, then pull the knob {CORD_PULL} in west and tie the rest of the pull cord into a stopper knot beyond the cleat.',
            f'<b>The cam cleat (HW30):</b> screw it to the back of the leaf at {fr16(CCL_X)} in along the wall and {fr8(CORR_U)} in up from the free edge (two #6 x 1/2 in screws), 2 1/2 in west of where the knob stops when it is pulled, so the pull cord runs west through it. It lets the cord run when you pull the knob and grips it when the legs try to pull it back.',
            '<b>Try ONE leg first</b> (my advice: none of this is tested): fit one bracket, one leg and one cord on a scrap of plywood, hold it level and let go of the cord. If the leg does not drop on its own the friction in the eyes is too much: use ring eyes or tiny pulleys, a slipperier cord, or fewer bends. Then pull the cord: about 7 lb at the very end of the fold (a rough hand figure). If it is far more, move the leg\'s eye closer to its pin. Only then make all four.',
            '<b>Check, with the leaf level on the bench:</b> pull the knob 14 in west and press the cord into the cleat: all four legs lie flat against the leaf, 1, 2 and 3 toward the closet and 4 toward the rear doors, and stay there; lift the cord out of the cleat and all four drop to upright and stop on their stops, the knob running back to the east end. Hang the leaf, pull the cord and swing it up and down once to see that nothing catches.']),
        ('Fit the hinges', _cs_f_hinges(), [
            'Turn the base upside down on the bench. Mark the five hinge centers on the underside of the hinge strip: 10 1/8, 24 7/8, 39 5/8, 54 3/8 and 68 7/8 in along the wall, which is 5 1/8, 19 7/8, 34 5/8, 49 3/8 and 63 7/8 in from the west end of the strip (the leaf starts 1/8 in in from the couch end). Set each hinge half with the knuckles at the strip\'s front edge, drill pilot holes and screw it up into the strip with #8 x 5/8 in screws, four to a half, into solid hardwood.',
            'Then screw the other half of each hinge to the inner face of the leaf at its top edge, knuckles lined up.',
            '<b>Check:</b> with the rods in (next step) the leaf swings freely through 90 degrees and hangs straight, 1/4 in off the floor. The front rail runs right behind the strip, so nothing is in the way of any hinge.']),
        ('Hang the leaf and fit the rods and catches', _cs_f_hang(), [
            f'<b>The two hinge rods (HW13; user, 2026-12-02: "a couple long rods that go through more than one hinge", "one can pull out one way and the other the other way"; my sizes):</b> they replace the hinges\' own pins. Hang the leaf on the five hinges and line up the knuckles. Push the <b>long rod</b> (1/4 in stainless, about {fr8(ROD_W_L)} in, its {fr8(ROD_HANDLE)} in handle bend toward the aisle) in from the rear-door end through hinges 1, 2 and 3 until its inner end is 1/2 in past hinge 3 ({fr8(ROD_W_X1)} in along). Push the <b>short rod</b> (about {fr8(ROD_E_L)} in) in from the closet end, along the front of the closet, through hinges 5 and 4 until its inner end is 1/2 in past hinge 4 ({fr8(ROD_E_X0)} in along). On each rod\'s inner end clamp a stainless set-screw shaft collar (HW36) against the last knuckle: the collar stops the rod sliding out, and the handle bend stops it going further in (each rod can still shift about 3 in, but cannot leave). Better still, mount the hinge halves with the rods already through the knuckles (the previous step), so the five hinges are in line and the rods slide freely. The rods are stiff stainless: if one binds, a hinge is out of line.',
            'Swing the leaf up level with the deck, then lift the cord out of the cam cleat at the east end: the four legs drop to upright by themselves. Set each foot once so the leaf is level and the bed does not rock, then pull the knob and cleat it to fold them again and lower the leaf (the cord needs a few tries to run freely).',
            'Fit two turn buttons or magnetic catches on two of the front posts (the west one and the new east one; my suggestion) to hold the hanging leaf against the front while you drive.']),
        ('Set it in place and test it', _cs_f_test(), [
            'With the base screwed to the wall (step 6), put the lid on its ledges and hang the leaf. Check the top of the deck is level along its length.',
            '<b>Test the front edge:</b> before the cushions go on, put a person on the front edge of the deck over the gear box (here the front rail now spans only about 28 3/4 in, from the second post to the new east post; the longest span anywhere is about 35 in, along the front rail from the first post to the second). It should feel solid with no more than about 1/16 in of give (a rough hand figure, not a measurement). If it springs more, glue a second 2x4 rail under the deck beside the front rail.',
            'The base is attached to the van by the three back legs\' wall screws (step 6) and by nothing else: the two dowels in the cleat only keep the east end from sliding. If a hard stop makes it creak or shift, check those 12 screws first; if you ever want more, a strap or a latch at the front posts is the next thing to add, but the legs and the wall carry it as drawn.',
            'Last, the cushions: the seat cushion (5 in, 26 x 69) lies on the deck; the back cushion (5 in, 20 x 69) leans against the wall.']),
        ('Taking it out and putting it back', _cs_f_out(), [
            'Unscrew the three back legs from the wall (the 4 screws in each: 12, or 8 without the middle leg; the holes in S1 and S2 stay) and take the cushions off. Loosen the collar on each hinge rod, pull the long rod out toward the rear doors and the short rod out toward the closet, and lift the leaf off (about 33 lb with its legs; one person can, two is easier). Lift the gear lid out (about 10 lb).',
            'Then two people lift the whole couch base (the frame, the deck and the backboard) straight up off the cleat\'s dowels, one with a hand in the handhold under the backboard (the handholds are not drawn) and the other through the lid opening (about 45 lb), and carry it out end first through the rear doors. The three back legs along the wall (RB20) are part of the base and come out with it; only their screw holes stay in the furring rails S1 and S2. The gear, the battery, the gear box and the cleat stay.',
            'Put it back the other way round: base on the dowels with the back legs against the wall, the legs screwed to S1 and S2 again, lid in, leaf on its hinges, rods in.']),
    ]


def couchsteps_html():
    steps = _cs_steps()
    o = ['<h3>Building the couch base, step by step</h3>',
         '<p>The couch base is the part that lifts out of the van (diagram C6, parts RB1 to RB22): the frame (a ladder of rails), the deck with its hinge strip, lid ledges and gear lid, and the hanging leaf with its legs, vent grille and hinges. It stands on its own on three back legs (the old wall blocks, now part of the base: screwed to the furring rails on the wall, user 2026-12-01), three front posts and the cleat on the closet\'s side panel (built on the earlier pages), with two dowels at the east end; it does not touch the gear box. Build it on the bench in this order: the frame (steps 2 and 3), the deck (4 and 5), the lid (7), the leaf, its vent and legs (8 and 9), then the hinges (10 and 11). Step 6 needs the gear box and the cleat in the van; steps 1 to 5 and 7 to 10 can be done before.</p>',
         f'<p><b>How to read the measurements (user, 2026-12-04: "22 1/2 x 20 in, from 50 to 72 1/2 in along ... this makes no sense the board is only 69 long"):</b> "in along" is a position along the van\'s driver wall, measured from the back mark (6 in in from the rear-door edge), NOT a distance from the end of your board. The couch runs from {COUCH_X0:g} to 74 in along, so it is 69 in long and its west end (the rear-door end) is at {COUCH_X0:g}: to measure on the bench, subtract {COUCH_X0:g}. For example the lid opening is at 50 to 72 1/2 along the wall, which is 45 to 67 1/2 in from the west end of the deck. "In out" is the distance from the wall, which is the back edge of the deck and the back face of the back rail. Where a step cuts or marks a piece on the bench it gives both numbers.</p>',
         '<p><b>Tools:</b> a saw that cuts square (a track saw, table saw or circular saw with a guide), a jigsaw, a drill/driver with countersink, 1/4 in, 3/8 in and 1 1/2 in bits, 6 or more clamps at least 3 ft long, a square, a tape, a straightedge, a hammer, pliers, and a router with a 1/4 in roundover bit (or sandpaper). A pocket-hole jig (for the posts, and optionally for the rail joints).</p>',
         '<p><b>What is the plan\'s and what is not:</b> the sizes, the order of parts and the hardware are the plan\'s (diagrams C3, C5 and C6 and the hardware table). Anything marked <i>my suggestion</i> is not in the plan: check it against the real parts. The lid ledges (RB17) are my addition (2026-11-30), because with the old cabinet\'s rail and tray gone nothing under the deck carried the lid, and so are the size and the place of the vent grille (RB18). The shopping list is a separate page.</p>']
    for n, (title, svg, texts) in enumerate(steps, 1):
        o.append(f'<h3>{n}. {title}</h3>')
        o.append('<div class="wide">' + svg + '</div>')
        o.append('<ul>' + ''.join(f'<li>{t}</li>' for t in texts) + '</ul>')
    o.append('<p><b>Not settled:</b> the leg brackets and the cord (the whole fold-and-drop idea is untested: build one leg first), how well the cleat holds (the closet\'s panel is only 1/2 in, so its screws bite 1/4 in and the glue does the work: test it with a person on the end), and how stiff the frame feels over its longest span (about 32 in): test it before the cushions go on. Weights are estimates.</p>')
    return '\n'.join(o)


if __name__ == '__main__':
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'couch-base-steps.html'), 'w').write('<!doctype html><meta charset=utf-8><title>Couch base steps</title><body style="font:15px/1.5 system-ui;max-width:980px;margin:20px auto;padding:0 16px">' + couchsteps_html())
    print('wrote couch-base-steps.html')
