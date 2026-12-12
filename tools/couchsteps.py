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
    elif name == 'socket':    # the floor socket for the east post (user, 2026-12-12): a 3/4 in block on the floor, a dark patch for its 1 1/2 in hole
        f.box(SOCK_X0, SOCK_X1, SOCK_Y0, SOCK_Y1, 0, SOCK_T, _CS_HARD, mode, dz=dz, dy=dy); f.box(SOCK_CX - SOCK_HOLE / 2, SOCK_CX + SOCK_HOLE / 2, SOCK_CY - SOCK_HOLE / 2, SOCK_CY + SOCK_HOLE / 2, SOCK_T, SOCK_T + .06, '#2B2D31', mode, dz=dz, dy=dy)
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
    o.append(_cs_r(X0, Y0 + (dh + kerf) * S, lf * S, LEAF_D * S, _CS_HIF, _CS_HI, 2)); o.append(_cs_t(X0 + 8, Y0 + (dh + kerf) * S + 20, 'RB11  leaf  68 3/4 x ' + fr8(LEAF_D), 13, _CS_INK, 'start', 700))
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
    o.append(_cs_t(X0, y + 14, 'Left over: about 5 in of 2x4 on boards (1) and (2), about 52 in of 2x4 on board (3) and about 19 in of the third 1x2. The floor socket and the gear box are on the earlier pages.', 11.5, _CS_MUT, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_ladder():
    f = _cs_base_fig(); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front'], hl=_CS_FRAME)
    f.label(40, 0.4, DECK_U, 'back rail RB1: 69 long, 2x4 on edge', dx=80, dy=-34)
    f.label(COUCH_X0 + .4, 12, DECK_U, 'end rail RB4 (one at each end)', dx=34, dy=-40)
    f.label(CROSS_X[0] + .4, 12, DECK_U, 'cross rail RB4 (at 21 and 41 from the west end)', dx=10, dy=-52)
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
    f.label(POST_X[0] + .7, POST_Y[1] - .7, 7, 'post RB5 (3): 15 1/4 long, 1 1/2 square,|under the corner of the end and front rails', dx=60, dy=104, sz=11.5)
    f.label(POST_X[1] + .75, POST_Y[1] - .7, 7, 'the second post: 36 1/2 to 38 in from the west end', dx=60, dy=70)
    f.label(POST_X[2] + .75, POST_Y[1] - .7, 7, 'the third post, at the east end:|66 3/4 to 68 1/4 in from the west end', dx=-60, dy=104, sz=11.5)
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
    f.note(40, 490, 'Fit the T-nut and the foot before you glue: drill a 7/16 in hole in the bottom end of each post, tap the T-nut in,', 12, _CS_INK, 'start', 400); f.note(40, 506, 'then screw the foot in until the post and foot together are about 16 1/4 in long.', 12, _CS_INK, 'start', 400)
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
    o.append(_cs_t(A, Y(26) + 88, 'and leaves 1 1/2 in at the east end and 3 in at the front edge.', 12, _CS_INK, 'start', 400))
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


def _cs_poly(pts, fill='none', stroke=_CS_INK, sw=1.2, dash=''):
    return '<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'


def _cs_f_back():
    """the backboard step (user, 2026-12-04: 'it doesn't show adding the half moon wood piece'): cutting the half disc, and fixing it on the deck with its two mending plates, seen from the rear doors"""
    W, H = 940, 450; o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The backboard: cut the half disc, glue it on the deck, add the two plates</title><rect width="{W}" height="{H}" fill="#fff"/>']
    # ---- 1: cut it
    S = 11; bx, by = 40, 70; r = 13 * S; cx, cy = bx + 14 * S, by + 14 * S
    o.append(_cs_t(30, 30, '1  Cut the half disc from 3/4 in plywood', 13.5, _CS_INK, 'start', 700))
    o.append(_cs_r(bx, by, 28 * S, 14 * S, '#F4EEDF', _CS_INK, 1.2))
    o.append(f'<path d="M{cx - r:.1f},{cy:.1f} A{r:.1f},{r:.1f} 0 0 1 {cx + r:.1f},{cy:.1f} Z" fill="{_CS_PLY}" stroke="{_CS_INK}" stroke-width="1.8"/>')
    ang = _mcs.radians(52); px, py = cx - r * _mcs.cos(ang), cy - r * _mcs.sin(ang)
    o.append(_cs_l(cx, cy, px, py, _CS_RED, 1.6, '5 3')); o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="{_CS_RED}"/>')
    o.append(_cs_poly([(px, py), (px - 4, py + 12), (px + 4, py + 12)], '#E8C45A', _CS_INK, 1))
    o.append(_cs_t(cx + 10, cy - 22, 'pin at the middle', 11.5, _CS_RED, 'start', 600)); o.append(_cs_t(cx + 10, cy - 8, 'of the 26 in edge', 11.5, _CS_RED, 'start', 600))
    o.append(_cs_t(px + 14, py - 2, 'pencil on a 13 in string', 11.5, _CS_RED, 'start', 600))
    o.append(_cs_dim(cx - r, cy, cx + r, cy, '26', 26, _CS_INK, 13)); o.append(_cs_dim(cx + r + 14, cy, cx + r + 14, cy - r, '13', 22, _CS_INK, 13))
    o.append(_cs_t(30, cy + 64, 'Cut on the line with a jigsaw. Sand and seal the edges.', 12, _CS_INK, 'start', 400))
    # ---- 2: fix it (seen from the rear doors: the wall on the left)
    Y = lambda y: 450 + 11 * y; Z = lambda z: 372 - 11 * (z - 15); K = 11
    o.append(_cs_t(440, 30, '2  Glue it on the deck, then screw on the two plates', 13.5, _CS_INK, 'start', 700))
    o.append(_cs_l(Y(0) - 5, Z(35), Y(0) - 5, Z(15), _CS_INK, 4)); o.append(_cs_t(Y(0) - 12, Z(35) + 12, 'wall', 11, _CS_MUT, 'end', 400))
    o.append(_cs_r(Y(0), Z(DECK_U), K * 24.5, K * 3.5, _CS_WOOD, _CS_INK, 1.1))                    # the west end of the frame: the back rail's end, the end rail's west face and the front rail's end
    for yy in (1.5, 23): o.append(_cs_l(Y(yy), Z(DECK_U), Y(yy), Z(BR_Z0), _CS_INK, .9))
    o.append(_cs_r(Y(0), Z(DECK_T), K * 24.5, K * .75, _CS_PLY, _CS_INK, 1.1)); o.append(_cs_r(Y(24.5), Z(DECK_T), K * 1.5, K * .75, _CS_HARD, _CS_INK, 1.1))
    rb = 13 * K
    o.append(f'<path d="M{Y(0):.1f},{Z(DECK_T):.1f} A{rb:.1f},{rb:.1f} 0 0 1 {Y(26):.1f},{Z(DECK_T):.1f} Z" fill="{_CS_HIF}" fill-opacity=".85" stroke="{_CS_HI}" stroke-width="2.2"/>')
    for yy in BB_PLATE_Y:
        o.append(_cs_r(Y(yy - .75), Z(BB_PLATE_Z1), K * 1.5, K * BB_PLATE_L, '#C7CDD3', _CS_INK, 1.2))
        for zz in (BB_PLATE_Z0 + .9, BB_PLATE_Z0 + 2.0, BB_PLATE_Z1 - 2.0, BB_PLATE_Z1 - .9): o.append(f'<circle cx="{Y(yy):.1f}" cy="{Z(zz):.1f}" r="2.6" fill="#fff" stroke="{_CS_INK}" stroke-width="1"/>')
    o.append(_cs_t(Y(13), Z(DECK_T + 9.5), 'backboard RB19', 12.5, _CS_INK, 'middle', 700)); o.append(_cs_t(Y(13), Z(DECK_T + 9.5) + 15, '3/4 plywood, glued flat', 11.5, _CS_INK, 'middle', 400)); o.append(_cs_t(Y(13), Z(DECK_T + 9.5) + 29, 'edge down on the deck', 11.5, _CS_INK, 'middle', 400))
    LX = Y(26) + 26
    o.append(_cs_t(LX, Z(DECK_T + 13) + 4, '13 high: top 33 1/2 in up,', 11.5, _CS_INK, 'start', 700)); o.append(_cs_t(LX, Z(DECK_T + 13) + 18, '8 in above the seat cushion', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_l(Y(21) + 8, Z(DECK_T + 1.5), LX - 4, Z(DECK_T + 6.5), _CS_INK, 1)); o.append(_cs_t(LX, Z(DECK_T + 6.5) - 14, 'mending plate 1 1/2 x 6 (2),', 11.5, _CS_INK, 'start', 700)); o.append(_cs_t(LX, Z(DECK_T + 6.5), 'at 5 and 21 in out: 2 screws', 11.5, _CS_INK, 'start', 400)); o.append(_cs_t(LX, Z(DECK_T + 6.5) + 14, '#8 x 5/8 into the backboard,', 11.5, _CS_INK, 'start', 400)); o.append(_cs_t(LX, Z(27.5) + 28, '2 into the end rail below', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_l(Y(24) , Z(18.5), LX - 4, Z(18.0), _CS_INK, 1)); o.append(_cs_t(LX, Z(18.0) + 4, 'west end rail (2x4)', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_dim(Y(0), Z(15.2), Y(26), Z(15.2), '26 wide: the whole depth of the deck', 14, _CS_INK, 12))
    o.append(_cs_t(440, 438, 'Seen from the rear doors. The backboard\'s rear face is flush with the deck\'s end, over the west end rail.', 11.5, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_catch():
    """the leaf catches (user, 2026-12-04: 'the steps don't show this part'): two blocks on the posts with a magnet, two steel plates on the leaf; a section through a post and the leaf, the detail, and where they go"""
    W, H = 940, 580; o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The leaf catch: a block with a magnet on the post, a steel plate on the leaf</title><rect width="{W}" height="{H}" fill="#fff"/>']
    PY, PZ = HS_Y0 + HS_W + .12, DECK_U - .12                      # the hinge axis: 26.12 out, just under the deck
    BK_Y0, BK_Y1, BK_Z0, BK_Z1 = POST_Y[1], POST_Y[1] + 1.5, 11.0, 13.0      # the block on the post: 1 1/2 thick, 2 tall, 11 to 13 up
    PLT = .0625; LEAF_BACK = PY + .12
    th = max(0.0, _mcs.asin((BK_Y1 + PLT - (LEAF_BACK - PLT)) / (PZ - (BK_Z0 + BK_Z1) / 2)))       # the posts are flush under the rail now (2026-12-04), so the 1 1/2 in blocks stand about 3/16 in short of the plates: the leaf hangs straight until the magnets pull it in
    def rot(y, z): return (PY + (y - PY) * _mcs.cos(th) - (z - PZ) * _mcs.sin(th), PZ + (z - PZ) * _mcs.cos(th) + (y - PY) * _mcs.sin(th))
    def box_pts(y0, y1, z0, z1): return [rot(y0, z0), rot(y1, z0), rot(y1, z1), rot(y0, z1)]
    # ---- 1: a section through a post, seen from the west end (the wall is off to the left)
    S1 = 22; X1 = lambda y: 40 + S1 * (y - 22); Z1 = lambda z: 520 - S1 * z * .98
    o.append(_cs_t(30, 30, '1  Section through a post and the leaf, seen from the west end', 13.5, _CS_INK, 'start', 700))
    o.append(_cs_l(X1(22), Z1(0), X1(30), Z1(0), _CS_INK, 2)); o.append(_cs_t(X1(30), Z1(0) + 16, 'floor', 11, _CS_MUT, 'end', 400))
    o.append(_cs_r(X1(POST_Y[0]), Z1(BR_Z0), S1 * 1.5, S1 * .98 * (BR_Z0 - .6), _CS_HARD, _CS_INK, 1.1)); o.append(_cs_r(X1(POST_Y[0] + .15), Z1(.6), S1 * 1.2, S1 * .98 * .6, _CS_DK, _CS_INK, 1))
    o.append(_cs_r(X1(FR_Y - RAIL_T), Z1(DECK_U), S1 * RAIL_T, S1 * .98 * (DECK_U - BR_Z0), _CS_WOOD, _CS_INK, 1.1))
    o.append(_cs_r(X1(22), Z1(DECK_T), S1 * (HS_Y0 - 22), S1 * .98 * .75, _CS_PLY, _CS_INK, 1.1)); o.append(_cs_r(X1(HS_Y0), Z1(DECK_T), S1 * HS_W, S1 * .98 * .75, _CS_HARD, _CS_INK, 1.1))
    lp = [(X1(a), Z1(b)) for a, b in box_pts(PY + .12, PY + .87, .25, DECK_U)]
    o.append(_cs_poly(lp, _CS_AMB, _CS_INK, 1.1)); o.append(f'<circle cx="{X1(PY):.1f}" cy="{Z1(PZ):.1f}" r="4" fill="#fff" stroke="{_CS_INK}" stroke-width="1.4"/>')
    bp = [(X1(BK_Y0), Z1(BK_Z0)), (X1(BK_Y1), Z1(BK_Z0)), (X1(BK_Y1), Z1(BK_Z1)), (X1(BK_Y0), Z1(BK_Z1))]; o.append(_cs_poly(bp, '#C9A263', _CS_INK, 1.4))
    pp = [(X1(a), Z1(b)) for a, b in box_pts(LEAF_BACK - PLT, LEAF_BACK, 11.25, 12.75)]; o.append(_cs_poly(pp, '#7C858F', _CS_INK, 1.2))
    o.append(_cs_r(X1(BK_Y1 - .25), Z1(12.5), S1 * .25, S1 * .98 * 1.0, '#555', _CS_INK, 1))
    o.append(_cs_t(X1(POST_Y[0]) - 6, Z1(8), 'post', 12, _CS_INK, 'end', 700)); o.append(_cs_t(X1(PY + .9) + 10, Z1(16), 'leaf', 12, _CS_INK, 'start', 700))
    o.append(_cs_dim(X1(POST_Y[1]), Z1(5), X1(LEAF_BACK), Z1(5), f'gap about {fr8(LEAF_BACK - POST_Y[1])}', -8, _CS_RED, 11.5))
    o.append(_cs_l(X1(BK_Y1) + 4, Z1(13) - 2, X1(BK_Y1) + 100, Z1(15.8), _CS_INK, 1)); o.append(_cs_t(X1(BK_Y1) + 104, Z1(15.8) + 4, 'block with the magnet (see 2)', 12, _CS_INK, 'start', 700))
    o.append(_cs_dim(X1(30.2), Z1(0), X1(30.2), Z1(12), '12 up', 16, _CS_INK, 11.5))
    o.append(f'<path d="M{X1(PY + 1.2):.1f},{Z1(2):.1f} q22,-28 0,-56" fill="none" stroke="{_CS_BLU}" stroke-width="2"/><polygon points="{X1(PY + 1.2) - 5:.1f},{Z1(2) - 52:.1f} {X1(PY + 1.2) + 6:.1f},{Z1(2) - 60:.1f} {X1(PY + 1.2) + 5:.1f},{Z1(2) - 46:.1f}" fill="{_CS_BLU}"/>')
    o.append(_cs_t(X1(PY + 1.2) + 28, Z1(2) - 26, 'push the lower edge in: click', 11.5, _CS_BLU, 'start', 600)); o.append(_cs_t(X1(PY + 1.2) + 28, Z1(2) - 11, 'pull it toward you: release', 11.5, _CS_BLU, 'start', 600))
    # ---- 2: the detail
    S2 = 80; X2 = lambda y: 540 + S2 * (y - 24.8); Z2 = lambda z: 350 - S2 * (z - 10.4)
    o.append(_cs_t(470, 30, '2  The catch, close up', 13.5, _CS_INK, 'start', 700))
    o.append(_cs_r(X2(24.4), Z2(13.6), S2 * .6, S2 * 3.2, _CS_HARD, _CS_INK, 1.2)); o.append(_cs_t(X2(24.4) - 6, Z2(10.9), 'post', 12, _CS_INK, 'end', 700))
    o.append(_cs_poly([(X2(a), Z2(b)) for a, b in ((BK_Y0, BK_Z0), (BK_Y1, BK_Z0), (BK_Y1, BK_Z1), (BK_Y0, BK_Z1))], '#D9B67A', _CS_INK, 1.6))
    o.append(_cs_r(X2(BK_Y1 - .25), Z2(12.5), S2 * .25, S2 * 1.0, '#6E727A', _CS_INK, 1.4)); o.append(_cs_r(X2(BK_Y1 - .25), Z2(12.5), S2 * .25, S2 * 1.0, 'none', _CS_RED, 1, '3 2'))
    for zz in (11.3, 12.7): o.append(_cs_l(X2(BK_Y0 - .1), Z2(zz), X2(BK_Y0 + .95), Z2(zz), _CS_INK, 1.4, '5 3'))
    lp2 = [(X2(a), Z2(b)) for a, b in box_pts(LEAF_BACK - PLT, LEAF_BACK + .75, 10.4, 13.6)]
    o.append(_cs_poly(lp2, _CS_AMB, _CS_INK, 1.4)); o.append(_cs_poly([(X2(a), Z2(b)) for a, b in box_pts(LEAF_BACK - PLT, LEAF_BACK, 11.25, 12.75)], '#7C858F', _CS_INK, 1.4))
    o.append(_cs_t(X2(24.4), 52, 'block: two 2 in pieces of 1x2 hardwood,', 11.5, _CS_INK, 'start', 700)); o.append(_cs_t(X2(24.4), 66, 'glued face to face (1 1/2 x 1 1/2 x 2 in),', 11.5, _CS_INK, 'start', 400)); o.append(_cs_t(X2(24.4), 80, 'glued and screwed to the post (2 x #8 x 1 1/4)', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_l(X2(25.2), Z2(13.0), X2(25.2), 86, _CS_INK, 1))
    o.append(_cs_l(X2(BK_Y1 - .1), Z2(11.7), X2(BK_Y1) + 20, 376, _CS_RED, 1.2)); o.append(_cs_t(X2(24.4), 392, 'magnet: 1 in pot magnet (about 40 lb pull), epoxied', 11.5, _CS_RED, 'start', 700)); o.append(_cs_t(X2(24.4), 406, 'flush in a 1 in x 1/4 in recess in the block', 11.5, _CS_RED, 'start', 400))
    o.append(_cs_l(X2(LEAF_BACK + .1), Z2(12.9), 806, 100, _CS_INK, 1)); o.append(_cs_dim(X2(BK_Y1), Z2(10.9), X2(LEAF_BACK - PLT), Z2(10.9), '3/16 in', 14, _CS_RED, 11)); o.append(_cs_t(X2(BK_Y1) + 40, Z2(10.9) + 62, 'the magnet pulls the plate in', 11, _CS_RED, 'start', 600))
    for k, ln in enumerate(('steel plate, 1 1/2 in', 'square, 2 x #6 x 1/2', '(zinc steel is magnetic,', '304 stainless is not)')): o.append(_cs_t(808, 104 + 14 * k, ln, 11, _CS_INK, 'start', 700 if k == 0 else 400))
    # ---- 3: where they go, seen from the aisle
    X3 = lambda x: 470 + 3.9 * (x - COUCH_X0); Y3 = 470
    o.append(_cs_t(470, 432, '3  Where they go, seen from the aisle', 13.5, _CS_INK, 'start', 700))
    o.append(_cs_r(X3(COUCH_X0), 448, 3.9 * COUCH_LEN, 78, '#F6EBD0', _CS_INK, 1.1)); o.append(_cs_t(X3(COUCH_X0) + 40, 492, 'the leaf, hanging in front of the posts', 11.5, _CS_MUT, 'start', 400))
    for px in (POST_X[0], POST_X[2]):
        o.append(_cs_r(X3(px), 448, 3.9 * POST, 78, _CS_HARD, _CS_INK, 1.0, '3 2', .55)); o.append(_cs_r(X3(px + .25), 466, 3.9 * 1, 14, '#7C858F', _CS_INK, 1.2))
    o.append(_cs_t(X3(COUCH_X0), 546, 'west post: 0 to 1 1/2 in from the west end, plate at 3/4', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(X3(COUCH_X0), 562, 'east post: 66 3/4 to 68 1/4 in, plate at 67 1/2', 11.5, _CS_INK, 'start', 600))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_dry():
    """step 7: set the base in the van: the east post's foot into the floor socket, the back legs screwed to the wall"""
    f = _cs_base_fig(h=560, oy=500); f.parts(['floor']); f.parts(['closet', 'box', 'gear', 'socket'])
    lift = 12
    for n in _CS_BASE + ('legs',): _cs_scene(f, n, 'n', dz=lift)
    f.arrow((26, 12, DECK_U + lift + 3), (26, 12, DECK_U + lift + .2), _CS_HI)
    f.arrow((SOCK_CX, SOCK_CY, lift + 3), (SOCK_CX, SOCK_CY, SOCK_T + .6), _CS_RED)
    for bx in BLK_X:
        for z in BLK_SCREW_Z: f.line((bx - .5, 0, z + lift), (bx + .5, 0, z + lift), _CS_RED, 3)
    f.label(BLK_X[1], .75, BLK_SCREW_Z[1] + lift, 'after lowering: 4 screws #8 x 3 in in each back leg|into S1 (3 up) and S2 (12 up)', dx=-20, dy=-20, col=_CS_RED)
    f.label(SOCK_CX, SOCK_CY, SOCK_T, 'floor socket under the east post:|4 screws #10 x 2 in into the floor ribs', dx=-20, dy=60, col=_CS_RED)
    f.note(40, 520, 'Lower the base with the east post\'s foot in the socket\'s hole, mark the four screw holes, lift it off and screw the socket down.', 12, _CS_INK, 'start', 600)
    f.note(40, 538, 'Then lower it again, level it on its feet and screw the back legs to the wall.', 12, _CS_INK, 'start', 400)
    return f.render('Lowering the couch base into the van: the east post in its floor socket and the back legs screwed to the wall')


def _cs_f_lid():
    f = _cs_base_fig(h=520, oy=410); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front', 'posts', 'deck', 'strip', 'ledges'])
    f.parts(['lid'], hl=('lid',), dz={'lid': 9})
    f.line(((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_U + 9), ((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_U + .3), _CS_BLU, 1.4, '5 4', under=True)
    f.label(LID_X0 + 4, LID_Y1, DECK_T + 9, 'gear lid RB8: 1/8 in clearance all round,|finger slot 1 1/2 x 5 near the front edge', dx=-100, dy=-46)
    f.note(40, 480, 'Cut the lid from the piece that came out of the opening: trim 1/8 in off every edge, ease the edges, cut the finger slot (1 1/2 x 5 in, rounded ends, centered across the lid,', 12, _CS_INK, 'start', 400)
    f.note(40, 496, 'its front edge 1 5/8 in behind the lid\'s front edge) and finish it like the deck. It must lie flat on the four ledges under the deck, flush with the deck, and not rock.', 12, _CS_INK, 'start', 400)
    return f.render('The gear lid in its opening')


def _cs_angle(xh, yb, S, foot, h=BRK_EAR_H, L=BRK_LEGL, t=BRK_EAR_T, fill='#D5DADF', stroke=_CS_INK, sw=1.3, dash=''):
    """one piece of angle seen end-on (user, 2026-12-04): the heel corner at screen (xh, yb), the foot pointing right (foot = 1) or left (-1), the upright h tall, S px per inch"""
    pts = [(xh, yb), (xh + foot * L * S, yb), (xh + foot * L * S, yb - t * S), (xh + foot * t * S, yb - t * S), (xh + foot * t * S, yb - h * S), (xh, yb - h * S)]
    return _cs_poly(pts, fill, stroke, sw, dash)


def _cs_svg(W, H, title):
    return f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>{title}</title><rect width="{W}" height="{H}" fill="#fff"/>'


def _cs_f_brk_cut():
    """leg brackets, step 1: mark and cut eight pieces of angle, trim each upright (user, 2026-12-04: 'add more instruction images')"""
    W, H = 940, 450; o = [_cs_svg(W, H, 'Leg brackets: cut eight pieces of angle and trim the uprights')]
    o.append(_cs_t(30, 30, '1  Mark and cut eight pieces, each 1 1/2 in long', 13.5, _CS_INK, 'start', 700))
    S = 21; x0, y0 = 40, 120; kerf = 1 / 16; step = BRK_EAR_W + kerf
    o.append(_cs_t(x0, 66, 'The 2 ft stick of 1 x 1 x 1/8 in angle, seen from above (foot down, upright along the top edge)', 11.5, _CS_MUT, 'start', 400))
    n = 8; total = n * step * S
    o.append(_cs_r(x0, y0, total, S * 1.0, '#E3E7EB', _CS_INK, 1.3)); o.append(_cs_r(x0, y0, total, S * BRK_EAR_T, '#9AA3AB', _CS_INK, 1))
    for k in range(n):
        xa = x0 + k * step * S
        if k: o.append(_cs_l(xa - kerf * S / 2, y0 - 12, xa - kerf * S / 2, y0 + S + 12, _CS_RED, 1.6))
        o.append(_cs_t(xa + BRK_EAR_W * S / 2, y0 + S * .66, str(k + 1), 12, _CS_INK, 'middle', 700))
    xb = x0 + total
    o.append(_cs_poly([(xb, y0), (xb + 10, y0 + S * .25), (xb + 2, y0 + S * .5), (xb + 12, y0 + S * .75), (xb + 6, y0 + S)], 'none', _CS_INK, 1.3))
    o.append(_cs_t(xb + 18, y0 + S * .66, 'spare', 11.5, _CS_MUT, 'start', 500))
    o.append(_cs_dim(x0, y0, x0 + BRK_EAR_W * S, y0, '1 1/2 in', -18, _CS_INK, 11.5))
    o.append(_cs_t(x0, y0 + S + 40, 'Mark every 1 1/2 in with a square.', 12, _CS_INK, 'start', 600))
    o.append(_cs_t(x0, y0 + S + 56, 'Saw just outside each line (the saw takes about 1/16 in),', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(x0, y0 + S + 72, 'then file the burrs off. Eight pieces make four brackets.', 12, _CS_INK, 'start', 400))
    # the profile of the stock
    S2 = 64; hx, hy = 70, 350
    o.append(_cs_t(hx - 30, hy - 1 * S2 - 30, 'The stock, end-on', 11.5, _CS_MUT, 'start', 400))
    o.append(_cs_angle(hx, hy, S2, 1, h=1.0))
    o.append(_cs_dim(hx, hy, hx + S2, hy, '1 in', 16, _CS_INK, 11)); o.append(_cs_dim(hx, hy, hx, hy - S2, '1 in', -16, _CS_INK, 11))
    o.append(_cs_t(hx + 1.35 * S2, hy - S2 / 2, 'thickness 1/8 in', 11, _CS_MUT, 'start', 400)); o.append(_cs_l(hx + 1.3 * S2, hy - S2 / 2 - 4, hx + BRK_EAR_T * S2 + 2, hy - S2 / 2 - 4, _CS_MUT, 1))
    # ---- 2: trim the upright
    px = 510
    o.append(_cs_t(px, 30, '2  Trim each upright from 1 in to 3/4 in tall', 13.5, _CS_INK, 'start', 700))
    S3 = 150; hx, hy = px + 90, 320
    o.append(_cs_angle(hx, hy, S3, 1, h=1.0, fill='#E3E7EB'))
    o.append(_cs_r(hx, hy - 1.0 * S3, BRK_EAR_T * S3, .25 * S3, '#F3C9C6', _CS_RED, 1.3, '', .85))         # the 1/4 in strip that comes off
    o.append(_cs_l(hx - 40, hy - BRK_EAR_H * S3, hx + 1.3 * S3, hy - BRK_EAR_H * S3, _CS_RED, 1.6, '7 4'))
    o.append(_cs_t(hx + 1.3 * S3 + 6, hy - BRK_EAR_H * S3 + 4, 'cut here', 12, _CS_RED, 'start', 700))
    o.append(_cs_t(hx + 1.3 * S3 + 6, hy - 1.0 * S3 + 14, '1/4 in comes off', 12, _CS_RED, 'start', 600))
    o.append(_cs_r(hx - 70, hy - .52 * S3, 70, .52 * S3, '#8A9098', _CS_INK, 1.3)); o.append(_cs_r(hx + BRK_EAR_T * S3, hy - .52 * S3, 70, (.52 - BRK_EAR_T) * S3, '#8A9098', _CS_INK, 1.3))
    o.append(_cs_t(hx - 70, hy - .52 * S3 - 8, 'vise jaws', 11.5, _CS_MUT, 'start', 600))
    o.append(_cs_dim(hx - 70, hy, hx - 70, hy - BRK_EAR_H * S3, '3/4 in', -16, _CS_INK, 11.5))
    o.append(_cs_dim(hx, hy, hx + S3, hy, '1 in', 16, _CS_INK, 11.5))
    o.append(_cs_t(hx - 70, hy + 54, 'Scribe the line 3/4 in up from the foot\'s underside, clamp the piece', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_t(hx - 70, hy + 69, 'in a vise with the line just above the jaws, and hacksaw along it;', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_t(hx - 70, hy + 84, 'file the cut smooth and ease the sharp corners.', 11.5, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_brk_drill():
    """leg brackets, step 2: the pin and stop holes, the foot holes and the drill press (user, 2026-12-04)"""
    W, H = 940, 400; o = [_cs_svg(W, H, 'Leg brackets: drill the pin and stop holes and the foot holes')]
    c1, c2, c3 = 60, 400, 690
    o.append(_cs_t(30, 30, '1  Pin and stop holes (all eight the same)', 13.5, _CS_INK, 'start', 700))
    S = 120; x0, yb = c1, 230
    o.append(_cs_r(x0, yb - BRK_EAR_H * S, BRK_EAR_W * S, BRK_EAR_H * S, '#E3E7EB', _CS_INK, 1.4)); o.append(_cs_r(x0, yb - BRK_EAR_T * S, BRK_EAR_W * S, BRK_EAR_T * S, '#9AA3AB', _CS_INK, 1.2))
    for hxv in (BRK_PIN_END, BRK_PIN_END + BRK_STOP_OFF):
        o.append(f'<circle cx="{x0 + hxv * S:.1f}" cy="{yb - LEG_PIN_DROP * S:.1f}" r="{S / 8:.1f}" fill="#fff" stroke="{_CS_INK}" stroke-width="1.5"/>')
    yt = yb - BRK_EAR_H * S
    o.append(_cs_dim(x0, yt, x0 + BRK_PIN_END * S, yt, '1/2', -22, _CS_INK, 11.5)); o.append(_cs_dim(x0 + BRK_PIN_END * S, yt, x0 + (BRK_PIN_END + BRK_STOP_OFF) * S, yt, '1/2', -22, _CS_INK, 11.5)); o.append(_cs_dim(x0 + (BRK_PIN_END + BRK_STOP_OFF) * S, yt, x0 + BRK_EAR_W * S, yt, '1/2', -22, _CS_INK, 11.5))
    o.append(_cs_dim(x0 + BRK_EAR_W * S, yb, x0 + BRK_EAR_W * S, yb - LEG_PIN_DROP * S, '1/2 in up', 16, _CS_INK, 11.5)); o.append(_cs_dim(x0, yb, x0, yt, '3/4', -16, _CS_INK, 11.5))
    for k, tx in enumerate(('Two 1/4 in holes, centered 1/2 in up from the', "foot's underside (the piece seen from the side).", 'The piece is symmetric, so any piece goes on', 'either side of the leg.')): o.append(_cs_t(30, yb + 34 + 15 * k, tx, 11.5, _CS_INK, 'start', 600 if k == 0 else 400))
    o.append(_cs_t(c2 - 30, 30, '2  Foot holes, seen from above', 13.5, _CS_INK, 'start', 700))
    S = 120; fx, fy = c2, 100
    o.append(_cs_r(fx, fy, BRK_EAR_W * S, BRK_LEGL * S, '#E3E7EB', _CS_INK, 1.4)); o.append(_cs_r(fx, fy, BRK_EAR_W * S, BRK_EAR_T * S, '#9AA3AB', _CS_INK, 1.2)); o.append(_cs_t(fx, fy - 6, 'upright (its edge)', 11, _CS_MUT, 'start', 400))
    yc = fy + (BRK_EAR_T + BRK_SCREW_OUT) * S
    for xs in BRK_SCREW_X:
        o.append(f'<circle cx="{fx + xs * S:.1f}" cy="{yc:.1f}" r="{5 / 64 * S:.1f}" fill="#fff" stroke="{_CS_INK}" stroke-width="1.5"/>')
    yf = fy + BRK_LEGL * S
    o.append(_cs_dim(fx, yf, fx + BRK_SCREW_X[0] * S, yf, '3/8', 16, _CS_INK, 11.5)); o.append(_cs_dim(fx + BRK_SCREW_X[0] * S, yf, fx + BRK_SCREW_X[1] * S, yf, '3/4', 16, _CS_INK, 11.5)); o.append(_cs_dim(fx + BRK_SCREW_X[1] * S, yf, fx + BRK_EAR_W * S, yf, '3/8', 16, _CS_INK, 11.5))
    o.append(_cs_dim(fx, fy, fx, yc, '9/16', -16, _CS_INK, 11.5))
    for k, tx in enumerate(('Two 5/32 in holes in each foot, in the middle of', 'the foot beyond the upright (clearance for the', '#6 pan head screws). Deburr both sides.')): o.append(_cs_t(c2 - 30, yf + 56 + 15 * k, tx, 11.5, _CS_INK, 'start', 600 if k == 0 else 400))
    o.append(_cs_t(c3 - 30, 30, '3  On the drill press', 13.5, _CS_INK, 'start', 700))
    S = 100; bx, by = c3 + 10, 280
    o.append(_cs_r(bx - 30, by, 250, 18, _CS_HARD, _CS_INK, 1.2)); o.append(_cs_t(bx + 110, by + 14, 'scrap board', 11, _CS_INK, 'start', 500))
    o.append(_cs_r(bx, by - BRK_EAR_T * S, BRK_EAR_H * S, BRK_EAR_T * S, '#9AA3AB', _CS_INK, 1.3))
    o.append(_cs_r(bx, by - BRK_LEGL * S, BRK_EAR_T * S, BRK_LEGL * S, '#9AA3AB', _CS_INK, 1.3))
    bitx = bx + LEG_PIN_DROP * S
    o.append(_cs_r(bitx - S / 8, by - 200, S / 4, 200 - BRK_EAR_T * S, '#B8BEC4', _CS_INK, 1.2)); o.append(_cs_r(bitx - 30, by - 244, 60, 44, '#5E636A', _CS_INK, 1.2))
    o.append(_cs_t(bitx + 36, by - 218, 'chuck', 11.5, _CS_INK, 'start', 500)); o.append(_cs_t(bitx + 22, by - 110, '1/4 in bit', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_dim(bx, by + 20, bitx, by + 20, '1/2 in', 16, _CS_INK, 11.5))
    o.append(_cs_t(bx - 28, by - BRK_LEGL * S - 8, 'foot points up', 11.5, _CS_INK, 'start', 600))
    for k, tx in enumerate(('Piece on its upright, foot up, on a scrap', 'board, clamped. Center punch, drill 1/8 in,', 'then 1/4 in. Deburr both sides.')): o.append(_cs_t(c3 - 30, by + 72 + 15 * k, tx, 11.5, _CS_INK, 'start', 600 if k == 0 else 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_brk_fit():
    """leg brackets, step 3: put a bracket together round a leg and fix it to the leaf (user, 2026-12-04)"""
    W, H = 940, 600; o = [_cs_svg(W, H, 'Leg brackets: set the two pieces round the leg, mark, drill, screw down, bolt on')]
    # ---- 1: end view, the leg as the gauge
    o.append(_cs_t(30, 30, '1  The leg is the gauge (end-on)', 13.5, _CS_INK, 'start', 700))
    S = 70; cx, yb = 195, 215; g2 = BRK_GAP / 2 * S
    o.append(_cs_r(cx - 2.4 * S, yb, 4.8 * S, 22, _CS_PLY, _CS_INK, 1.3)); o.append(_cs_t(cx, yb + 40, 'the leaf, back face up on the bench', 11.5, _CS_MUT, 'middle', 500))
    o.append(_cs_angle(cx - g2, yb, S, -1)); o.append(_cs_angle(cx + g2, yb, S, 1))
    o.append(_cs_r(cx - LEG_W / 2 * S, yb - (LEG_PIN_DROP + LEG_T / 2) * S, LEG_W * S, LEG_T * S, _CS_WOOD, _CS_INK, 1.3))
    for sg in (-1, 1): o.append(_cs_r(cx + sg * (LEG_W / 2) * S - (0 if sg > 0 else 2), yb - BRK_EAR_H * S, 2, BRK_EAR_H * S, '#fff', _CS_BLU, .8))
    o.append(_cs_t(30, 150, 'a sheet of paper each side', 11.5, _CS_BLU, 'start', 600)); o.append(_cs_l(110, 156, cx - g2 - 2, yb - 30, _CS_BLU, 1))
    o.append(_cs_dim(cx - g2, yb - BRK_EAR_H * S, cx + g2, yb - BRK_EAR_H * S, '1 9/16 in apart inside', -34, _CS_INK, 11.5))
    for k, tx in enumerate(('Lay the leg between the two pieces with paper', 'each side. Clamp both feet, mark the foot holes,', 'take it apart, drill 1/16 in pilot holes 3/8 in deep', '(tape on the bit) and screw both feet down.')): o.append(_cs_t(30, yb + 70 + 15 * k, tx, 11.5, _CS_INK, 'start', 600 if k == 0 else 400))
    # ---- 2: the leaf from the back
    px = 450
    o.append(_cs_t(px, 30, '2  Where it goes: the back of the leaf, looking at it', 13.5, _CS_INK, 'start', 700))
    S = 48; ox, oy = px + 130, 130; fe = oy + LEG_U[0] * S
    o.append(_cs_r(px, oy - 70, 440, fe - (oy - 70), _CS_PLY, _CS_INK, 1.3, '', .6)); o.append(_cs_l(px, fe, px + 440, fe, _CS_INK, 2.2)); o.append(_cs_t(px + 4, fe + 16, 'free edge (the edge you reach from the hallway)', 11.5, _CS_MUT, 'start', 400))
    xa, xb = ox - (BRK_EAR_W - BRK_PIN_END) * S, ox + BRK_PIN_END * S          # fold side to the right
    o.append(_cs_r(ox - BRK_PIN_END * S * 0 - .375 * S, oy - LEG_W / 2 * S, 4.6 * S, LEG_W * S, _CS_WOOD, _CS_INK, 1.2, '5 3', .75))
    o.append(_cs_poly([(ox + 4.2 * S, oy - LEG_W / 2 * S), (ox + 4.2 * S + 8, oy - LEG_W / 4 * S), (ox + 4.2 * S, oy), (ox + 4.2 * S + 8, oy + LEG_W / 4 * S), (ox + 4.2 * S, oy + LEG_W / 2 * S)], 'none', _CS_INK, 1.2))
    o.append(_cs_t(ox + 1.3 * S, oy + 4, 'the folded leg lies along here', 11.5, _CS_INK, 'start', 600))
    for sg in (-1, 1):
        zi = oy + sg * BRK_GAP / 2 * S; zt = zi + sg * BRK_LEGL * S
        o.append(_cs_r(xa, min(zi, zt), xb - xa, abs(zt - zi), '#D5DADF', _CS_INK, 1.2)); o.append(_cs_r(xa, min(zi, zi + sg * BRK_EAR_T * S), xb - xa, BRK_EAR_T * S, '#6B7178', _CS_INK, 1))
        for xs in BRK_SCREW_X:
            sx = xb - xs * S; sy = oy + sg * (BRK_GAP / 2 + BRK_EAR_T + BRK_FOOT / 2) * S
            o.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="4" fill="{_CS_DK}"/>')
    ext = (BRK_GAP / 2 + BRK_EAR_T + .15) * S
    for bxv, lab in ((ox, 'pin'), (ox - BRK_STOP_OFF * S, 'stop')):
        o.append(_cs_r(bxv - 3, oy - ext, 6, 2 * ext, '#555', _CS_INK, 1)); o.append(_cs_t(bxv + (4 if lab == 'pin' else -4), oy - ext - 6, lab, 11.5, _CS_RED, 'start' if lab == 'pin' else 'end', 700))
    o.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="3.4" fill="{_CS_RED}" stroke="#fff" stroke-width="1"/>')
    yd = oy + BRK_SPAN_U / 2 * S + 26
    o.append(_cs_dim(xa, yd, ox, yd, '1 in', 14, _CS_INK, 11.5)); o.append(_cs_dim(ox, yd, xb, yd, '1/2', 14, _CS_INK, 11.5))
    o.append(_cs_dim(px + 400, fe, px + 400, oy, '3 1/2 in', 14, _CS_INK, 11.5))
    for k, tx in enumerate(('Red dot: the pin mark, 3 1/2 in up from the free edge (legs 1 and 3;', '8 in for legs 2 and 4). Legs 1 to 3 fold toward the closet (right, as drawn),', 'leg 4 toward the rear doors: its bracket is the mirror image.')): o.append(_cs_t(px, fe + 40 + 15 * k, tx, 11.5, _CS_INK, 'start', 600 if k == 0 else 400))
    # ---- 3: the bolts
    qy = 430
    o.append(_cs_t(30, qy - 14, '3  Bolt it', 13.5, _CS_INK, 'start', 700))
    S = 70; cx = 215; yb = qy + 120; g2 = BRK_GAP / 2 * S
    o.append(_cs_angle(cx - g2, yb, S, -1, fill='#E3E7EB')); o.append(_cs_angle(cx + g2, yb, S, 1, fill='#E3E7EB'))
    o.append(_cs_r(cx - LEG_W / 2 * S, yb - (LEG_PIN_DROP + LEG_T / 2) * S, LEG_W * S, LEG_T * S, _CS_WOOD, _CS_INK, 1.3))
    yp = yb - LEG_PIN_DROP * S; xl = cx - g2 - BRK_EAR_T * S; xr = cx + g2 + BRK_EAR_T * S
    o.append(_cs_r(xl - 40, yp - 8, (xr - xl) + 40 + 22, 16, '#C9CFD5', _CS_INK, 1.2))
    o.append(_cs_r(xl - 52, yp - 14, 12, 28, '#8A9098', _CS_INK, 1.2, '', 1, 2)); o.append(_cs_r(xr + 22, yp - 14, 22, 28, '#8A9098', _CS_INK, 1.2, '', 1, 7))
    o.append(_cs_t(xl - 52, yp - 22, 'bolt head', 11, _CS_INK, 'start', 600)); o.append(_cs_t(xr + 10, yp - 22, 'nyloc nut', 11, _CS_INK, 'start', 600))
    for k, tx in enumerate(('Slide the leg between the uprights and line up the holes. Push the', '1/4-20 x 2 1/4 in pin bolt through (the hole nearer the fold side) and fit', 'the nyloc nut: turn it until it just grips, then back off a little so the leg', 'falls from flat by its own weight. Fit the stop bolt the same way, on the', 'side away from the fold, and tighten its nut: the leg rests on it at 90 degrees.')): o.append(_cs_t(450, qy + 20 + 16 * k, tx, 11.5, _CS_INK, 'start', 600 if k == 0 else 400))
    o.append('</svg>')
    return ''.join(o)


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
    o.append(_cs_r(X(vv0), Y(VENT_DROP), S * (vv1 - vv0), S * VENT_H, '#fff', _CS_RED, 1.6, '', 1, 6)); o.append(_cs_t(X((vv0 + vv1) / 2), Y(VENT_DROP + VENT_H / 2) + 4, 'vent opening 4 x 12', 12, _CS_RED, 'middle', 700))
    o.append(_cs_t(X((vv0 + vv1) / 2), Y(VENT_DROP + VENT_H) + 15, '14 wide, top 3 in under the hinge edge', 11, _CS_MUT, 'middle', 400))
    o.append(_cs_r(X(1), Y(LEAF_D - CORR_U - 1.3), S * (CORD_X + .7 - LEAF_X0 - 1), S * 2.6, _CS_RED, _CS_RED, 1, '4 3', .07))
    o.append(_cs_t(X(1) + 4, Y(LEAF_D - CORR_U) + 4, f'cord corridor, {fr8(CORR_U)} in up from the free edge (the next step)', 11.5, _CS_RED, 'start', 600))
    for i in range(4):
        c = LEG_X[i] - LEAF_X0; d = LEAF_D - LEG_U[i]
        o.append(_cs_r(X(min(c, c + LEG_DIR[i] * LEG_L)), Y(d - LEG_W / 2), S * LEG_L, S * LEG_W, '#D6B56F', _CS_INK, 1, '4 3', .35))
        xa_, xb_ = BRK_SPAN_X[i][0] - LEAF_X0, BRK_SPAN_X[i][1] - LEAF_X0
        for sg in (-1, 1):
            zi = d + sg * BRK_GAP / 2; zt = zi + sg * BRK_LEGL
            o.append(_cs_r(X(xa_), Y(min(zi, zt)), S * (xb_ - xa_), S * abs(zt - zi), '#B9C0C7', '#555', 1.1)); o.append(_cs_r(X(xa_), Y(min(zi, zi + sg * BRK_EAR_T)), S * (xb_ - xa_), S * BRK_EAR_T, '#555', '#555', .8))
        o.append(f'<circle cx="{X(c):.1f}" cy="{Y(d):.1f}" r="3.5" fill="{_CS_INK}"/>'); o.append(_cs_t(X(c) + (-BRK_EAR_W / 2 * S if i == 0 else (-BRK_EAR_W / 2 * S - 4 if i == 3 else 0)), Y(d + BRK_SPAN_U / 2) + 14 if i % 2 == 0 else Y(d - BRK_SPAN_U / 2) - 5, f'leg {i + 1}: pin at {fr16(c)}', 11, _CS_INK, 'start' if i == 0 else ('end' if i == 3 else 'middle'), 700))
    o.append(_cs_t(X(8), Y(LEAF_D) + 46, 'dashed: where each folded leg lies (legs 1, 2 and 3 fold toward the closet, leg 4 toward the rear doors)', 11.5, _CS_MUT, 'start', 400))
    o.append(_cs_dim(X(0), Y(LEAF_D), X(LEAF_W), Y(LEAF_D), '68 3/4', 18, _CS_MUT)); o.append(_cs_dim(X(LEAF_W), Y(0), X(LEAF_W), Y(LEAF_D), fr8(LEAF_D), 26, _CS_MUT))
    o.append(_cs_dim(X(0), Y(0) - 30, X(5), Y(0) - 30, '5', -2, _CS_MUT, 10.5)); o.append(_cs_dim(X(5), Y(0) + 30, X(19.75), Y(0) + 30, '14 3/4 between hinges', 12, _CS_MUT, 10.5))
    o.append(_cs_dim(X(0) - 18, Y(LEAF_D - LEG_U[0]), X(0) - 18, Y(LEAF_D), '', -2, _CS_MUT)); o.append(_cs_t(X(0) - 24, Y(LEAF_D - LEG_U[0] / 2) + 4, fr8(LEG_U[0]), 11, _CS_MUT, 'end', 600))
    o.append(_cs_t(X0, Y(LEAF_D) + 66, f'Mark the four pins {fr16(LEG_X[0] - LEAF_X0)}, {fr16(LEG_X[1] - LEAF_X0)}, {fr16(LEG_X[2] - LEAF_X0)} and {fr16(LEG_X[3] - LEAF_X0)} in from the rear end, in two rows: {fr8(LEG_U[0])} in up from the free edge (legs 1 and 3), {fr8(LEG_U[1])} in (legs 2 and 4).', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(X0, Y(LEAF_D) + 82, 'Band the edges (iron-on birch banding: my suggestion), sand to 150 and finish like the deck. Both faces stay flat: the legs, brackets and cords are on the back face.', 12, _CS_INK, 'start', 400))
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
        for sg in (-1, 1):       # the two pieces of angle seen from the rear: upright 3/4 tall beside the leg, foot along the back face pointing away from it
            yi = yc + sg * BRK_GAP / 2 * S; yt = yi + sg * BRK_LEGL * S
            o.append(_cs_r(x0 - BRK_EAR_T * S, min(yi, yt), BRK_EAR_T * S, abs(yt - yi), '#9AA1A8', '#555', 1)); o.append(_cs_r(x0 - BRK_EAR_H * S, min(yi, yi + sg * BRK_EAR_T * S), BRK_EAR_H * S, BRK_EAR_T * S, '#9AA1A8', '#555', 1))
        o.append(_cs_r(x0 - (LEG_PIN_DROP + LEG_T / 2) * S, yc - LEG_W / 2 * S, LEG_T * S, LEG_W * S, '#D6B56F', _CS_INK, 1.2))
        o.append(_cs_l(x0 - LEG_PIN_DROP * S, yc - (BRK_GAP / 2 + BRK_EAR_T + .15) * S, x0 - LEG_PIN_DROP * S, yc + (BRK_GAP / 2 + BRK_EAR_T + .15) * S, _CS_INK, 2.2))
    o.append(_cs_t(gx, top + ht - LEG_U[1] * S - 10, 'legs 2 and 4: 8 in up', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(gx, top + ht - LEG_U[0] * S + 4, 'legs 1 and 3: 3 1/2 in up', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_t(gx, top + 20, 'the pin (the dark line) points up', 11.5, _CS_INK, 'start', 400)); o.append(_cs_t(gx, top + 34, 'the leaf: upright while it hangs,', 11.5, _CS_INK, 'start', 400)); o.append(_cs_t(gx, top + 48, 'so gravity cannot drop a leg', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_t(x0 + 22, top + 10, 'hinge', 11, _CS_MUT, 'start', 600)); o.append(_cs_l(gx, top + ht, 420, top + ht, _CS_INK, 2)); o.append(_cs_t(x0 + 22, top + ht - 8, 'floor, 1/4 in under the free edge', 11, _CS_MUT, 'start', 400))
    ox = 520; floor = top + ht
    o.append(_cs_t(ox, 28, 'Night: the leaf is level, the legs stand', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(ox, top, 20 * S, .75 * S, _CS_AMB, _CS_INK, 1.5, '', .9))
    for u, op in ((LEG_U[1], .5), (LEG_U[0], 1)):
        px = ox + (LEAF_D - u) * S
        o.append(_cs_r(px - LEG_W / 2 * S, top + (.75 + LEG_PIN_DROP - LEG_PIN_END) * S, LEG_W * S, (LEG_BAR + LEG_PIN_END) * S, '#D6B56F', _CS_INK, 1, '', op))   # seen from the rear the leg is 1 1/2 in wide across the leaf (the pin goes through that width)
        o.append(_cs_l(px, top + (.75 + LEG_PIN_DROP + LEG_BAR) * S, px, floor - 4, '#8A8F96', 4)); o.append(_cs_r(px - LEG_PAD_R * S, floor - 4, 2 * LEG_PAD_R * S, 4, _CS_DK, _CS_INK, 1))
        o.append(f'<circle cx="{px:.1f}" cy="{top + (.75 + LEG_PIN_DROP) * S:.1f}" r="4" fill="#fff" stroke="{_CS_INK}" stroke-width="1.6"/>')
    px1 = ox + (LEAF_D - LEG_U[0]) * S
    o.append(_cs_t(px1 + 22, top + 5 * S, 'pine leg, 18 1/4 below the pin', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(px1 + 22, top + 15 * S, 'foot sticks out about 1 in, set once', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_l(ox - 40, floor, ox + LEAF_D * S + 50, floor, _CS_INK, 2)); o.append(_cs_t(ox + 2, top - 6, 'hinge', 11, _CS_MUT, 'start', 600)); o.append(_cs_t(px1 + 4, top - 6, f'land {fr8(BED_W - LEG_U[0])} and {fr8(BED_W - LEG_U[1])} in out', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_t(gx, 340, 'Each leg swings on a 1/4 in bolt through the bracket\'s two uprights; a second bolt beside it, on the side away from the fold, stops the leg at 90 degrees.', 12, _CS_INK, 'start', 400))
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


# ---------------------------------------------------------------- the cord, threaded (user, 2026-12-06: 'show me better details and pics of how to rope the cord through the legs for use')
# the leaf is seen from underneath (the free edge at the bottom, the rear doors on the left), every position is in from the leaf's REAR end (bench numbers)
_CS_CCOL = ('#E8782A', '#2F78D0', '#2F9E5A', '#8A4FC0')       # the four cords: leg 1 orange, 2 blue, 3 green, 4 purple (the Cord 3D page's colors)
CORD_OUT = tuple(CORR_U - .45 + (i - 1.5) * .15 for i in range(4))      # the lanes the four cords run east in (drawn apart so they can be told apart; the real ones lie side by side)
CORD_RET = tuple(CORR_U + .45 + (i - 1.5) * .15 for i in range(4))      # and come back west in
_CS_EYE_OF = CORD_EYE_OF
def _cs_leaf_x(v): return v - LEAF_X0
_cs_stand, _cs_cord_len, _cs_ftin = cord_stand, cord_len, ftin     # shelfdata.py has them now (twoparts.py uses CORD_CUT too)
def _cs_num(x, y, n, col='#1b1b1b'):
    """a lettered bubble for a station of the cord (letters, so they are not mixed up with the legs' numbers)"""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{col}"/>' + _cs_t(x, y + 4, str(n), 11.5, '#fff', 'middle', 700).replace('paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round', '')
def _cs_arrowhead(x, y, ang, col, s=6):
    """a small triangle at (x, y) pointing along ang (radians, screen)"""
    c, sn = _mcs.cos(ang), _mcs.sin(ang)
    p = [(x + c * s, y + sn * s), (x - c * s - sn * s * .7, y - sn * s + c * s * .7), (x - c * s + sn * s * .7, y - sn * s - c * s * .7)]
    return _cs_poly(p, col, col, 1)
def _cs_path(pts, col, sw=1.8, dash='', arrows=()):
    """a polyline; an arrowhead on the middle of each segment index in `arrows`"""
    o = [f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>']
    for k in arrows:
        (x1, y1), (x2, y2) = pts[k], pts[k + 1]; o.append(_cs_arrowhead((x1 + x2) / 2, (y1 + y2) / 2, _mcs.atan2(y2 - y1, x2 - x1), col))
    return ''.join(o)
def _cs_ring(x, y, r, col=_CS_INK, sw=1.6, fill='#fff'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def _cs_f_cord_route():
    """cord figure 1: the whole route, the leaf seen from underneath, legs standing, knob at rest"""
    W, H = 940, 540; S = 12.8; OX = 40; OY = 62
    X = lambda x: OX + S * (x - LEAF_X0); U = lambda u: OY + S * (LEAF_D - u)
    o = [_cs_svg(W, H, 'The four cords: from each leg, through its ring eye, along the corridor, round the turn-around eye and back to the knob')]
    o.append(_cs_t(OX, 22, 'The route of the cords: leaf level, seen from underneath, legs standing, knob at rest', 13, _CS_INK, 'start', 700))
    o.append(_cs_t(OX, 40, 'Rear-door end on the left, closet end on the right. Every position is in from the leaf\'s rear end. The four cords are drawn apart; in real life they lie side by side.', 11, _CS_MUT, 'start', 400))
    o.append(_cs_r(X(LEAF_X0), U(LEAF_D), S * LEAF_W, S * LEAF_D, _CS_PLY, _CS_INK, 1.4))
    for h in HINGE_C: o.append(_cs_r(X(h - HINGE_L / 2), U(LEAF_D), S * HINGE_L, S * HINGE_W, '#B7BDC4', '#555', .8))
    o.append(_cs_t(OX + 6, U(LEAF_D) + 24, 'hinge line (top)', 10.5, _CS_MUT, 'start', 600)); o.append(_cs_t(OX + S * LEAF_W / 2, U(0) + 13, 'free edge (the front of the bed)', 10.5, _CS_MUT, 'middle', 600))
    o.append(_cs_r(X(LEAF_X0 + 1), U(CORR_U + 1.3), S * (CORD_X + .7 - LEAF_X0 - 1), S * 2.6, '#B3261E', '#B3261E', .8, '4 3', .06))
    o.append(_cs_t(X(14.2), U(CORR_U - 1.3) + 12, 'corridor, 5 3/4 in in from the edge', 10.5, _CS_RED, 'start', 600))
    for i in range(4):                                       # brackets and standing legs, seen end-on from underneath: a 3/4 x 1 1/2 in end and the foot's pad
        px, pu = LEG_X[i], LEG_U[i]
        for sg in (-1, 1):
            u0 = pu + sg * BRK_GAP / 2; u1 = u0 + sg * BRK_LEGL
            o.append(_cs_r(X(BRK_SPAN_X[i][0]), U(max(u0, u1)), S * BRK_EAR_W, S * BRK_LEGL, '#D5DADF', '#666', .7))
        o.append(_cs_r(X(px - LEG_T / 2), U(pu + LEG_W / 2), S * LEG_T, S * LEG_W, '#D6B56F', _CS_INK, .9)); o.append(f'<circle cx="{X(px):.1f}" cy="{U(pu):.1f}" r="{S * LEG_PAD_R:.1f}" fill="#151618" fill-opacity=".8"/>')
        bx, by = X(px) - 26, U(pu)
        o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="9" fill="{_CS_CCOL[i]}"/>' + _cs_t(bx, by + 4, str(i + 1), 11.5, '#fff', 'middle', 700).replace('paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round', ''))
    for i in range(4):                                       # the cords
        col = _CS_CCOL[i]; px, pu = LEG_X[i], LEG_U[i]; toward = 1 if pu < CORR_U else -1
        au = pu + toward * (LEG_W / 2 + EYE_OUT); ex = EYES_X[_CS_EYE_OF[i]]
        o.append(_cs_path([(X(px), U(au)), (X(ex), U(CORD_OUT[i])), (X(CORD_X), U(CORD_OUT[i]))], col, 2.0, '', (0, 1)))
        o.append(f'<path d="M{X(CORD_X):.1f} {U(CORD_OUT[i]):.1f} C{X(CORD_X) + 12:.1f} {U(CORD_OUT[i]):.1f} {X(CORD_X) + 12:.1f} {U(CORD_RET[i]):.1f} {X(CORD_X):.1f} {U(CORD_RET[i]):.1f}" fill="none" stroke="{col}" stroke-width="2"/>')
        o.append(_cs_path([(X(CORD_X), U(CORD_RET[i])), (X(CORD_J0) + 4, U(CORR_U + (i - 1.5) * .12))], col, 2.0, '', (0,)))
    for k, e in enumerate(EYES_X): o.append(_cs_ring(X(e), U(CORR_U), S * (.55 if k == 5 else .38), '#444', 1.6))
    o.append(_cs_path([(X(CORD_J0), U(CORR_U)), (X(CORD_TAIL_X), U(CORR_U + .5))], '#444', 2.2, '4 3'))
    o.append(_cs_r(X(CCL_X - 1.2), U(CORR_U + 1.0), S * 2.4, S * 1.0, '#9AA1A8', '#333', 1))
    o.append(_cs_ring(X(CORD_TAIL_X), U(CORR_U + .5), S * .3, '#444', 1.4)); o.append(f'<circle cx="{X(CORD_TAIL_X) - 8:.1f}" cy="{U(CORR_U + .5):.1f}" r="4" fill="#444"/>')
    o.append(f'<circle cx="{X(CORD_J0):.1f}" cy="{U(CORR_U):.1f}" r="{S * .75:.1f}" fill="#A8794A" stroke="#5A3A00" stroke-width="1"/>')
    # lettered stations: a bubble above the leaf's middle with a thin leader down to its item
    r1, r2 = U(15.5), U(12.2)
    for letter, x, u, row in (('A', LEG_X[0], LEG_U[0] + LEG_W / 2, r1), ('B', EYES_X[0], CORR_U, r1), ('C', EYES_X[1], CORR_U, r1), ('G', CORD_TAIL_X, CORR_U + .5, r1), ('F', CCL_X, CORR_U + 1.0, r1),
                              ('E', CORD_J0, CORR_U, r1), ('D', CORD_X, CORR_U, r2), ('H', CORD_TAIL_X - .55, CORR_U + .5, r2)):
        o.append(_cs_l(X(x), row + 9, X(x), U(u) - 2, '#1b1b1b', .8, '2 2')); o.append(_cs_num(X(x), row, letter))
    ry = U(0) + 34                                            # the ruler under the leaf: where the six ring eyes are
    o.append(_cs_t(OX, ry + 2, 'ring eyes:', 10.5, _CS_MUT, 'start', 600))
    for e in EYES_X:
        o.append(_cs_l(X(e), ry - 14, X(e), ry - 9, '#555', 1)); o.append(_cs_t(X(e), ry + 2, fr16(_cs_leaf_x(e)), 10.5, _CS_INK, 'middle', 700))
    ly = ry + 30
    leg = (f'A  screw eye in the side of each leg, {fr8(LEG_EYE_UP)} in above the end (pad = the dark dot)', f'B  ring eye of leg 1, at {fr16(_cs_leaf_x(EYES_X[0]))} (leg 2 uses the third, at {fr16(_cs_leaf_x(EYES_X[2]))}; legs 3 and 4 the fifth, at {fr16(_cs_leaf_x(EYES_X[4]))})',
           'C  guide ring eyes: the cords just run straight through', f'D  turn-around ring at {fr16(_cs_leaf_x(CORD_X))}, 5/8 in: eight strands go through it',
           f'E  knob, a wood bead, at rest {fr16(_cs_leaf_x(CORD_J0))}: the four cords and the pull cord are tied to it', f'F  cam cleat at {fr16(_cs_leaf_x(CCL_X))}: the pull cord runs through its jaws',
           f'G  tail eye at {fr16(_cs_leaf_x(CORD_TAIL_X))}: a small ring eye the pull cord\'s tail runs through', 'H  stopper knot in the pull cord, just west of the tail eye')
    for k, tx in enumerate(leg):
        cx, cy = 40 + (k // 4) * 470, ly + (k % 4) * 17
        o.append(_cs_num(cx + 9, cy - 4, tx[0])); o.append(_cs_t(cx + 24, cy, tx[3:], 10.5, _CS_INK, 'start', 500))
    ty = ly + 84
    o.append(_cs_t(OX, ty, 'Cut each cord this long (foot to its ring eye, east to the turn-around ring, back to the knob, plus 12 in for the knots and adjusting):', 11, _CS_INK, 'start', 700))
    for i in range(4):
        st, fo = _cs_stand(i); ex = EYES_X[_CS_EYE_OF[i]]
        o.append(f'<circle cx="{OX + 10 + i * 230:.1f}" cy="{ty + 22:.1f}" r="7" fill="{_CS_CCOL[i]}"/>' + _cs_t(OX + 24 + i * 230, ty + 26, f'leg {i + 1}: {_cs_ftin(CORD_CUT[i])}', 11.5, _CS_INK, 'start', 700))
        o.append(_cs_t(OX + 24 + i * 230, ty + 41, f'{fr8(st)} + {fr8(CORD_X - ex)} + {fr8(CORD_X - CORD_J0)} + 12', 10.5, _CS_MUT, 'start', 400))
    o.append(_cs_t(OX, ty + 62, f'Pull cord: {_cs_ftin(CORD_PULL_CUT)}.   All together about {_cs_ftin(sum(CORD_CUT) + CORD_PULL_CUT)} of 1/8 in low-stretch cord.', 11, _CS_INK, 'start', 600))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_cord_path1():
    """cord figure 2 (user, 2026-12-06: 'show me the path on a drawing', 'put the path drawing in the steps'): leg 1's cord alone, A to E, the other legs grey"""
    W, H = 940, 570; S = 12.8; OX = 40; OY = 78
    X = lambda x: OX + S * (x - LEAF_X0); U = lambda u: OY + S * (LEAF_D - u)
    col = _CS_CCOL[0]
    o = [_cs_svg(W, H, "Leg 1's cord from the screw eye in the leg, through ring eye 1 and the guide eyes, round the turn-around ring and back to the knob")]
    o.append(_cs_t(OX, 24, "Leg 1's cord: where it goes (leaf seen from underneath, legs standing, knob at rest)", 13.5, _CS_INK, 'start', 700))
    o.append(_cs_t(OX, 43, "Rear-door end on the left, closet end on the right. Every position is in from the leaf's rear end. Legs 2 to 4 are grey: their cords start further east.", 11, _CS_MUT, 'start', 400))
    o.append(_cs_r(X(LEAF_X0), U(LEAF_D), S * LEAF_W, S * LEAF_D, _CS_PLY, _CS_INK, 1.4))
    for h in HINGE_C: o.append(_cs_r(X(h - HINGE_L / 2), U(LEAF_D), S * HINGE_L, S * HINGE_W, '#B7BDC4', '#555', .8))
    o.append(_cs_t(OX + 6, U(LEAF_D) + 24, 'hinge line (top)', 10.5, _CS_MUT, 'start', 600)); o.append(_cs_t(OX + S * LEAF_W / 2, U(0) + 13, 'free edge (the front of the bed)', 10.5, _CS_MUT, 'middle', 600))
    o.append(_cs_r(X(LEAF_X0 + 1), U(CORR_U + 1.3), S * (CORD_X + .7 - LEAF_X0 - 1), S * 2.6, '#B3261E', '#B3261E', .8, '4 3', .06))
    o.append(_cs_t(X(15), U(CORR_U - 1.3) + 12, 'the corridor, 5 3/4 in in from the free edge', 10.5, _CS_RED, 'start', 600))
    for i in range(4):                                       # brackets and standing legs, seen end-on from underneath; leg 1 in full, the others pale
        px, pu = LEG_X[i], LEG_U[i]
        for sg in (-1, 1):
            u0 = pu + sg * BRK_GAP / 2; u1 = u0 + sg * BRK_LEGL
            o.append(_cs_r(X(BRK_SPAN_X[i][0]), U(max(u0, u1)), S * BRK_EAR_W, S * BRK_LEGL, '#D5DADF', '#666', .7, '', 1 if i == 0 else .45))
        o.append(_cs_r(X(px - LEG_T / 2), U(pu + LEG_W / 2), S * LEG_T, S * LEG_W, '#D6B56F' if i == 0 else '#CFC9B8', _CS_INK if i == 0 else '#999', .9 if i == 0 else .7))
        o.append(f'<circle cx="{X(px):.1f}" cy="{U(pu):.1f}" r="{S * LEG_PAD_R:.1f}" fill="#151618" fill-opacity="{.85 if i == 0 else .25}"/>')
        bx, by = X(px) - 24, U(pu)
        o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="9" fill="{col if i == 0 else "#B8B4A6"}"/>' + _cs_t(bx, by + 4, str(i + 1), 11.5, '#fff', 'middle', 700).replace('paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round', ''))
    au = LEG_U[0] + LEG_W / 2 + EYE_OUT; ex = EYES_X[0]; lo, lr = CORD_OUT[0], CORD_RET[0]     # leg 1's cord, bold
    o.append(_cs_path([(X(LEG_X[0]), U(au)), (X(ex), U(lo)), (X(CORD_X), U(lo))], col, 3.4, '', (0,)))
    for k in (1, 2, 3, 4): o.append(_cs_arrowhead(X((EYES_X[k] + EYES_X[k - 1]) / 2), U(lo), 0, col, 7))
    o.append(f'<path d="M{X(CORD_X):.1f} {U(lo):.1f} C{X(CORD_X) + 15:.1f} {U(lo):.1f} {X(CORD_X) + 15:.1f} {U(lr):.1f} {X(CORD_X):.1f} {U(lr):.1f}" fill="none" stroke="{col}" stroke-width="3.4"/>')
    o.append(_cs_path([(X(CORD_X), U(lr)), (X(CORD_J0) + 4, U(lr))], col, 3.4))
    o.append(_cs_arrowhead(X((CORD_X + CORD_J0) / 2 + .6), U(lr), _mcs.pi, col, 7))
    for k, e in enumerate(EYES_X): o.append(_cs_ring(X(e), U(CORR_U), S * (.55 if k == 5 else .38), '#444', 1.6))
    o.append(f'<circle cx="{X(CORD_J0):.1f}" cy="{U(CORR_U):.1f}" r="{S * .75:.1f}" fill="#A8794A" stroke="#5A3A00" stroke-width="1"/>')
    o.append(_cs_path([(X(CORD_J0) - 9, U(CORR_U + .1)), (X(CORD_TAIL_X), U(CORR_U + .5))], '#888', 2.0, '4 3'))   # the pull cord, grey: a fifth piece
    o.append(_cs_r(X(CCL_X - 1.2), U(CORR_U + 1.0), S * 2.4, S * 1.0, '#9AA1A8', '#333', 1)); o.append(_cs_ring(X(CORD_TAIL_X), U(CORR_U + .5), S * .3, '#888', 1.2))
    o.append(_cs_t(X(CCL_X), U(CORR_U + 1.0) - 6, 'cam cleat', 10, _CS_MUT, 'middle', 600)); o.append(_cs_t(X(CORD_TAIL_X) - 4, U(CORR_U + .5) - 12, 'tail eye', 10, _CS_MUT, 'end', 600))
    o.append(_cs_t(X(CORD_J0) - 30, U(CORR_U + 1.0) - 38, 'grey dashed line = the pull cord (a fifth piece, not part of leg 1)', 10, _CS_MUT, 'end', 500))
    r1, r2 = U(15.2), U(11.6)                                 # the lettered stations of the route figure, A to E, in the order the cord runs
    for letter, x, u, row in (('A', LEG_X[0], au, r1), ('B', EYES_X[0], CORR_U, r1), ('D', CORD_X, CORR_U, r2), ('E', CORD_J0, CORR_U, r1)):
        o.append(_cs_l(X(x), row + 11, X(x), U(u) - 3, '#1b1b1b', .8, '2 2')); o.append(_cs_num(X(x), row, letter, col))
    xm = (EYES_X[1] + EYES_X[4]) / 2; o.append(_cs_num(X(xm), r1, 'C', col))
    for k in (1, 4): o.append(_cs_l(X(EYES_X[k]), r1 + 11, X(EYES_X[k]), U(CORR_U) - 5, '#1b1b1b', .8, '2 2'))
    o.append(_cs_l(X(EYES_X[1]), r1 + 20, X(EYES_X[4]), r1 + 20, '#1b1b1b', .8))
    ry = U(0) + 36                                            # the ruler under the leaf
    for k, e in enumerate([LEG_X[0]] + list(EYES_X) + [CORD_J0]):
        o.append(_cs_l(X(e), ry - 14, X(e), ry - 9, '#555', 1))
        o.append(_cs_t(X(e) + (6 if e == CORD_X else -6 if e == CORD_J0 else 0), ry + (16 if e == CORD_X else 2), fr16(_cs_leaf_x(e)), 10, _CS_INK, 'end' if e in (CORD_X, CORD_J0) else 'middle', 700))
    o.append(_cs_t(OX, ry + 20, 'numbers = inches in from the rear end of the leaf', 10.5, _CS_MUT, 'start', 600))
    ly = ry + 50
    rows = (('A', f"Tie it to the screw eye in the side of leg 1 (pin at {fr16(_cs_leaf_x(LEG_X[0]))} in, {fr8(LEG_U[0])} in up from the free edge). Cord cut {_cs_ftin(CORD_CUT[0])}."),
            ('B', f"Up to ring eye 1 at {fr16(_cs_leaf_x(EYES_X[0]))} in, in the corridor, and through it."),
            ('C', f"East along the corridor through the four guide eyes ({', '.join(fr16(_cs_leaf_x(e)) for e in EYES_X[1:5])} in)."),
            ('D', f"Through the big turn-around ring at {fr16(_cs_leaf_x(CORD_X))} in (it holds all eight strands) and back west beside itself."),
            ('E', f"To the knob at {fr16(_cs_leaf_x(CORD_J0))} in, {fr8(CORD_X - CORD_J0)} in west of the ring: tied there with the other three cords and the pull cord."))
    for k, (n, tx) in enumerate(rows):
        cy = ly + k * 24
        o.append(_cs_num(OX + 11, cy - 4, n, col)); o.append(_cs_t(OX + 30, cy, tx, 12, _CS_INK, 'start', 500))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_cord_leg():
    """cord figure 2: one leg from the side (looking from the free edge toward the hinge): standing, and folded, with the cord to its ring eye"""
    W, H = 940, 500; S = 16.0; PX = 150; Z0 = 140
    X = lambda dx: PX + S * dx; Z = lambda z: Z0 + S * z
    col = _CS_CCOL[0]
    o = [_cs_svg(W, H, 'One leg from the side: the cord from the foot to the ring eye, leg standing and leg folded')]
    o.append(_cs_t(30, 22, 'At the leg (leg 1 shown): the cord is tied to the foot and slides through the ring eye', 13, _CS_INK, 'start', 700))
    o.append(_cs_t(30, 40, 'Seen from the free edge, looking toward the hinge. The leaf is level, its back face is the bottom face; the floor is 19 3/4 in below it.', 11, _CS_MUT, 'start', 400))
    # the leaf, the floor
    o.append(_cs_r(X(-7), Z(-.75), S * 43, S * .75, _CS_PLY, _CS_INK, 1.3)); o.append(_cs_t(X(-6.5), Z(-.75) - 5, 'leaf, back face down', 10.5, _CS_MUT, 'start', 600))
    o.append(f'<path d="M{X(36):.1f} {Z(-.75) - 4:.1f} l6 5 l-6 5 l6 5" stroke="{_CS_MUT}" stroke-width="1.2" fill="none"/>')
    o.append(_cs_l(X(-7), Z(DECK_U), X(22), Z(DECK_U), _CS_INK, 2)); o.append(_cs_t(X(-6.5), Z(DECK_U) + 14, 'floor', 10.5, _CS_MUT, 'start', 600))
    # bracket (two pieces of angle, seen end-on: 3/4 tall, 1 1/2 long), the pin and the stop bolt
    o.append(_cs_r(X(-BRK_STOP_OFF - .5), Z(0), S * BRK_EAR_W, S * BRK_EAR_H, '#D5DADF', '#666', 1))
    # the folded leg (ghost): lying flat along the leaf toward the closet
    o.append(_cs_r(X(-LEG_PIN_END), Z(LEG_PIN_DROP - LEG_T / 2), S * (LEG_BAR + LEG_PIN_END), S * LEG_T, '#D6B56F', _CS_INK, 1, '4 3', .45))
    o.append(_cs_r(X(LEG_BAR), Z(LEG_PIN_DROP - .125), S * .75, S * .25, '#777', _CS_INK, .8, '', .5)); o.append(_cs_r(X(LEG_BAR + .75), Z(LEG_PIN_DROP - LEG_PAD_R), S * .25, S * 2 * LEG_PAD_R, _CS_INK, _CS_INK, .8, '', .5))
    o.append(_cs_t(X(LEG_BAR) + 6, Z(LEG_PIN_DROP + LEG_T / 2) + 34, 'leg folded flat (dashed)', 10.5, _CS_MUT, 'start', 600))
    # the standing leg
    top = LEG_PIN_DROP - LEG_PIN_END; bot = LEG_PIN_DROP + LEG_BAR
    o.append(_cs_r(X(-LEG_T / 2), Z(top), S * LEG_T, S * (bot - top), '#D6B56F', _CS_INK, 1.3))
    o.append(_cs_r(X(-.125), Z(bot), S * .25, S * (LEG_FOOT - .25), '#777', _CS_INK, .8)); o.append(_cs_r(X(-LEG_PAD_R), Z(bot + LEG_FOOT - .25), S * 2 * LEG_PAD_R, S * .25, _CS_INK, _CS_INK, .8))
    o.append(_cs_ring(X(-BRK_STOP_OFF), Z(LEG_PIN_DROP), 3.2, '#222', 1.2)); o.append(_cs_ring(X(0), Z(LEG_PIN_DROP), 3.6, '#222', 1.6, '#fff'))
    o.append(_cs_l(X(-BRK_STOP_OFF), Z(LEG_PIN_DROP) + 4, X(-1.6), Z(2.3), '#555', .8)); o.append(_cs_t(X(-1.7), Z(2.3) + 12, 'stop bolt', 10.5, _CS_INK, 'end', 600))
    o.append(_cs_l(X(0), Z(LEG_PIN_DROP) + 4, X(1.2), Z(2.3), '#555', .8)); o.append(_cs_t(X(1.3), Z(2.3) + 12, 'pin (the 1/4 in bolt)', 10.5, _CS_INK, 'start', 600))
    # the swing
    r = S * LEG_BAR
    o.append(f'<path d="M{X(0):.1f} {Z(bot):.1f} A{r:.1f} {r:.1f} 0 0 0 {X(LEG_BAR):.1f} {Z(LEG_PIN_DROP):.1f}" fill="none" stroke="{_CS_MUT}" stroke-width="1.3" stroke-dasharray="3 4"/>')
    o.append(_cs_arrowhead(X(LEG_BAR) - 2, Z(LEG_PIN_DROP) + 1, -_mcs.pi / 2 + .0, _CS_MUT, 6))
    o.append(_cs_t(X(14) , Z(14) , 'the foot swings up this way', 10.5, _CS_MUT, 'start', 600))
    # the ring eye, the screw eye, the cord
    ex = CORD_EOFF
    ax, az = X(0), Z(bot - LEG_EYE_UP)
    o.append(_cs_l(X(ex), Z(0), X(ex), Z(.12), '#555', 1.4)); o.append(_cs_ring(X(ex), Z(.3), 5, '#444', 1.8))
    o.append(_cs_path([(ax, az), (X(ex), Z(.3))], col, 2.2, '', ())); o.append(_cs_arrowhead(X(ex / 2) + 4, (az + Z(.3)) / 2, _mcs.atan2(Z(.3) - az, X(ex) - ax), col, 6))
    o.append(_cs_ring(ax, az, 3.5, '#444', 1.4, 'none')); o.append(_cs_num(ax + 30, az + 6, 'A')); o.append(_cs_num(X(ex), Z(-.75) - 20, 'B'))
    fax, faz = X(LEG_BAR - LEG_EYE_UP), Z(LEG_PIN_DROP)
    o.append(_cs_path([(fax, faz), (X(ex), Z(.38))], col, 2.2, '5 3', ())); o.append(_cs_ring(fax, faz, 2.8, '#444', 1.2))
    st, fo = _cs_stand(0)
    o.append(_cs_t(X(ex / 2) + 18, (az + Z(.3)) / 2 + 28, f'cord standing: {fr8(st)} in', 11.5, col, 'start', 700))
    o.append(_cs_t(X(ex) + 18, Z(LEG_PIN_DROP + LEG_T / 2) + 56, f'folded: {fr8(fo)} in', 11.5, col, 'start', 700)); o.append(_cs_l(X(ex) + 14, Z(LEG_PIN_DROP + LEG_T / 2) + 51, X(ex) + 4, Z(1.1), col, .9))
    o.append(_cs_path([(X(ex) + 6, Z(.3)), (X(33), Z(.3))], col, 2.0, '', ())); o.append(_cs_arrowhead(X(30), Z(.3), 0, col, 6))
    o.append(_cs_t(X(14), Z(-.75) - 22, 'on east along the corridor (behind the leg)', 10.5, col, 'start', 700)); o.append(_cs_t(X(14), Z(-.75) - 9, 'to the turn-around ring and back to the knob', 10.5, col, 'start', 700))
    # dimensions
    o.append(_cs_dim(X(0), Z(-.75) - 40, X(ex), Z(-.75) - 40, '', 0, _CS_INK)); o.append(_cs_t(X(ex / 2), Z(-.75) - 47, '11 in: the ring eye is 11 in from the pin, toward the closet', 10.5, _CS_INK, 'middle', 600))
    o.append(_cs_dim(X(-3.2), Z(LEG_PIN_DROP), X(-3.2), Z(bot), '', 0, _CS_INK)); o.append(_cs_t(X(-3.5), Z(10), f'{fr8(LEG_BAR)} in of leg', 10.5, _CS_INK, 'end', 600)); o.append(_cs_t(X(-3.5), Z(10) + 13, 'below the pin', 10.5, _CS_INK, 'end', 600))
    o.append(_cs_t(X(0) + 14, Z(DECK_U) + 15, f'A: screw eye in the side of the leg, {fr8(LEG_EYE_UP)} in above the end (the face toward the corridor, so on the far side of the leg here)', 10.5, _CS_INK, 'start', 600))
    # the explanation, right
    tx = 520; ty = 250
    lines = (('How it works', 12.5, 700, _CS_INK),
             (f'Standing: {fr8(st)} in of cord from the screw eye (A)', 11.5, 500, _CS_INK), ('to the ring eye (B). Folded flat: only ' + fr8(fo) + ' in.', 11.5, 500, _CS_INK),
             (f'The difference, about {fr8(st - fo)} in, has to come through', 11.5, 500, _CS_INK), ('the ring eye. Pull the knob: the cord slides through', 11.5, 500, _CS_INK), ('the ring eyes, drags the foot up and the leg swings', 11.5, 500, _CS_INK), ('90 degrees to lie flat on the leaf.', 11.5, 500, _CS_INK),
             ('Lift the cord out of the cleat: the leg\'s own weight', 11.5, 500, _CS_INK), ('swings it down and pulls the cord back out.', 11.5, 500, _CS_INK),
             ('So the ring eyes must be smooth: a leg weighs only', 11.5, 500, _CS_RED), ('about 6 oz and has to pull the cord back by itself.', 11.5, 500, _CS_RED))
    for k, (t_, sz, w, c) in enumerate(lines): o.append(_cs_t(tx, ty + k * 17 + (6 if k else 0), t_, sz, c, 'start', w))
    o.append('</svg>')
    return ''.join(o)


def _cs_lines(o, x, y, lines, sz=10.5, dy=15, col=_CS_INK, w=500):
    for k, t_ in enumerate(lines): o.append(_cs_t(x, y + k * dy, t_, sz, col, 'start', w))


def _cs_f_cord_steps():
    """cord figure 3: four close-ups in order: tie on at the foot, up to the ring eye, which ring eye each cord starts at, round the turn-around ring"""
    PW, PH = 470, 380; W, H = 2 * PW, 2 * PH
    o = [_cs_svg(W, H, 'Rigging the cord, four close-ups: the knot at the foot, the ring eye, which ring eye each cord starts at, the turn-around ring')]
    o.append(_cs_l(PW, 8, PW, H - 8, '#D8D4C6', 1)); o.append(_cs_l(8, PH, W - 8, PH, '#D8D4C6', 1))
    col = _CS_CCOL[0]
    # ---- 1: the knot at the foot (the foot end of a leg seen from the rear doors; the leg is 1 1/2 in wide and the eye is in its right-hand side, the face toward the corridor)
    S = 50; cx = 170; ey = 160
    o.append(_cs_t(14, 24, '1  Tie the cord to the screw eye (in the side of the leg)', 12.5, _CS_INK, 'start', 700))
    o.append(_cs_r(cx - LEG_W / 2 * S, 46, LEG_W * S, ey - 46, '#D6B56F', _CS_INK, 1.3)); o.append(f'<path d="M{cx - LEG_W / 2 * S - 3:.1f} 46 l{LEG_W * S / 4 + 2:.1f} -5 l{LEG_W * S / 2:.1f} 10 l{LEG_W * S / 4 + 2:.1f} -5" stroke="{_CS_INK}" stroke-width="1.3" fill="#fff"/>')
    o.append(_cs_r(cx - .125 * S, ey, .25 * S, .75 * S, '#8A8F96', _CS_INK, 1)); o.append(_cs_r(cx - LEG_PAD_R * S, ey + .75 * S, 2 * LEG_PAD_R * S, .25 * S, _CS_DK, _CS_INK, 1))
    fx = cx + LEG_W / 2 * S; ry = ey - LEG_EYE_UP * S; ex_ = fx + EYE_OUT * S + 7; ey_ = ry
    o.append(_cs_l(fx, ry, ex_ - 8, ry, '#555', 2.6)); o.append(_cs_ring(ex_, ey_, 9, '#444', 2.2, 'none'))
    o.append(_cs_path([(440, 62), (ex_ + 28, ey_ - 30), (ex_ + 6, ey_ - 9)], col, 3.0, '', ()))
    o.append(f'<path d="M{ex_ - 6:.1f} {ey_ + 6:.1f} C{ex_ + 2:.1f} {ey_ + 26:.1f} {ex_ + 44:.1f} {ey_ + 22:.1f} {ex_ + 36:.1f} {ey_ - 22:.1f}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
    for k in (0, 1): o.append(f'<ellipse cx="{ex_ + 24 - k * 6:.1f}" cy="{ey_ - 26 + k * 10:.1f}" rx="9" ry="4.5" transform="rotate(60 {ex_ + 24 - k * 6:.1f} {ey_ - 26 + k * 10:.1f})" fill="none" stroke="{col}" stroke-width="3"/>')
    o.append(_cs_path([(ex_ + 36, ey_ - 22), (ex_ + 52, ey_ - 6)], col, 3.0, '', ()))
    o.append(_cs_num(ex_ + 4, ey_ + 38, 'A')); o.append(_cs_t(ex_ + 18, ey_ + 42, 'screw eye', 10.5, _CS_INK, 'start', 700)); o.append(_cs_t(cx - 46, ey + 40, 'foot', 10.5, _CS_MUT, 'end', 600))
    o.append(_cs_t(PW - 14, 52, 'cord from the ring eye', 10.5, col, 'end', 700)); o.append(_cs_t(ex_ + 62, ey_ + 6, 'two half hitches', 10.5, col, 'start', 700))
    o.append(_cs_dim(cx - 62, ry, cx - 62, ey, '', 0, _CS_INK)); o.append(_cs_t(cx - 68, (ry + ey) / 2 + 4, f'{fr8(LEG_EYE_UP)} in', 10.5, _CS_INK, 'end', 600))
    _cs_lines(o, 14, 250, (f'A  screw eye in the SIDE of the leg, {fr8(LEG_EYE_UP)} in above the end: 1/16 in', '    pilot hole 5/8 in deep, a dab of epoxy (it is clear of the foot).', 'Tie the cord on with two half hitches (or a bowline), pull it', 'tight and put a drop of glue on the tail.', 'Do it with the leg STANDING (leaf level on sawhorses, back face', 'down): the eye is then low and easy to reach.', 'The ring sticks out about 1/4 in: keep the knot off the floor.'))
    # ---- 2: up to the ring eye, from underneath, leg 1
    ox = PW; S = 16
    o.append(_cs_t(ox + 14, 24, '2  Through the ring eye (B) and on east (seen from underneath)', 12.5, _CS_INK, 'start', 700))
    X = lambda x: ox + 24 + S * (x - LEG_X[0] + 2); U = lambda u: 205 - S * u
    ex0 = EYES_X[0]; pu = LEG_U[0]; au = pu + LEG_W / 2 + EYE_OUT
    o.append(_cs_l(X(LEG_X[0] - 2), U(0), X(LEG_X[0] + 22), U(0), _CS_INK, 1.8)); o.append(_cs_t(X(LEG_X[0] + 22), U(0) + 14, 'free edge', 10.5, _CS_MUT, 'end', 600))
    o.append(_cs_r(X(LEG_X[0] - 2), U(CORR_U + 1.3), S * 24, S * 2.6, '#B3261E', '#B3261E', .8, '4 3', .07)); o.append(_cs_t(X(LEG_X[0] - 1.6), U(CORR_U + 1.3) - 5, 'corridor', 10.5, _CS_RED, 'start', 600))
    for sg in (-1, 1):
        u0 = pu + sg * BRK_GAP / 2; u1 = u0 + sg * BRK_LEGL
        o.append(_cs_r(X(BRK_SPAN_X[0][0]), U(max(u0, u1)), S * BRK_EAR_W, S * BRK_LEGL, '#D5DADF', '#666', .8))
    o.append(_cs_r(X(LEG_X[0]), U(pu + LEG_W / 2), S * LEG_BAR, S * LEG_W, '#D6B56F', _CS_INK, 1, '4 3', .4)); o.append(_cs_t(X(LEG_X[0] + 8), U(pu - LEG_W / 2) + 15, 'the same leg folded (dashed)', 10.5, _CS_MUT, 'start', 600))
    o.append(_cs_r(X(LEG_X[0] - LEG_T / 2), U(pu + LEG_W / 2), S * LEG_T, S * LEG_W, '#D6B56F', _CS_INK, 1.2)); o.append(f'<circle cx="{X(LEG_X[0]):.1f}" cy="{U(pu):.1f}" r="{S * LEG_PAD_R:.1f}" fill="#151618" fill-opacity=".85"/>')
    o.append(_cs_t(X(LEG_X[0]) - 12, U(pu) + 5, 'leg standing', 10.5, _CS_MUT, 'end', 600))
    o.append(_cs_ring(X(ex0), U(CORR_U), S * .38, '#444', 1.8)); o.append(_cs_num(X(ex0), U(CORR_U) - 26, 'B'))
    fax = LEG_X[0] + LEG_BAR - LEG_EYE_UP
    o.append(_cs_path([(X(LEG_X[0]), U(au)), (X(ex0), U(CORR_U) + 4)], col, 2.4, '', (0,)))
    o.append(_cs_path([(X(fax), U(au)), (X(ex0) + 4, U(CORR_U) + 2)], col, 2.0, '5 3', (0,)))
    o.append(_cs_path([(X(ex0) + 8, U(CORR_U) - 3), (X(LEG_X[0] + 21.7), U(CORR_U) - 3)], col, 2.4, '', ())); o.append(_cs_arrowhead(X(ex0 + 6), U(CORR_U) - 3, 0, col, 6)); o.append(_cs_arrowhead(X(ex0 + 13), U(CORR_U) - 3, 0, col, 6))
    o.append(_cs_t(X(LEG_X[0] + 21.5), U(CORR_U) - 12, 'on east →', 10.5, col, 'end', 700))
    _cs_lines(o, ox + 14, 258, ('Leg standing: the cord goes from the foot (solid line) up to the', 'ring eye and through it. With the leg folded the foot is east of', 'the ring eye (dashed): the cord comes back west to it and turns', 'round it. In both cases it goes through the ring eye and on east.', 'Thread it from the leg side, so the cord never crosses itself.'))
    # ---- 3: which ring eye each cord starts at
    oy = PH
    o.append(_cs_t(14, oy + 24, '3  Which ring eye each cord starts at', 12.5, _CS_INK, 'start', 700))
    SS = (PW - 90) / (CORD_X - LEAF_X0); X = lambda x: 56 + SS * (x - LEAF_X0); y0 = oy + 62
    starts = (0, 2, 4, 4)
    for k, e in enumerate(EYES_X):
        o.append(_cs_l(X(e), y0 + 8, X(e), y0 + 142, '#C8C4B6', 1, '3 3')); o.append(_cs_ring(X(e), y0, 7 if k < 5 else 10, '#444', 1.8, 'none')); o.append(_cs_t(X(e), y0 - 14, fr16(_cs_leaf_x(e)), 10, _CS_INK, 'middle', 700)); o.append(_cs_t(X(e), y0 + 4, str(k + 1), 10, _CS_MUT, 'middle', 700))
    o.append(_cs_t(14, y0 + 4, 'ring eyes', 10, _CS_MUT, 'start', 600)); o.append(_cs_t(14, y0 - 14, 'in from the rear end:', 10, _CS_MUT, 'start', 400))
    for i in range(4):
        yy = y0 + 28 + i * 22; e = EYES_X[starts[i]]
        o.append(_cs_path([(X(e), yy), (X(CORD_X), yy)], _CS_CCOL[i], 4, '', ())); o.append(f'<circle cx="{X(e):.1f}" cy="{yy:.1f}" r="5" fill="{_CS_CCOL[i]}"/>' + _cs_t(14, yy + 4, f'leg {i + 1}', 11, _CS_CCOL[i], 'start', 700))
        o.append(_cs_t(X(CORD_X) + 14, yy + 4, '↩ knob', 10, _CS_CCOL[i], 'start', 700))
    cy = y0 + 28 + 4 * 22 + 8
    o.append(_cs_t(14, cy + 14, 'strands', 10, _CS_MUT, 'start', 600))
    for k, e in enumerate(EYES_X):
        n = (1, 1, 2, 2, 4, 8)[k]; o.append(_cs_r(X(e) - 13, cy, 26, 22, '#fff', '#888', 1)); o.append(_cs_t(X(e), cy + 16, str(n), 12.5, _CS_INK, 'middle', 700))
    _cs_lines(o, 14, cy + 50, ('Leg 1\'s cord goes through ring eyes 1 to 6, leg 2\'s through 3 to 6,', 'and legs 3 and 4 both start at ring eye 5 (they share it) and go', 'through 5 and 6. The big last ring has all eight strands: four', 'going east and the same four coming back west to the knob.'))
    # ---- 4: round the turn-around ring and back to the knob (not to scale: the strands and the ring are drawn big)
    ox = PW
    o.append(_cs_t(ox + 14, oy + 24, '4  Round the turn-around ring (D), back to the knob (E)', 12.5, _CS_INK, 'start', 700))
    yb = oy + 130; rx = ox + 330; kx = rx - 86
    o.append(_cs_t(ox + 14, oy + 44, 'not to scale: strands and ring drawn bigger than life; the grey bar is the east end of the leaf', 10, _CS_MUT, 'start', 400))
    o.append(_cs_r(rx + 52, yb - 70, 4, 140, '#888', '#888', 1)); pass
    for i in range(4):
        yo_ = yb - 40 + i * 6; yr_ = yb + 22 + i * 6
        o.append(_cs_path([(ox + 20, yo_), (rx, yo_)], _CS_CCOL[i], 2.6, '', ()))
        o.append(f'<path d="M{rx:.1f} {yo_:.1f} C{rx + 40:.1f} {yo_:.1f} {rx + 40:.1f} {yr_:.1f} {rx:.1f} {yr_:.1f}" fill="none" stroke="{_CS_CCOL[i]}" stroke-width="2.6"/>')
        o.append(_cs_path([(rx, yr_), (kx + 14, yr_)], _CS_CCOL[i], 2.6, '', (0,)))
    o.append(_cs_arrowhead(ox + 70, yb - 40 + 9, 0, '#333', 7)); o.append(_cs_arrowhead(ox + 140, yb - 40 + 9, 0, '#333', 7))
    o.append(_cs_t(ox + 22, yb - 52, 'four cords going east', 10.5, _CS_INK, 'start', 600)); o.append(_cs_t(ox + 20, yb + 36, 'and back west', 10.5, _CS_INK, 'start', 600))
    o.append(_cs_ring(rx, yb - 3, 44, '#222', 2.6, 'none')); o.append(_cs_num(rx + 4, yb - 62, 'D')); o.append(_cs_t(rx - 14, yb - 58, 'turn-around ring', 10.5, _CS_INK, 'end', 700))
    o.append(f'<circle cx="{kx:.1f}" cy="{yb + 34:.1f}" r="22" fill="#A8794A" stroke="#5A3A00" stroke-width="1.4"/>'); o.append(_cs_num(kx, yb + 76, 'E')); o.append(_cs_t(kx - 14, yb + 98, 'knob, a wood bead', 10.5, _CS_INK, 'middle', 700))
    o.append(_cs_dim(kx, yb + 66, rx, yb + 66, '', 0, _CS_INK)); o.append(_cs_t((kx + rx) / 2 + 14, yb + 84, f'{fr8(CORD_X - CORD_J0)} in', 10.5, _CS_INK, 'middle', 700))
    _cs_lines(o, ox + 14, oy + 258, ('Feed the four free ends through the turn-around ring (all four', 'cords through the same ring), then back west to the knob:', f'the knob sits {fr8(CORD_X - CORD_J0)} in west of the ring when the cords are just taut.', 'Tying them to the knob is the next figure.'))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_cord_knob():
    """cord figure 4: the knob, the pull cord, the cleat, the tail eye and the stopper knot, at rest (bed) and pulled (day), and how the knob is tied"""
    W, H = 940, 590; S = 20; OX = 70; x0 = 27.5
    X = lambda x: OX + S * (x - LEAF_X0 - x0)
    o = [_cs_svg(W, H, 'The knob, the pull cord, the cam cleat, the tail eye and the stopper knot, at rest and pulled, and how the knob is tied')]
    o.append(_cs_t(30, 22, 'The knob and the pull cord (seen from underneath, the east part of the leaf; positions in from the leaf\'s rear end)', 13, _CS_INK, 'start', 700))
    def strip(y, pulled):
        j = CORD_J1 if pulled else CORD_J0; kn = CORD_TAIL_X - .55 - (CORD_PULL if pulled else 0)
        o.append(_cs_r(X(LEAF_X0 + x0), y - 34, S * (LEAF_X1 - LEAF_X0 - x0), 68, _CS_PLY, _CS_INK, 1.2)); o.append(_cs_t(X(LEAF_X0 + x0) + 6, y + 28, 'free edge below', 10, _CS_MUT, 'start', 500))
        for k in (2, 3, 4):
            o.append(_cs_ring(X(EYES_X[k]), y, 5, '#444', 1.6)); o.append(_cs_t(X(EYES_X[k]), y + 20, fr16(_cs_leaf_x(EYES_X[k])), 9.5, _CS_MUT, 'middle', 600))
        o.append(_cs_ring(X(CORD_X), y, 9, '#222', 2.0)); o.append(_cs_t(X(CORD_X), y + 28, fr16(_cs_leaf_x(CORD_X)), 9.5, _CS_MUT, 'middle', 600))
        for i in range(4):
            o.append(_cs_path([(X(EYES_X[4]), y - 12 + i * 3), (X(CORD_X), y - 12 + i * 3)], _CS_CCOL[i], 1.8, '', ()))
            o.append(_cs_path([(X(CORD_X), y + 3 + i * 3), (X(j), y + 3 + i * 3)], _CS_CCOL[i], 1.8, '', ()))
        o.append(_cs_path([(X(j), y + 8), (X(CCL_X), y + 8), (X(CORD_TAIL_X), y + 8), (X(kn) if False else X(kn), y + 8)], '#333', 2.4, '', ()))
        o.append(_cs_r(X(CCL_X - 1.2), y - 2, S * 2.4, 22, '#9AA1A8', '#333', 1.2)); o.append(_cs_ring(X(CORD_TAIL_X), y + 8, 5, '#444', 1.6))
        o.append(f'<circle cx="{X(kn):.1f}" cy="{y + 8:.1f}" r="5" fill="#333"/>')
        o.append(f'<circle cx="{X(j):.1f}" cy="{y + 3:.1f}" r="{S * .75:.1f}" fill="#A8794A" stroke="#5A3A00" stroke-width="1.4"/>')
        return j, kn
    ya, yb = 110, 270
    j0, k0 = strip(ya, False); j1, k1 = strip(yb, True)
    o.append(_cs_t(30, ya - 46, 'A. Bed (leaf level, legs down): the cords are just taut and the knob is at rest', 12, _CS_INK, 'start', 700)); o.append(_cs_t(30, yb - 46, 'B. Day (knob pulled west about 14 in, the cord pressed into the cleat, legs folded)', 12, _CS_INK, 'start', 700))
    # callouts, rest
    L = lambda x1, y1, x2, y2: o.append(_cs_l(x1, y1, x2, y2, '#555', .8))
    o.append(_cs_t(X(CORD_J0), ya + 52, 'knob (at rest)', 10.5, _CS_INK, 'middle', 700)); L(X(CORD_J0), ya + 17, X(CORD_J0), ya + 40)
    o.append(_cs_t(X(CCL_X), ya - 38, 'cam cleat', 10.5, _CS_INK, 'middle', 700)); o.append(_cs_t(X(CCL_X), ya - 38 - 12, 'open', 10, _CS_MUT, 'middle', 500)); L(X(CCL_X), ya - 34, X(CCL_X), ya - 3)
    o.append(_cs_t(X(CORD_TAIL_X), ya + 52, 'tail eye', 10.5, _CS_INK, 'middle', 700)); o.append(_cs_t(X(CORD_TAIL_X), ya + 64, 'stopper knot just west of it, against it', 10, _CS_MUT, 'middle', 500))
    o.append(_cs_t(X(CORD_X), ya - 38, 'turn-around ring', 10.5, _CS_INK, 'end', 700))
    o.append(_cs_t(X(EYES_X[4]) + 6, ya - 20, 'four cords out and back', 10, _CS_MUT, 'start', 500))
    # callouts, pulled
    o.append(_cs_t(X(CORD_J1), yb - 38, 'knob pulled to ' + fr16(_cs_leaf_x(CORD_J1)), 10.5, _CS_INK, 'middle', 700)); L(X(CORD_J1), yb - 34, X(CORD_J1), yb - 16)
    o.append(_cs_t(X(CCL_X) - 10, yb + 52, 'cam cleat: pressed in, it grips the pull cord', 10.5, _CS_INK, 'end', 700)); o.append(_cs_t(X(CCL_X) - 10, yb + 64, f'(the knob stops {fr8(CCL_X + 0 - CORD_J1 if False else CORD_J1 - CCL_X)} in from it)', 10, _CS_MUT, 'end', 500))
    o.append(_cs_t(X(k1) + 4, yb + 52, 'the stopper knot has travelled', 10.5, _CS_INK, 'start', 700)); o.append(_cs_t(X(k1) + 4, yb + 64, f'{CORD_PULL} in west with the cord', 10, _CS_MUT, 'start', 500))
    # the knob: how it is tied
    cx, cy = 175, 470; R = 40
    o.append(_cs_t(30, 372, 'How the knob is tied', 13, _CS_INK, 'start', 700))
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#A8794A" stroke="#5A3A00" stroke-width="2"/><rect x="{cx - R}" y="{cy - 6}" width="{2 * R}" height="12" fill="#2B1B07" opacity=".85"/>')
    for i in range(4): o.append(_cs_path([(cx + R + 90, cy - 14 + i * 9), (cx + 4, cy - 12 + i * 8)], _CS_CCOL[i], 2.2, '', ()))
    o.append(_cs_t(cx + R + 6, cy - 26, 'the four cords from', 10.5, _CS_INK, 'start', 600)); o.append(_cs_t(cx + R + 6, cy - 14 - 26 + 40 + 36, 'the turn-around ring', 10.5, _CS_INK, 'start', 600))
    o.append(f'<ellipse cx="{cx - R - 16}" cy="{cy}" rx="15" ry="11" fill="#6B675C" stroke="#333" stroke-width="1.6"/>')
    o.append(_cs_path([(cx - R - 30, cy), (cx - R - 105, cy)], '#333', 3.0, '', ())); o.append(_cs_arrowhead(cx - R - 80, cy, _mcs.pi, '#333', 7))
    o.append(_cs_t(cx - R - 36, cy - 20, 'one knot', 10.5, _CS_INK, 'middle', 700)); o.append(_cs_t(14, cy + 24, 'pull cord, on west', 10.5, _CS_INK, 'start', 700)); o.append(_cs_t(14, cy + 37, 'to the cleat', 10.5, _CS_INK, 'start', 700))
    o.append(_cs_t(cx, cy + R + 18, 'wood bead about 1 1/2 in, hole 3/8 in', 10.5, _CS_INK, 'middle', 700))
    _cs_lines(o, 520, 392, ('1. Thread the four free cord ends through the bead from the east side,', '    and the pull cord\'s end too (five strands in a 3/8 in hole).', '2. With the leaf level on sawhorses and the legs STANDING, put the', f'    bead {fr8(CORD_X - CORD_J0)} in west of the turn-around ring and pull each of the', '    four cords just taut (no slack, the legs not lifted off the floor).', '3. Clip each cord where it leaves the bead\'s west face, then tie all', '    five ends in ONE double overhand knot tight against the bead.', '4. Run the pull cord west through the cleat and the tail eye and tie', '    a figure-eight stopper knot just west of the tail eye. Cut the', f'    pull cord about {_cs_ftin(CORD_PULL_CUT)} long: it must keep 14 in of cord beyond the', '    tail eye when the knob is pulled.'), 11, 15.5)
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
        o.append(_cs_r(X(hc - HINGE_L / 2), Y(HS_Y0), S * HINGE_L, S * HS_W, _CS_HIF, _CS_HI, 2.2)); o.append(_cs_t(X(hc), Y(26) + 18, f'hinge {k + 1}', 11.5, _CS_INK, 'middle', 700)); o.append(_cs_t(X(hc), Y(26) + 32, fr16(hc - COUCH_X0), 10.5, _CS_MUT, 'middle', 400))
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
    o.append(_cs_t(40, 424, 'The back legs are screwed to the wall (S1 and S2) and the east post stands in its floor socket; nothing is screwed to the gear box or the closet.', 12, _CS_INK, 'start', 400))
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
        _cs_scene(f, 'floor'); _cs_scene(f, 'closet'); _cs_scene(f, 'box'); _cs_scene(f, 'gear'); _cs_scene(f, 'socket')
        if k == 0:
            for n in base + ('lid', 'leaf'): _cs_scene(f, n, 'g' if n == 'leaf' else 'n')
            _cs_scene(f, 'backboard'); _cs_scene(f, 'legs', 'h')
            for bx in BLK_X:
                for z in BLK_SCREW_Z: f.line((bx - .5, 0, z), (bx + .5, 0, z), _CS_RED, 3)
            f.label(BLK_X[1], .75, BLK_SCREW_Z[1], '4 screws in each back leg|(into S1 and S2): out first', dx=40, dy=-96, col=_CS_RED)
            f.note(14, PH - 14, 'orange: the three back legs (RB20), centered ' + ', '.join(fr16(x - COUCH_X0) for x in BLK_X[:-1]) + ' and ' + fr16(BLK_X[-1] - COUCH_X0) + ' in from the west end', 11.5, _CS_RED, 'start', 700)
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
    o.append(_cs_t(30, H - 30, 'To put it back, do it in the reverse order: the base lowered with the east post\'s foot in the floor socket, the lid on its ledges, the leaf hung on its hinges', 12, _CS_INK, 'start', 400)); o.append(_cs_t(30, H - 14, 'and the two rods pushed in, the cushions on; and the back legs screwed to the wall again.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- the page: the steps, in building order
def _cs_steps():
    I = lambda v: fr16(v)
    return [
        ("Cut the wood", _cs_f_cut(), [
            "Mark each piece with its tag (RB1, RB3 and so on, see diagram C6) as you cut. Allow about 1/8 in for each saw cut.",
            "<b>Plywood:</b> from the 3/4 in birch sheet cut the deck blank, 69 x 24 1/2 in, and the leaf, 68 3/4 x 19 1/2 in. Cut along the 8 ft edge.",
            "<b>2x4 (1 1/2 x 3 1/2 in actual; straight, dry):</b> board 1: RB1 back rail (69 in) and one RB4 (21 1/2 in). Board 2: RB3 front rail (69 in) and one RB4. Board 3: two RB4.",
            "<b>1x2:</b> hardwood board 1: RB15 hinge strip (69 in). Hardwood board 2: four RB17 lid ledges, two 23 1/4 in and two 18 1/2 in. Pine: four RB13 leaf legs, 18 5/8 in each (about 21 in left over).",
            "<b>2x2:</b> three RB5 posts and three RB20 back legs, 15 1/4 in each.",
            "<b>Check:</b> every piece square and to length."]),
        ("Build the ladder: back rail, end rails, cross rails and front rail", _cs_f_ladder(), [
            "On a flat bench stand the back rail (RB1) on edge. Glue and screw a 21 1/2 in end rail (RB4) to each end, flush with the ends (0 to 1 1/2 and 67 1/2 to 69 in from the west end), and the two cross rails with their west faces 21 and 41 in from the west end (they run 21 to 22 1/2 and 41 to 42 1/2 in). Put glue on the end grain and drive two #8 x 3 in screws through the back rail into each (pilot holes, or use pocket screws).",
            "Glue and screw the front rail (RB3, 69 in) across the other ends the same way. Keep all tops flush. Its front face ends up 24 1/2 in from the back rail's back face, 1 1/2 in short of the deck's front edge, which leaves room for the hinges.",
            "<b>Check:</b> both diagonals equal. If not, rack it square before the glue sets."]),
        ("Fit the posts, the back legs and their feet", _cs_f_posts(), [
            "Drill a 7/16 in hole in the bottom end of each post (match the T-nut barrel), tap in a 3/8-16 T-nut and screw in a 3/8-16 heavy-duty leveling foot (base about 1 3/8 in). The foot adds about 1 in; post and foot together reach the floor from the rails' underside, 16 1/4 in up.",
            "<b>Posts:</b> first under the west end of the front rail (0 to 1 1/2 in from the west end); second 36 1/2 to 38 in from the west end; third at the east end, 66 3/4 to 68 1/4 in from the west end. Each stands directly under the rail, flush with its front and back faces (23 to 24 1/2 in from the back edge). Glue each to the rail's bottom edge and fix it with two #8 x 2 1/2 in fine thread pocket-hole screws: a pocket-hole jig set for 1 1/2 in stock drills each pocket in the post's back face at about 15 degrees, so the screw runs up through the post into the rail's bottom edge (a 1 1/4 in screw would barely reach the rail; my suggestion). Posts are permanent: only the feet turn.",
            f"<b>Back legs (RB20):</b> same T-nut and foot. Glue each under the back rail, flush with its back face and against the wall, and fix it with two #8 x 2 1/2 in pocket-hole screws, angled up from its aisle face the same way. Centers at {BLK_X[0]-COUCH_X0:g}, {BLK_X[1]-COUCH_X0:g} and {BLK_X[2]-COUCH_X0:g} in from the west end of the back rail. The one at {BLK_X[1]-COUCH_X0:g} in is optional: fit it if the frame feels springy. They lift out with the base; step 7 screws them to the wall.",
            "Stand the frame on its feet and turn them until all rail tops are level."]),
        ("Cut the deck: lid opening, lid ledges and hinge strip", _cs_f_deck(), [
            "Cut the opening out of the middle of the 69 x 24 1/2 in deck blank (the plan draws four pieces; one blank gives the same). The piece that falls out is the lid.",
            "There is no hand slot in the deck: the handholds go under your own rear backboard (not drawn). The lid opening is the other handhold.",
            f"<b>Lid opening:</b> {fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)} in. On the blank: from the west end {fr16(LID_X0 - COUCH_X0)} to {fr16(LID_X1 - COUCH_X0)} in (leaves {fr16(C0 - LID_X1)} in at the east end); from the back edge {fr16(LID_Y0)} to {fr16(LID_Y1)} in (leaves {fr16(HS_Y0 - LID_Y1)} in at the front edge). Drill a hole in each corner and cut the sides with a jigsaw or a plunge cut.",
            "<b>Lid ledges (RB17):</b> 3/4 x 1 1/2 in; the loose lid rests on them, their tops at the plywood's underside. The <b>back (23 1/4 in) and east (18 1/2 in)</b> ledges stand on edge against the rails' faces, 3/4 in into the opening: glue and screw them into the rail with #8 x 1 1/2 in screws every 6 in from the opening side (pilot holes), tops flush with the rails, before the deck goes on. The <b>front (23 1/4 in) and west (18 1/2 in)</b> ledges lie flat under the plywood, centered on the opening's edges (3/4 in under, 3/4 in into the opening): #8 x 1 1/4 in screws every 6 in, up from below (pilot holes).",
            f"<b>Hinge strip (RB15):</b> glue it to the plywood's front edge, flush top, bottom and both ends, and clamp. Wipe squeeze-out off the underside. Drive 10 #8 x 2 1/2 in screws (HW33) straight back through its front face into the plywood edge, 3/8 in up from the underside, at {_hs_pos} in from the rear end, between the hinge halves (1/8 in pilot hole in the plywood, 5/32 in clearance hole in the strip, countersunk; my suggestion). The deck is now 69 x 26 in."]),
        ("Glue and screw the deck to the frame (permanent)", _cs_f_deckon(), [
            "Glue the top edges of every rail, lay the deck on with its back edge flush with the back rail's back face, and clamp. Drive #8 x 1 1/4 in screws down into the rails every 8 in (pilot holes, countersunk), clear of the ledges.",
            "The strip overhangs the front rail by 1 1/2 in: that is where the hinges go. Keep glue off its underside.",
            "This joint is permanent: the deck, rails, posts and back legs are now one piece. Only that piece lifts out of the van, after the leaf and the lid.",
            "<b>Check:</b> the deck sits flat on every rail and the frame is square. Let the glue set a day before moving the base."]),
        ("Make and fit the backboard (half moon)", _cs_f_back(), [
            "<b>Cut it:</b> a half disc from 3/4 in plywood, 26 in wide and 13 in high. Pin a 13 in string at the middle of a 26 in edge of the plywood, mark the arc with a pencil on the string, and cut on the line with a jigsaw. Sand and seal the edges.",
            f"<b>Glue it on:</b> when the deck glue has set, glue the backboard flat edge down at the deck's west end ({fr8(BB_X0 - COUCH_X0)} to {fr8(BB_X1 - COUCH_X0)} in from the west end, over the west end rail), its rear face flush with the deck's end. Clamp or weight it until the glue sets.",
            f"<b>Add the plates:</b> screw two flat mending plates (1 1/2 x 6 in) to its rear face at {BB_PLATE_Y[0]:g} and {BB_PLATE_Y[1]:g} in from the back edge, each from 3 in below the deck's top to 3 in above it: two #8 x 5/8 in screws into the backboard and two into the end rail's face below (pilot holes).",
            f"Its top is {fr8(BB_Z1)} in up, {fr8(BB_ABOVE)} in over the seat cushion. Size and fixing: my suggestion. Cut your handholds under it.",
            "<b>Check:</b> the backboard stands square to the deck and does not move when you push it."]),
        ("Set it in the van, fix the floor socket and screw the back legs to the wall", _cs_f_dry(), [
            "Needs the gear box in the van (diagram C5 part 8, drawing 6: the floor socket is a 3 x 3 in block of 3/4 in hardwood with a 1 1/2 in hole through its middle and four 3/16 in countersunk screw holes 1 1/8 in from the center each way, made on the bench).",
            "Lower the base: back legs on the floor against the wall, posts on the floor. Slide the socket under the east post's foot so the foot stands in the hole and the block's east edge touches the closet's west face. Mark the four screw holes on the floor and lift the base off.",
            "<b>Fix the socket:</b> four #10 x 2 in screws into the floor's ribs (find them first; on bare steel use self-drilling screws with a little sealant). Lower the base again with the foot in the hole, and turn the feet until the rail tops are level; keep the post's bottom at least 1/8 in above the block.",
            "<b>Screw the back legs to the wall:</b> with the base lowered and level, through each back leg and the 3/8 in planks drive two #8 x 3 in screws into S1 (3 up) and two into S2 (12 up), 1/2 in either side of the leg's middle, in pilot holes, heads below the leg's face: 12 screws (8 without the middle leg). The furring rails are glued to the steel only at a few dots: tighten until the leg is snug, no further.",
            "<b>Check:</b> the base sits flat on the legs and posts and cannot be moved by hand; the lid opening is over the gear box's plate; the deck is 2 3/4 in over the tallest unit and touches nothing of the box."]),
        ("Make the gear lid", _cs_f_lid(), [
            "Cut the lid blank 1/8 in smaller on every edge (1/8 in clearance all round). Ease the edges and finish it like the deck.",
            "<b>Finger slot</b> (my size and place): a 1 1/2 x 5 in through-slot with rounded ends (drill a 1 1/2 in hole at each end and join them with a jigsaw), centered across the lid (" + fr16(FSLOT_X0 - LID_X0) + " to " + fr16(FSLOT_X1 - LID_X0) + " in from the lid's west edge), its front edge 1 5/8 in behind the lid's front edge (" + fr16(FSLOT_Y0 - LID_Y0) + " to " + fr16(FSLOT_Y1 - LID_Y0) + " in from the lid's back edge). That leaves 1 in of the lid's underside in front of the slot for your fingertips. Round the slot's top edge with a 1/4 in roundover.",
            "<b>Check:</b> the lid lies flat on the four ledges, flush with the deck, and does not rock; it lifts straight out by the slot."]),
        ("Make the leaf: vent, hinge and leg positions", _cs_f_leaf(), [
            "The leaf is a plain 3/4 in plywood slab, 19 1/2 x 68 3/4 in, with no leg slots. Mark the four leg pins on its back face (the face toward the couch): " + ", ".join(fr16(LEG_X[i] - LEAF_X0) for i in range(4)) + f" in from the rear end; legs 1 and 3 {fr8(LEG_U[0])} in up from the free edge, legs 2 and 4 {fr8(LEG_U[1])} in up.",
            f"<b>Vent (RB18):</b> a {fr16(VENT_W)} x {fr16(VENT_H)} in opening for the louvered grille, {fr16(VENT_X0 - LEAF_X0)} to {fr16(VENT_X1 - LEAF_X0)} in from the leaf's rear end, {fr8(VENT_DROP)} to {fr8(VENT_DROP + VENT_H)} in down from the hinge edge. That leaves {fr8(VENT_DROP)} in of solid plywood at the hinges and {fr8(VENT_Z0 - .25 - LEG_U[1] - LEG_W / 2)} in clear of legs 2 and 4. Drill a 1/2 in hole in each corner and join them with a jigsaw.",
            "Band the edges, including the vent opening (iron-on birch; my suggestion), sand, and finish like the deck. The grille has no screw holes: lay a bead of polyurethane construction adhesive (or 2-part epoxy) on the back face round the opening, press the grille's flange on from the back and tape it until the adhesive cures (my suggestion), so nothing is proud on the sleeping surface. Check that its body is no deeper than the 3/4 in plywood, or it would poke through the sleeping face.",
            "Mark the five hinge positions on the top edge: 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end."]),
        ("Make the four leg brackets (two pieces of angle each)", [_cs_f_brk_cut(), _cs_f_brk_drill()], [
            f"<b>Buy</b> {BRK_STOCK_FT} ft of 1 x 1 x 1/8 in angle: aluminum from a hardware store, or stainless from an online metals seller (the same size either way). The eight pieces need only 12 in, so the rest is spare. Bolts: eight 1/4-20 x 2 1/4 in stainless with nyloc nuts (HW14). Screws: sixteen pan head #6 x 1/2 in stainless (HW28). Both are in the shopping list.",
            f"<b>Cut and trim:</b> mark eight pieces {fr16(BRK_EAR_W)} in long with a square and saw just outside each line. Clamp each piece in a vise and trim its upright from 1 in to {fr16(BRK_EAR_H)} in tall (a line {fr16(BRK_EAR_H)} in up from the foot's underside); file the cut smooth and ease the sharp corners, which would scratch the leg.",
            f"<b>Pin and stop holes:</b> two 1/4 in holes in each upright, {fr16(BRK_PIN_END)} in from each end ({fr16(BRK_STOP_OFF)} in apart), centered {fr16(LEG_PIN_DROP)} in up from the foot's underside. They are the same on all eight pieces, so any piece goes on either side of a leg. Lay the piece on its upright with the foot pointing up on a scrap board under a drill press, clamp it, center punch, drill 1/8 in and then 1/4 in. Aluminum: a sharp bit and a drop of oil. Stainless: a cobalt bit, slow speed and cutting oil. Deburr both sides of every hole.",
            f"<b>Foot holes:</b> two {BRK_FOOT_HOLE} in holes in each foot, {fr16(BRK_SCREW_X[0])} in from each end and {fr16(BRK_EAR_T + BRK_SCREW_OUT)} in from the heel edge (in the middle of the foot beyond the upright).",
            "<b>Check:</b> the eight pieces are identical. Lay one on another with the ends flush: the holes line up. A 1 1/2 in wide pine leg fits between two uprights held 1 9/16 in apart with a little play. These brackets are my suggestion: nothing is tested, so build one first."]),
        ("Fit the legs and their brackets", [_cs_f_brk_fit(), _cs_f_leg()], [
            f"<b>Leg:</b> 1x2 pine, 3/4 x 1 1/2 in, {fr16(LEG_CUT)} in long, rounded top end, 1/4 in pin hole {fr16(LEG_PIN_END)} in from it ({fr16(LEG_BAR)} in of wood below the pin). Choose straight, knot-free pieces (buy a spare) and seal every face.",
            f"<b>Foot</b> (my sizes; check against the real parts): a ready-made leveling foot with a wood-screw stem (about 1/4 in across, 1 in long) and a base 3/4 in across or smaller (wider pokes into the leaf when the leg folds). Drill a pilot hole centered in the leg's bottom end, 1 in deep, to suit the thread (about 3/16 in; test in scrap). Put epoxy on the thread and screw the foot in straight until its shoulder meets the end. About {fr16(LEG_FOOT)} in should stick out: set it once with the leaf level. Never drag the leg sideways by its foot.",
            f"<b>Screw eye:</b> in the SIDE of the leg, not the end (an eye in the end grain would hit the floor before the foot does): mark the narrow face that looks toward the cord corridor (legs 1 and 3: the hinge side; legs 2 and 4: the free-edge side), {fr8(LEG_EYE_UP)} in up from the end of the wood and centered on the face. Drill a 1/16 in pilot hole 5/8 in deep straight into the leg, put a dab of epoxy on the thread and turn in a small screw eye; line its ring up with the leg's length. It sits well clear of the foot's hole (1 in deep).",
            f"<b>Brackets (RB21):</b> at each pin mark put two pieces on the leaf's back face, feet pointing outward, the leg between them with a sheet of paper on each side (so the uprights end up {fr16(BRK_GAP)} in apart) and the pieces' ends flush; the leg lies flat along the free edge (legs 1, 2 and 3 toward the closet, leg 4 toward the rear doors), its pin hole over the hole nearer the fold side. Each bracket reaches 1/2 in toward the fold from the pin mark and 1 in away from it. Clamp both feet, mark the four foot holes on the plywood, take it apart, drill {BRK_SCREW_PILOT} in pilot holes 3/8 in deep (tape on the bit as a stop) and screw both feet down with pan head #6 x 1/2 in screws (4 a bracket, 16 in all; 3/8 in into the plywood, nothing comes through to the sleeping face).",
            f"<b>Pin:</b> a 1/4-20 x 2 1/4 in stainless bolt through both uprights and the leg ({fr16(LEG_PIN_DROP)} in under the leaf), nyloc nut turned until it just grips and then backed off so the leg falls from flat by its own weight. <b>Stop:</b> a second bolt {fr16(BRK_STOP_OFF)} in from the pin, on the side away from the fold: the leg lands on it at 90 degrees. The two pieces take up {fr16(BRK_SPAN_U)} in across the leaf, so {fr16(LEG_U[1] - LEG_U[0] - BRK_SPAN_U)} in is left between the feet of the two rows for the cord.",
            "<b>Check:</b> each leg swings freely from flat to upright and stops at exactly 90 degrees (prop the leaf level on the bench). Folded legs in a row never touch (rows 4 1/2 in apart). A folded leg and bracket stand about 7/8 in off the leaf, leaving about 3/4 in to the front posts."]),
        ("Run the cord, the knob and the cam cleat", [_cs_f_cord_route(), _cs_f_cord_path1(), _cs_f_cord_leg(), _cs_f_cord_steps(), _cs_f_cord_knob(), _cs_f_cord()], [
            "<b>Set up:</b> rest the leaf level on two sawhorses, back face down and about 24 in high, so the four legs hang straight down (STANDING) with their feet free. Every position below is in from the leaf's rear end. Stations are lettered A to H on the first drawing so they are not mixed up with the legs' numbers. The second drawing follows leg 1's cord alone from A to E; the other cords are the same with a different first ring eye. Do this with the legs standing: that is how the cords are cut and tied.",
            f"<b>Eyes (HW29):</b> seven small ring eyes along the corridor, {fr8(CORR_U)} in up from the free edge, at " + ", ".join(fr16(_cs_leaf_x(e)) for e in EYES_X[:-1]) + f" in (B and C and the guides), the big one (about 5/8 in, eight strands pass through it) at {fr16(_cs_leaf_x(CORD_X))} in (D, the turn-around ring), and the little one for the pull cord's tail at {fr16(_cs_leaf_x(CORD_TAIL_X))} in (G). Start each with a 1/16 in pilot hole. Eyes with a smooth, closed ring (or tiny pulleys) let a 6 oz leg pull the cord back through them. Four more screw eyes go in the legs' ends (A, step 11).",
            "<b>Cut the cords (HW32):</b> 1/8 in low-stretch cord, one for each leg and the pull cord: " + ", ".join(f"leg {k + 1} {_cs_ftin(CORD_CUT[k])}" for k in range(4)) + f", pull cord {_cs_ftin(CORD_PULL_CUT)}, about {_cs_ftin(sum(CORD_CUT) + CORD_PULL_CUT)} in all. Each includes 12 in for the knots and a little to adjust; melt or tape the ends so they do not fray. These lengths come from the plan's numbers (my estimate).",
            "<b>1 Tie on (A):</b> tie each cord to its leg's screw eye with two half hitches (or a bowline), pull tight and put a drop of glue on the tail. Keep the knot clear of the foot's pad.",
            "<b>2 Ring eye (B):</b> from the leg, run the cord up to its ring eye and through it, then east along the corridor. Legs 1 and 2 use the first and the third eye, legs 3 and 4 share the fifth. Thread from the leg side so the cord never crosses itself. The picture shows the same cord with the leg standing (solid) and folded (dashed): in both it goes through the same eye.",
            "<b>3 Guides (C) and the big ring (D):</b> leg 1's cord goes through eyes 1 to 6, leg 2's through eyes 3 to 6, legs 3 and 4 through eyes 5 and 6 (the strand counts are on the drawing). Take each cord through the big ring and back west beside itself: the ring then holds four strands going east and the same four coming back. Thread one leg at a time, leg 1 first, and leave each cord's far end loose until the knob.",
            f"<b>4 The knob (E, HW31):</b> a wood bead about 1 1/2 in with a 3/8 in hole. Put it {fr8(CORD_X - CORD_J0)} in west of the big ring and feed the four returning cords through it from the east side, with the pull cord's end. Pull each cord just taut with the legs hanging straight down (no slack, but the legs not tipped toward folding), then tie all five ends in one double overhand knot against the bead's west face.",
            f"<b>5 Cam cleat (F, HW30):</b> screw it at {fr16(_cs_leaf_x(CCL_X))} in, {fr8(CORR_U)} in up from the free edge (two #6 x 1/2 in screws), with its jaws opening toward the knob. Run the pull cord west through it and through the tail eye (G, {fr16(_cs_leaf_x(CORD_TAIL_X))} in), and tie a figure-eight stopper knot (H) just west of the tail eye. When you pull the knob {CORD_PULL} in the knot travels {CORD_PULL} in west with the cord; the tail eye keeps the loose end up under the leaf.",
            "<b>Try ONE leg first</b> (untested; the friction and the pull are my estimates): one bracket, leg and cord on a scrap of plywood, held level; let go of the cord. If the leg will not drop, cut the friction: smoother eyes or tiny pulleys, a slipperier cord, fewer bends. The pull should be about 7 lb at the end of the fold (rough figure), about 28 lb on the cleat for all four legs; if it is much more, move the leg's eye closer to its pin. Then make all four.",
            f"<b>Check,</b> leaf level on the sawhorses: with the legs standing the cords are just taut and the knob rests {fr8(CORD_X - CORD_J0)} in from the big ring. Pull the knob about {CORD_PULL} in west (up to {CORD_PULL + .5:g} in if a leg is a few degrees short of flat: the folded legs need about 14 1/2 in of cord, and the cleat has room for it) and press the pull cord into the cleat: all four legs lie flat (1, 2 and 3 toward the closet, 4 toward the rear doors). Lift the cord out of the cleat: all four drop to upright and stop at 90 degrees, the knob running back east. The last drawing is what you should see from underneath, folded and standing."]),
        ("Fit the hinges", _cs_f_hinges(), [
            "Turn the base upside down. Mark the five hinge centers on the underside of the hinge strip: 5 1/8, 19 7/8, 34 5/8, 49 3/8 and 63 7/8 in from the west end of the strip (the leaf starts 1/8 in in). Set each hinge half with the knuckles at the strip's front edge, drill pilot holes and screw it up into the strip with four #8 x 5/8 in screws.",
            "Screw the other half of each hinge to the leaf's inner face at its top edge, knuckles lined up.",
            "<b>Check:</b> with the rods in (next step) the leaf swings freely through 90 degrees and hangs straight, 1/4 in off the floor."]),
        ("Hang the leaf and fit the rods", _cs_f_hang(), [
            f"Hang the leaf on the five hinges and line up the knuckles. <b>Long rod</b> (HW13: 1/4 in stainless, about {fr8(ROD_W_L)} in, {fr8(ROD_HANDLE)} in handle bend toward the aisle): push it in from the rear-door end through hinges 1, 2 and 3 until its inner end is 1/2 in past hinge 3 ({fr8(ROD_W_X1 - COUCH_X0)} in from the west end). <b>Short rod</b> (about {fr8(ROD_E_L)} in): push it in from the closet end, along the front of the closet, through hinges 5 and 4 until its inner end is 1/2 in past hinge 4 ({fr8(ROD_E_X0 - COUCH_X0)} in from the west end). Rod sizes: my suggestion.",
            "Clamp a stainless set-screw shaft collar (HW36) on each rod's inner end, against the last knuckle: the collar stops the rod sliding out and the handle bend stops it going further in. If a rod binds, a hinge is out of line.",
            "Swing the leaf up level with the deck and lift the cord out of the cam cleat: the four legs drop to upright. Set each foot once so the leaf is level and the bed does not rock. Pull the knob and cleat it to fold the legs, then lower the leaf (the cord needs a few tries to run freely).",
            "<b>Check:</b> the leaf hangs straight and swings up and down on the rods."]),
        ("Fit the leaf catches", _cs_f_catch(), [
            "The leaf hangs about 1 3/4 in in front of the posts, so a turn button on a post cannot reach round it. Two magnetic catches hold the leaf's lower end against the posts while you drive (my suggestion).",
            "<b>Blocks:</b> cut four pieces of 1x2 hardwood, 2 in long, and glue them in pairs face to face: two blocks 1 1/2 x 1 1/2 x 2 in. In the middle of one 1 1/2 x 2 in face of each, drill a 1 in recess, 1/4 in deep, and epoxy in a 1 in pot magnet (about 40 lb pull), flush.",
            "<b>Fit the blocks:</b> glue and screw each block to the front face of a post with two #8 x 1 1/4 in screws, magnet outward, its center 12 in up (11 to 13 in): on the west post (0 to 1 1/2 in from the west end) and the east post (66 3/4 to 68 1/4 in). At that height they clear the leg brackets (7 to 9 1/2 in up).",
            "<b>Plates:</b> cut a zinc mending plate into two 1 1/2 in squares (zinc steel is magnetic; 304 stainless is not). With the leaf hanging, screw each to the leaf's back face with two #6 x 1/2 in screws, directly in front of a magnet: 12 in above the floor (8 1/4 in down from the hinge edge) and 3/4 and 67 1/2 in from the west end of the base.",
            "<b>Check:</b> push the leaf's lower edge toward the posts: both magnets catch with a click (the plates stop about 3/16 in short of the blocks until the magnets pull them in). Pull the edge toward you to release it. If it rattles over bumps, add a third catch on the middle post or use stronger magnets."]),
        ("Set it in place and test it", _cs_f_test(), [
            "With the base screwed to the wall (step 7), set the lid on its ledges and hang the leaf. Check that the deck is level along its length.",
            "<b>Front edge test,</b> before the cushions: put a person on the front edge over the gear box (the front rail spans about 28 3/4 in there; the longest span is about 35 in, between the first and second posts). Expect no more than about 1/16 in of give (rough figure). If it springs more, glue a second 2x4 rail under the deck beside the front rail.",
            "The three back legs' wall screws and the floor socket's four screws (step 7) hold the base to the van. If it creaks or shifts, check those 12 screws and the socket's four first.",
            "Cushions: the seat cushion (5 in, 26 x 69) lies on the deck; the back cushion (5 in, 20 x 69) leans against the wall."]),
        ("Taking it out and putting it back", _cs_f_out(), [
            "Unscrew the three back legs from the wall (4 screws each: 12, or 8 without the middle leg; the holes in S1 and S2 stay). Take off the cushions. Loosen each rod's collar, pull the long rod out toward the rear doors and the short rod toward the closet, and lift the leaf off (about 33 lb with its legs). Lift out the gear lid (about 10 lb).",
            "Two people lift the whole base (frame, deck and backboard, about 45 lb) straight up (the east post's foot comes out of the socket), one with a hand in the handhold under the backboard and the other through the lid opening, and carry it out end first through the rear doors. The back legs come with it. The gear, battery, gear box and floor socket stay.",
            "To put it back, reverse the order: base down with the east post's foot in the socket and the back legs against the wall, legs screwed to S1 and S2, lid in, leaf on its hinges, rods in."]),
    ]


def couchsteps_html():
    steps = _cs_steps()
    o = ["<h3>Building the couch base, step by step</h3>",
         "<p>The couch base lifts out of the van (diagram C6, parts RB1 to RB22): the frame (a ladder of rails), the deck with its hinge strip, lid ledges and gear lid, and the hanging leaf with its legs, vent grille and hinges. It stands on three back legs (screwed to the furring rails on the wall), three front posts, the east one standing in a floor socket screwed to the floor (earlier pages). It does not touch the gear box or the closet. Build on the bench in this order: frame (steps 2 and 3), deck (4 and 5), backboard (6), lid (8), leaf and vent (9), the leg brackets (10), the legs on their brackets (11), cord (12), hinges (13). Step 7 needs the gear box in the van; steps 1 to 6 and 8 to 13 can be done before.</p>",
         "<p><b>Reading the measurements:</b> every position along the board is measured from its west end, the rear-door end, and \"from the back edge\" means from the deck's back edge, the side against the wall. The base is 69 in long and 24 1/2 in deep (26 in with the hinge strip). The leaf's own positions are from the leaf's rear end. These steps use only these bench measurements, never the van's numbers.</p>",
         "<p><b>Tools:</b> a saw that cuts square (track saw, table saw or circular saw with a guide), a jigsaw, a drill/driver with countersink, 1/4, 3/8 and 1 1/2 in bits, 6 or more clamps at least 3 ft long, a square, tape, straightedge, hammer, pliers, a router with a 1/4 in roundover bit (or sandpaper), and a pocket-hole jig (set for 1 1/2 in stock).</p>",
         "<p><b>What is the plan's:</b> the sizes, the order of parts and the hardware (diagrams C3, C5 and C6 and the hardware table). Anything marked <i>my suggestion</i> is not in the plan: check it against the real parts. The lid ledges (RB17) and the size and place of the vent grille (RB18) are also mine.</p>"]
    for n, (title, svg, texts) in enumerate(steps, 1):
        o.append(f"<h3>{n}. {title}</h3>")
        for fig in (svg if isinstance(svg, (list, tuple)) else [svg]): o.append('<div class="wide">' + fig + '</div>')
        o.append('<ul>' + ''.join(f'<li>{t}</li>' for t in texts) + '</ul>')
    o.append("<p><b>Not settled:</b> the leg brackets and the cord (untested: build one leg first); the floor socket (its size and fit are mine) and the east back corner of the base, which has no support of its own: test it with a person on the very end; and the frame's stiffness over its longest span (about 32 in): test before the cushions go on. Weights are estimates.</p>")
    return '\n'.join(o)


if __name__ == '__main__':
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'couch-base-steps.html'), 'w').write('<!doctype html><meta charset=utf-8><title>Couch base steps</title><body style="font:15px/1.5 system-ui;max-width:980px;margin:20px auto;padding:0 16px">' + couchsteps_html())
    print('wrote couch-base-steps.html')
