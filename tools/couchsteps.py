"""The Couch base steps page of the build guide (user, 2026-11-30: 'create step by step instructions for building the couch base and use illustrations'):
the removable couch base (diagram C6, parts RB1 to RB16 and hardware HW) built in order, one drawing for each step, from the plan's own numbers.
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
        s.boxes = []; s.over = []; s.under = []

    def p(s, x, y, z): return (s.ox + s.S * (x + s.kx * (s.ym - y)), s.oy - s.S * (z + s.kz * (s.ym - y)))

    def box(s, x0, x1, y0, y1, z0, z1, fill, mode='n', dx=0, dy=0, dz=0):
        s.boxes.append((x0 + dx, x1 + dx, y0 + dy, y1 + dy, z0 + dz, z1 + dz, fill, mode))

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
        o.extend(s.over); o.append('</svg>')
        return ''.join(o)


def _cs_scene(f, name, mode='n', dz=0, dy=0):
    """the couch base and its surroundings, part by part (the numbers are shelfdata.py's)"""
    b = lambda *a, fill=_CS_WOOD: f.box(*a, fill, mode, dz=dz, dy=dy)
    if name == 'back': b(COUCH_X0, C0, 0, .75, BR_Z0, DECK_U)
    elif name == 'beam': b(RL_X0, C0, .75, 1.5, BR_Z0, DECK_U)
    elif name == 'end': b(COUCH_X0, COUCH_X0 + .75, .75, FR_Y - .75, BR_Z0, DECK_U)
    elif name == 'cross': xm = (COUCH_X0 + SH_DIV) / 2; b(xm, xm + .75, .75, FR_Y - .75, BR_Z0, DECK_U)
    elif name == 'front': b(COUCH_X0, SH_DIV, FR_Y - .75, FR_Y, BR_Z0, DECK_U)
    elif name == 'posts':
        for px in POST_X: b(px, px + POST, FR_Y - POST, FR_Y, .6, BR_Z0, fill=_CS_HARD); f.box(px + .15, px + POST - .15, FR_Y - POST + .15, FR_Y - .15, 0, .6, _CS_DK, mode, dz=dz, dy=dy)
    elif name == 'deck':
        for x0, x1, y0, y1 in ((COUCH_X0, LID_X0, 0, HS_Y0), (LID_X1, C0, 0, HS_Y0), (LID_X0, LID_X1, 0, LID_Y0)): b(x0, x1, y0, y1, DECK_U, DECK_T, fill=_CS_PLY)
    elif name == 'strip': b(COUCH_X0, C0, HS_Y0, CB_Y1, DECK_U, DECK_T, fill=_CS_HARD)
    elif name == 'lid': b(LID_X0, LID_X1, LID_Y0, LID_Y1, DECK_U, DECK_T, fill='#F3E6C2')
    elif name == 'rail': b(RL_X0, RL_X1, RL_Y0, RL_Y1, RL_Z0, RL_Z1, fill=_CS_HARD)
    elif name == 'ties':
        for tc in TB_C: b(tc - TB_L / 2, tc + TB_L / 2, HS_Y0, CB_Y1, DECK_U - TB_T, DECK_U, fill='#8A6B4D')
    elif name == 'hinges':
        for hc in HINGE_C: b(hc - HINGE_L / 2, hc + HINGE_L / 2, HS_Y0, CB_Y1 + .1, DECK_U - .35, DECK_U, fill='#55595F')
    elif name == 'leaf': b(LEAF_X0, LEAF_X0 + LEAF_W, CB_Y1 + .12, CB_Y1 + .87, .25, DECK_U - .12, fill=_CS_AMB)
    elif name == 'panels':
        for px in (CB_X0, C0): f.box(px, px + CB_T, 0, CB_Y1, 0, CB_H, '#8A6B4D', 'n' if mode == 'n' else mode, dz=dz, dy=dy)
    elif name == 'blocks':
        for bx in BLK_X: f.box(bx - BLK_W / 2, bx + BLK_W / 2, 0, BLK_D, 0, BR_Z0, '#6B3C14', 'n' if mode == 'n' else mode, dz=dz, dy=dy)
    elif name == 'gear':      # the gear tray under the lid, for context
        f.box(SH_X0, SH_X1, SH_Y0, SH_Y1, SH_Z0, SH_Z0 + .5, '#B98A57', 'n', dz=dz, dy=dy)
        for u, c in ((INV, '#7C8087'), (DC, '#5A7FA8'), (CHG, '#7FA98A')): f.box(u['x0'], u['x1'], u['y0'], u['y1'], SH_Z1, SH_Z1 + u['h'], c, 'n', dz=dz, dy=dy)
    elif name == 'floor':
        f.under.append('<polygon points="' + ' '.join('%.1f,%.1f' % f.p(x, y, 0) for x, y in ((0, 0), (78, 0), (78, 30), (0, 30))) + '" fill="#F3EFE4" stroke="#B5B0A0" stroke-width="1"/>')
        f.under.append('<polygon points="' + ' '.join('%.1f,%.1f' % f.p(x, 0, z) for x, z in ((0, 0), (78, 0), (78, 30), (0, 30))) + '" fill="#EDE8DA" fill-opacity=".55" stroke="#B5B0A0" stroke-width="1"/>')


_CS_FRAME = ('back', 'end', 'cross', 'front')


# ---------------------------------------------------------------- the drawings, one for each step
def _cs_base_fig(w=940, h=470, S=9.4, oy=420):
    return _CSFig(w, h, S, 36, oy)


def _cs_f_cut():
    """step 1: where each piece comes from: the plywood sheet and the boards"""
    W, H = 940, 600; o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>Cut layout: the plywood sheet and the boards</title><rect width="{W}" height="{H}" fill="#fff"/>']
    S = 6.0; X0, Y0 = 30, 52
    o.append(_cs_t(X0, 30, '3/4 in birch plywood, one 4 x 8 ft sheet (long sides along the 8 ft edge)', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(X0, Y0, 96 * S, 48 * S, '#F4EEDF', _CS_INK, 1.5))
    dk = COUCH_LEN; dh = HS_Y0; lf = LEAF_W
    o.append(_cs_r(X0, Y0, dk * S, dh * S, _CS_HIF, _CS_HI, 2)); o.append(_cs_t(X0 + 8, Y0 + 20, 'RB7  deck blank  69 x 24 1/2', 13, _CS_INK, 'start', 700))
    ox0, ox1, oy0, oy1 = LID_X0 - COUCH_X0, LID_X1 - COUCH_X0, LID_Y0, LID_Y1
    o.append(_cs_r(X0 + ox0 * S, Y0 + (dh - oy1) * S, (ox1 - ox0) * S, (oy1 - oy0) * S, '#fff', _CS_RED, 1.4, '5 3'))     # the opening is cut out of the FRONT edge of the blank; the front edge is drawn at the bottom of the blank here
    o.append(_cs_t(X0 + (dk + 1.5) * S, Y0 + 70, 'deck front edge at the top:', 11.5, _CS_MUT, 'start', 400)); o.append(_cs_t(X0 + (dk + 1.5) * S, Y0 + 85, 'the opening is cut out through it', 11.5, _CS_MUT, 'start', 400)); o.append(_cs_t(X0 + (ox0 + ox1) / 2 * S, Y0 + (dh - (oy0 + oy1) / 2) * S - 4, 'opening 25 1/8 x 17 3/4', 12, _CS_RED, 'middle', 600)); o.append(_cs_t(X0 + (ox0 + ox1) / 2 * S, Y0 + (dh - (oy0 + oy1) / 2) * S + 12, 'what comes out is the lid blank (RB8)', 11.5, _CS_RED, 'middle', 400))
    kerf = .5
    o.append(_cs_r(X0, Y0 + (dh + kerf) * S, lf * S, 20 * S, _CS_HIF, _CS_HI, 2)); o.append(_cs_t(X0 + 8, Y0 + (dh + kerf) * S + 20, 'RB11  leaf  68 3/4 x 20', 13, _CS_INK, 'start', 700))
    o.append(_cs_t(X0 + 8, Y0 + (dh + kerf) * S + 38, '(slots, hinge holes and edge banding come later: steps 10 to 12)', 11.5, _CS_MUT, 'start', 400))
    o.append(_cs_t(X0 + 96 * S - 10, Y0 + 48 * S - 8, 'scrap', 11.5, _CS_MUT, 'end', 400))
    o.append(_cs_dim(X0, Y0 + 48 * S, X0 + 96 * S, Y0 + 48 * S, '96', 18, _CS_MUT)); o.append(_cs_dim(X0 + 96 * S, Y0, X0 + 96 * S, Y0 + 48 * S, '48', -18, _CS_MUT))
    # the boards
    B0 = 400; S2 = 5.4; o.append(_cs_t(X0, B0 - 14, 'Hardwood boards (poplar, oak or maple), each drawn 8 ft long; the 1/8 in saw cut between pieces is allowed for', 13, _CS_INK, 'start', 700))
    rows = [('1x4 x 8 ft  (1)', 3.5, [('RB1  back rail', 69), ('RB4  end rail', 23)]), ('1x4 x 8 ft  (2)', 3.5, [('RB2  back beam', 34.625), ('RB3  front rail', 33.625), ('RB4  cross rail', 23)]),
            ('1x2 x 8 ft  (1)', 1.5, [('RB15  hinge strip', 69), ('RB16', 3), ('RB16', 3)]), ('1x2 x 8 ft  (2)', 1.5, [('RB6  front rail across the cabinet: rip to 1 in wide', 34.625)]), ('2x2 x 3 ft', 1.5, [('RB5  post', 15.75), ('RB5  post', 15.75)])]
    y = B0
    for name, th, pcs in rows:
        total = 36 if '2x2' in name else 96
        hh = 20; o.append(_cs_t(X0, y + 14, name, 11.5, _CS_MUT, 'start', 600)); x = X0 + 112
        o.append(_cs_r(x, y, total * S2, hh, '#F4EEDF', _CS_INK, 1))
        xx = x
        for k, (lab, ln) in enumerate(pcs):
            o.append(_cs_r(xx, y, ln * S2, hh, _CS_HIF, _CS_HI, 1.6)); fits = ln * S2 > len(lab) * 5.6
            if fits: o.append(_cs_t(xx + 4, y + 14, lab, 11, _CS_INK, 'start', 600))
            elif ln > 20: o.append(_cs_t(xx + ln * S2 + 8, y + 14, lab, 11, _CS_INK, 'start', 600))
            elif k == len(pcs) - 2 or len(pcs) == 1: o.append(_cs_t(xx + ln * S2, y - 4, lab.split()[0] + ' x 2', 10.5, _CS_INK, 'start', 600))
            o.append(_cs_t(xx + ln * S2 - 3, y + hh + 11, fr8(ln).replace(' 5/8', ' 5/8') if ln != 34.625 and ln != 33.625 else ('34 5/8' if ln == 34.625 else '33 5/8'), 10, _CS_MUT, 'end', 400))
            xx += ln * S2 + .125 * S2
        y += 50
    o.append('</svg>')
    return ''.join(o)


def _cs_f_ladder():
    f = _cs_base_fig(); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front'], hl=_CS_FRAME)
    f.label(40, 0.4, DECK_U, 'back rail RB1: 69 long, 3/4 x 3 1/2 on edge', dx=80, dy=-34)
    f.label(COUCH_X0 + .4, 12, DECK_U, 'end rail RB4', dx=-44, dy=-30)
    f.label((COUCH_X0 + SH_DIV) / 2 + .4, 12, DECK_U, 'cross rail RB4', dx=10, dy=-52)
    f.label(20, FR_Y, DECK_U, 'front rail RB3: 33 5/8 long', dx=-30, dy=62)
    a, b = f.p(COUCH_X0 - 2.2, 0, DECK_U + .3), f.p(COUCH_X0 - 2.2, FR_Y, DECK_U + .3)
    f.over.append(_cs_dim(a[0], a[1], b[0], b[1], '24 1/2', -12, _CS_BLU))
    f.note(560, 372, 'Tops flush. The front rail\'s front face is 24 1/2 in from|the back face of the back rail. Check that both diagonals|of the west rectangle are the same length.', 12)
    return f.render('The ladder: back rail, end rail, cross rail and front rail')


def _cs_f_beam():
    f = _cs_base_fig(); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front'])
    f.parts(['beam'], hl=('beam',))
    f.label(56, 1.1, DECK_U, 'back beam RB2: 34 5/8 long,|glued to the front of the back rail', dx=40, dy=-50)
    a, b = f.p(RL_X0, 1.6, BR_Z0 - .4), f.p(C0, 1.6, BR_Z0 - .4)
    f.over.append(_cs_dim(a[0], a[1], b[0], b[1], '39 3/8 to 74 in along: the stretch over the gear cabinet', -16, _CS_BLU))
    f.note(40, 392, 'Clamp the beam every foot with the tops and ends flush. The glue is enough: the deck screws tie it in later.', 12)
    return f.render('The back beam glued to the back rail')


def _cs_f_posts():
    f = _cs_base_fig(h=520, oy=420); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front', 'beam'])
    f.parts(['posts'], hl=('posts',))
    f.label(POST_X[0] + .7, FR_Y - .7, 7, 'post RB5: 15 3/4 long, 1 1/2 square,|under the corner of the end and front rails', dx=60, dy=104, sz=11.5)
    f.label(POST_X[1] + .75, FR_Y - .7, 7, 'the second post: under the east end of the front rail', dx=60, dy=70)
    f.label(POST_X[1] + .75, FR_Y - .75, .3, 'T-nut and leveling foot', dx=70, dy=52)
    # the inset: the foot
    x0, y0 = 650, 40
    o = [_cs_r(x0, y0, 250, 190, '#fff', '#B5B0A0', 1)]
    o.append(_cs_t(x0 + 10, y0 + 20, 'The foot, in section', 12, _CS_INK, 'start', 700))
    px, pw = x0 + 95, 60
    o.append(_cs_r(px, y0 + 36, pw, 100, _CS_HARD, _CS_INK, 1.3)); o.append(_cs_t(px + pw / 2, y0 + 90, 'post', 12, _CS_INK, 'middle', 600))
    o.append(_cs_r(px + pw / 2 - 12, y0 + 122, 24, 14, '#8A8F96', _CS_INK, 1.2)); o.append(_cs_l(px + pw / 2, y0 + 136, px + pw / 2, y0 + 168, '#8A8F96', 5))
    o.append(_cs_r(px + pw / 2 - 22, y0 + 168, 44, 8, _CS_DK, _CS_INK, 1)); o.append(_cs_t(px + pw + 12, y0 + 133, '1/4-20 T-nut', 11, _CS_INK, 'start', 600)); o.append(_cs_t(px + pw + 12, y0 + 172, 'leveling foot', 11, _CS_INK, 'start', 600))
    f.over.append(''.join(o))
    f.note(40, 490, 'Fit the T-nut and the foot before you glue: drill a 1/4 in hole in the bottom end of each post, tap the T-nut in,', 12, _CS_INK, 'start', 400); f.note(40, 506, 'then screw the foot in until the post and foot together are about 16 3/4 in long.', 12, _CS_INK, 'start', 400)
    return f.render('The two posts with their T-nuts and feet')


def _cs_f_deck():
    """step 5: the deck blank from above"""
    W, H = 940, 430; S = 10.2; X0, Y0 = 62, 70
    X = lambda x: X0 + S * (x - COUCH_X0); Y = lambda y: Y0 + S * y
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The deck from above: strip, opening, hand slot</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(_cs_t(X0, 28, 'The deck from above (the wall is at the top, the aisle at the bottom)', 13, _CS_INK, 'start', 700))
    o.append(_cs_l(X0 - 6, Y0 - 6, X(C0) + 6, Y0 - 6, _CS_INK, 4)); o.append(_cs_t(X(C0), Y0 - 12, 'wall', 11, _CS_MUT, 'end', 400))
    o.append(_cs_r(X(COUCH_X0), Y(0), S * COUCH_LEN, S * HS_Y0, _CS_PLY, _CS_INK, 1.4))
    o.append(_cs_r(X(COUCH_X0), Y(HS_Y0), S * COUCH_LEN, S * HS_W, _CS_HIF, _CS_HI, 2))
    o.append(_cs_r(X(LID_X0), Y(LID_Y0), S * (LID_X1 - LID_X0), S * (LID_Y1 - LID_Y0), '#fff', _CS_RED, 1.6, '6 4'))
    o.append(_cs_t(X((LID_X0 + LID_X1) / 2), Y((LID_Y0 + LID_Y1) / 2), 'opening for the gear lid', 12.5, _CS_RED, 'middle', 700)); o.append(_cs_t(X((LID_X0 + LID_X1) / 2), Y((LID_Y0 + LID_Y1) / 2) + 17, f'{fr16(LID_X1 - LID_X0)} x {fr16(LID_Y1 - LID_Y0)}', 12, _CS_RED, 'middle', 400))
    hx = 13.625
    o.append(_cs_r(X(hx - 2.5), Y(22 - .75), S * 5, S * 1.5, '#fff', _CS_RED, 1.6, '', 1, 7)); o.append(_cs_t(X(hx), Y(22 - .75) - 6, 'hand slot 1 1/2 x 5', 11.5, _CS_RED, 'middle', 700))
    # biscuit marks where the strip meets plywood
    xs = [COUCH_X0 + 3 + 6 * i for i in range(7)] + [73.2]
    for bx in xs:
        if COUCH_X0 < bx < LID_X0 or bx > LID_X1: o.append(f'<ellipse cx="{X(bx):.1f}" cy="{Y(HS_Y0):.1f}" rx="{S * .7:.1f}" ry="3" fill="{_CS_INK}"/>')
    o.append(_cs_t(X(23), Y(15), 'black ovals: biscuit slots every 6 in, only where', 11.5, _CS_INK, 'middle', 400)); o.append(_cs_t(X(23), Y(15) + 15, 'there is plywood to meet the strip', 11.5, _CS_INK, 'middle', 400))
    o.append(_cs_t(X(COUCH_X0), Y(26) + 18, 'hinge strip RB15, 3/4 x 1 1/2 hardwood (orange), glued on after the opening is cut', 12, _CS_INK, 'start', 700))
    o.append(_cs_dim(X(COUCH_X0), Y(26), X(C0), Y(26), '69', 36, _CS_MUT)); o.append(_cs_dim(X(COUCH_X0), Y(0), X(COUCH_X0), Y(HS_Y0), '24 1/2', -16, _CS_MUT))
    o.append(_cs_dim(X(C0), Y(HS_Y0), X(C0), Y(26), '1 1/2', 14, _CS_MUT)); o.append(_cs_dim(X(COUCH_X0), Y(0), X(LID_X0), Y(0), '42 1/4 to the opening', -22, _CS_MUT))
    o.append(_cs_t(X(COUCH_X0), Y(26) + 70, 'The opening runs out through the front edge of the plywood, so the lid blank simply falls out of it. The hand slot is 22 in out from the wall and 13 5/8 in along.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_deckon():
    f = _cs_base_fig(h=520, oy=470); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front', 'beam', 'posts'])
    lift = 9
    f.parts(['deck', 'strip'], hl=('deck', 'strip'), dz={'deck': lift, 'strip': lift})
    for x in (14, 30, 46, 62):
        f.line((x, .4, DECK_U + lift - .2), (x, .4, DECK_U), '#6B675C', 1, '4 3', under=True)
    f.line((COUCH_X0 + .4, 12, DECK_U + lift), (COUCH_X0 + .4, 12, DECK_U + .2), _CS_BLU, 1.4, '5 4'); f.line((C0 - .4, 12, DECK_U + lift), (C0 - .4, 12, DECK_U + .2), _CS_BLU, 1.4, '5 4')
    f.arrow((40, 12, DECK_U + lift + 3.2), (40, 12, DECK_U + 1.3))
    f.label(60, 3, DECK_T + lift, 'deck RB7 with the hinge strip RB15 glued on', dx=-130, dy=-30)
    f.label(24, FR_Y - .4, DECK_U - .2, 'the front rail stands 1 1/2 in back:|the strip overhangs it', dx=70, dy=100)
    f.note(600, 360, 'Glue the rail tops, then screw down:|#8 x 1 1/4 in every 8 in, pilot holes,|countersunk, into every rail and the beam', 12)
    f.note(40, 500, 'The deck\'s back edge is flush with the back face of the back rail. Keep the glue off the underside of the strip.', 12, _CS_INK, 'start', 400)
    return f.render('The deck laid on the frame')


def _cs_f_rail():
    """step 7: the rail across the cabinet and the tie blocks: a section and a view from below"""
    W, H = 940, 550; o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The rail across the cabinet and the tie blocks</title><rect width="{W}" height="{H}" fill="#fff"/>']
    # (a) section at a tie block (x = 61 5/8), wall left, aisle right
    S = 36; Y = lambda y: 40 + S * (y - 17.5); Z = lambda z: 96 + S * (DECK_T - z)
    o.append(_cs_t(30, 26, 'A  Section through a tie block, over the opening for the lid (wall on the left, aisle on the right)', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(Y(17.5), Z(DECK_U), S * (LID_Y1 - 17.5 - .125), S * .75, '#F3E6C2', _CS_INK, 1.2)); o.append(_cs_t(Y(18), Z(DECK_T) - 8, 'the gear lid (it just sits in its opening)', 12, _CS_INK, 'start', 600))
    o.append(_cs_r(Y(HS_Y0), Z(DECK_T), S * HS_W, S * .75, _CS_HARD, '#5A3A00', 1.6)); o.append(_cs_t(Y(HS_Y0 + .2), Z(DECK_T) - 8, 'hinge strip', 12, '#5A3A00', 'start', 700))
    o.append(_cs_r(Y(RL_Y0), Z(RL_Z1), S * RL_T, S * RL_H, _CS_HIF, _CS_HI, 2.2)); o.append(_cs_r(Y(HS_Y0), Z(DECK_U), S * HS_W, S * TB_T, _CS_HIF, _CS_HI, 2.2))
    o.append(_cs_r(Y(HS_Y0), Z(DECK_U) + S * TB_T * 0, 0, 0, 'none', 'none', 0))
    o.append(_cs_t(Y(26.3), Z(DECK_U) + 18, 'tie block RB16: glued to the strip\'s underside', 12, _CS_INK, 'start', 600)); o.append(_cs_t(Y(26.3), Z(DECK_U) + 33, 'and to the rail\'s front face, screwed up into the strip', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(Y(RL_Y0) - 8, Z(RL_Z0) + 16, 'rail RB6, 3/4 x 1 hardwood', 12, _CS_INK, 'end', 700)); o.append(_cs_t(Y(RL_Y0) - 8, Z(RL_Z0) + 31, 'the lid\'s front edge rests on it', 12, _CS_INK, 'end', 400))
    o.append(_cs_dim(Y(RL_Y0), Z(RL_Z0) + 40, Y(RL_Y1), Z(RL_Z0) + 40, '', 0, _CS_MUT)); o.append(_cs_l(Y(HS_Y0), Z(DECK_T) - 28, Y(HS_Y0), Z(RL_Z0) + 4, _CS_BLU, 1.2, '4 3')); o.append(_cs_t(Y(HS_Y0) + 6, Z(RL_Z0) + 52, 'the rail\'s front face is at 24 1/2,', 11.5, _CS_BLU, 'start', 600)); o.append(_cs_t(Y(HS_Y0) + 6, Z(RL_Z0) + 66, 'the strip\'s back edge', 11.5, _CS_BLU, 'start', 600))
    o.append(_cs_l(Y(17.5), Z(RL_Z0) + 90, Y(27.8), Z(RL_Z0) + 90, '#B5B0A0', 1, '3 3')); o.append(_cs_t(Y(17.6), Z(RL_Z0) + 106, 'rail bottom 19 1/4 up: the tallest unit (the DC-DC charger, 15 1/2 up) clears it by 3 3/4 in', 11.5, _CS_MUT, 'start', 400))
    # (b) from below
    S2 = 14.0; X0 = 40; X = lambda x: X0 + S2 * (x - 36); Y2 = lambda y: 372 + S2 * (y - 22)
    o.append(_cs_t(30, 318, 'B  From below, between the cabinet panels (rear doors on the left, closet on the right)', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(X(36), Y2(HS_Y0), S2 * (C0 + .75 - 36), S2 * HS_W, _CS_HARD, '#5A3A00', 1.6))
    o.append(_cs_r(X(RL_X0), Y2(RL_Y0), S2 * (RL_X1 - RL_X0), S2 * RL_T, _CS_HIF, _CS_HI, 2.2))
    for tc in TB_C: o.append(_cs_r(X(tc - TB_L / 2), Y2(HS_Y0), S2 * TB_L, S2 * HS_W, _CS_HIF, _CS_HI, 2.2)); o.append(_cs_t(X(tc), Y2(HS_Y0) + S2 * HS_W + 14, 'tie block', 11, _CS_INK, 'middle', 600))
    for hc in HINGE_C:
        if 36 < hc < C0: o.append(_cs_r(X(hc - HINGE_L / 2), Y2(HS_Y0), S2 * HINGE_L, S2 * HS_W, '#55595F', '#111', 1.2)); o.append(_cs_t(X(hc), Y2(HS_Y0) + S2 * HS_W + 14, 'hinge', 11, _CS_MUT, 'middle', 400))
    o.append(_cs_r(X(LID_X0), Y2(22), S2 * (LID_X1 - LID_X0), S2 * (LID_Y1 - 22), '#fff', _CS_RED, 1.4, '5 3', .5))
    for px in (CB_X0, C0): o.append(_cs_r(X(px), Y2(22), S2 * CB_T, S2 * 4, '#8A6B4D', _CS_INK, 1.2, '', .85))
    ly = 462
    for k, (fc, sc, lab) in enumerate(((_CS_HARD, '#5A3A00', 'hinge strip'), (_CS_HIF, _CS_HI, 'rail RB6 and the two tie blocks'), ('#55595F', '#111', 'hinge halves'), ('#fff', _CS_RED, 'the lid opening above'), ('#8A6B4D', _CS_INK, 'cabinet panels'))):
        lx = 40 + (k % 3) * 300; yy = ly + (k // 3) * 20
        o.append(_cs_r(lx, yy - 11, 16, 12, fc, sc, 1.4)); o.append(_cs_t(lx + 22, yy, lab, 11.5, _CS_INK, 'start', 400))
    o.append(_cs_t(30, 516, 'Clamp the rail along its whole length with the strip\'s back edge against its front face, glue, then drive #8 x 1 1/2 in screws up through it every 6 in', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(30, 532, '(pilot holes; they stop 1/4 in short of the top face). Over the opening there is no plywood above the rail: the tie blocks carry the strip.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_dry():
    """step 8: lower the base onto the gear base: dowels and paint marks"""
    f = _cs_base_fig(h=560, oy=500); f.parts(['floor']); f.parts(['panels', 'blocks'])
    lift = 12
    for n in ('back', 'end', 'cross', 'front', 'beam', 'posts', 'deck', 'strip', 'lid', 'rail'):
        f.box  # noqa
    for n in ('back', 'end', 'cross', 'front', 'beam', 'posts', 'deck', 'strip', 'lid', 'rail'): _cs_scene(f, n, 'n', dz=lift)
    # the dowels: red pegs on the block tops and the panel tops
    def peg(x, y, ztop): f.box(x - .19, x + .19, y - .19, y + .19, ztop, ztop + 1, _CS_RED, 'n')
    for bx in BLK_X: peg(bx, .75, BR_Z0)
    for px in (CB_X0 + CB_T / 2, C0 + CB_T / 2):
        for y in (4, 22): peg(px, y, CB_H)
    f.arrow((26, 12, DECK_U + lift + 3), (26, 12, DECK_U + lift + .2), _CS_HI)
    f.label(BLK_X[1], .75, BR_Z0 + 1, '3 dowels in the wall blocks|(8, 20 and 41 in along)', dx=-20, dy=60, col=_CS_RED)
    f.label(CB_X0 + CB_T / 2, 22, CB_H + 1, '2 dowels in the top of each panel|(4 and 22 in out): 7 in all', dx=70, dy=70, col=_CS_RED)
    f.note(40, 520, 'Dab paint on each dowel tip, lower the base straight down, lift it, and the paint marks where the holes go.', 12, _CS_INK, 'start', 600)
    f.note(40, 538, 'Drill 3/8 in holes 3/4 in deep in the underside of the back rail over each block and in the deck over each panel.', 12, _CS_INK, 'start', 400)
    return f.render('Lowering the couch base on to the gear base to mark the dowel holes')


def _cs_f_lid():
    f = _cs_base_fig(h=520, oy=410); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front', 'beam', 'posts', 'deck', 'strip', 'rail'])
    f.parts(['lid'], hl=('lid',), dz={'lid': 9})
    f.line(((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_U + 9), ((LID_X0 + LID_X1) / 2, (LID_Y0 + LID_Y1) / 2, DECK_U + .3), _CS_BLU, 1.4, '5 4', under=True)
    f.label(LID_X0 + 4, LID_Y1, DECK_T + 9, 'gear lid RB8: 1/8 in clearance|all round, a finger slot at the front edge', dx=-100, dy=-46)
    f.note(40, 480, 'Cut the lid from the piece that came out of the opening: trim 1/8 in off every edge, ease the edges, cut a finger slot in the front edge,', 12, _CS_INK, 'start', 400)
    f.note(40, 496, 'and finish it like the deck. It must lie flat in its opening and not rock (it rests on the rail at the front and the tray lip at the back).', 12, _CS_INK, 'start', 400)
    return f.render('The gear lid in its opening')


def _cs_f_leaf():
    """step 10: the leaf, seen from the inside face with the hinge edge at the top"""
    W, H = 940, 420; S = 12.0; X0, Y0 = 50, 84
    X = lambda v: X0 + S * v; Y = lambda d: Y0 + S * d          # v: along the leaf from its rear end; d: down from the hinge edge
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The leaf: hinges at the top edge, four leg slots</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(_cs_t(X0, 28, 'The leaf RB11 seen from its inside face, hanging: the hinge edge is at the top, the free edge at the bottom', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(X(0), Y(0), S * LEAF_W, S * 20, _CS_AMB, _CS_INK, 1.6, '', .85))
    for k, hc in enumerate((5, 19.75, 34.5, 49.25, 63.75)):
        o.append(_cs_r(X(hc - 1.75), Y(0), S * 3.5, S * 1.5, '#55595F', '#111', 1.2)); o.append(_cs_t(X(hc), Y(0) - 8, f'hinge {k + 1}', 11, _CS_INK, 'middle', 600))
    for c in (1.75, 23.5, 45.25, 67):
        o.append(_cs_r(X(c - .75), Y(4.08), S * 1.5, S * 13, '#fff', _CS_RED, 1.6)); o.append(f'<circle cx="{X(c):.1f}" cy="{Y(17):.1f}" r="4" fill="{_CS_INK}"/>')
    o.append(_cs_t(X(23.5) + 12, Y(10), 'leg slot 1 1/2 x 13', 12, _CS_RED, 'start', 700)); o.append(_cs_t(X(23.5) + 12, Y(10) + 15, 'through the plywood', 11.5, _CS_RED, 'start', 400))
    o.append(_cs_t(X(23.5) + 18, Y(17) + 4, 'leg pin, 3 in from the free edge', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_dim(X(0), Y(20), X(LEAF_W), Y(20), '68 3/4', 18, _CS_MUT)); o.append(_cs_dim(X(LEAF_W), Y(0), X(LEAF_W), Y(20), '20', 26, _CS_MUT))
    o.append(_cs_dim(X(0), Y(0) - 30, X(5), Y(0) - 30, '5', -2, _CS_MUT, 10.5)); o.append(_cs_dim(X(5), Y(0) + 30, X(19.75), Y(0) + 30, '14 3/4 between hinges', 12, _CS_MUT, 10.5))
    o.append(_cs_dim(X(0) - 18, Y(0), X(0) - 18, Y(4.08), '', -2, _CS_MUT)); o.append(_cs_t(X(0) - 24, Y(2.0) + 4, '4', 11, _CS_MUT, 'end', 600))
    o.append(_cs_t(X0, Y(20) + 56, 'Slots: 1 in in from each end and evenly between (about 22 in apart), each leaving about 4 in of solid plywood at the hinge end. Round the slot ends with a 1 1/2 in bit and a jigsaw.', 12, _CS_INK, 'start', 400))
    o.append(_cs_t(X0, Y(20) + 72, 'Band the edges (iron-on birch banding: my suggestion), sand to 150, then finish it the same as the deck.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_leg():
    W, H = 940, 360; S = 11.0
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>A leg folded in its slot and standing</title><rect width="{W}" height="{H}" fill="#fff"/>']
    # left: day, the leaf hangs; the leg lies in the slot. a section from the rear, wall at left
    gx = 40
    o.append(_cs_t(gx, 28, 'Day: the leaf hangs, the leg lies inside it', 13, _CS_INK, 'start', 700))
    x0, top, ht = 150, 54, 20 * S
    o.append(_cs_r(x0, top, .75 * S, ht, _CS_AMB, _CS_INK, 1.5, '', .9))
    o.append(_cs_r(x0 + .19 * S, top + (20 - 17 - 12.625 + 17 - 0) * S * 0 + (17 - 12.625) * S, .375 * S, 12.625 * S, _CS_DK, _CS_INK, 1))     # the bar: from the pin (17 down) up 12 5/8 toward the hinge
    o.append(f'<circle cx="{x0 + .375 * S:.1f}" cy="{top + 17 * S:.1f}" r="5" fill="#fff" stroke="{_CS_INK}" stroke-width="1.6"/>')
    o.append(_cs_t(x0 + 30, top + 17 * S + 4, 'pin, 3 in from the free edge', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(x0 + 30, top + 8 * S, 'bar 3/8 x 1 1/4, 12 5/8 long,', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(x0 + 30, top + 8 * S + 14, 'folded: the foot is screwed in', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_t(x0 - 8, top + 10, 'hinge', 11, _CS_MUT, 'end', 600)); o.append(_cs_l(gx, top + ht, 420, top + ht, _CS_INK, 2)); o.append(_cs_t(x0 + 30, top + ht - 8, 'floor: 1/4 in under the free edge', 11, _CS_MUT, 'start', 400))
    # right: night, the leaf level; the leg stands
    ox = 520; floor = top + ht
    o.append(_cs_t(ox, 28, 'Night: the leaf is level, the leg stands', 13, _CS_INK, 'start', 700))
    o.append(_cs_r(ox, top, 20 * S, .75 * S, _CS_AMB, _CS_INK, 1.5, '', .9))
    px = ox + 17 * S
    o.append(_cs_r(px - .19 * S, top + .75 * S, .375 * S, 12.625 * S, _CS_DK, _CS_INK, 1))
    o.append(_cs_l(px, top + (.75 + 12.625) * S, px, floor - 4, '#8A8F96', 5)); o.append(_cs_r(px - 18, floor - 5, 36, 5, _CS_DK, _CS_INK, 1))
    o.append(f'<circle cx="{px:.1f}" cy="{top + .375 * S:.1f}" r="5" fill="#fff" stroke="{_CS_INK}" stroke-width="1.6"/>')
    o.append(_cs_t(px + 22, top + 5 * S, 'bar 12 5/8', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(px + 22, top + 15 * S, 'foot screws out about 7 3/4 in', 11.5, _CS_INK, 'start', 600)); o.append(_cs_t(px + 22, top + 15 * S + 14, 'to the floor, adjust until the leaf is level', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_l(ox - 40, floor, ox + 20 * S + 50, floor, _CS_INK, 2)); o.append(_cs_t(ox + 2, top - 6, 'hinge', 11, _CS_MUT, 'start', 600)); o.append(_cs_t(px + 4, top - 6, 'lands 43 in out from the wall', 11.5, _CS_INK, 'start', 600))
    o.append(_cs_dim(ox, top + .75 * S + 6, px, top + .75 * S + 6, '', 0, _CS_MUT))
    o.append(_cs_t(gx, 340, 'The leg lies in its slot with the foot screwed in, so the leaf is flat on both faces. A stop at the end of the slot keeps the leg from passing vertical; a ball catch or magnet holds it up.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_hinges():
    W, H = 940, 560; S = 12.4; X0 = 36
    X = lambda x: X0 + S * (x - COUCH_X0); Y = lambda y: 170 + S * (y - 22)
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The five hinge halves on the underside of the hinge strip</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(_cs_t(X0, 28, 'The hinge strip seen from below (rear doors on the left, closet on the right)', 13, _CS_INK, 'start', 700)); o.append(_cs_t(X0, 46, 'five hinge halves, centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end of the leaf (it starts 1/8 in in from the couch end)', 12, _CS_MUT, 'start', 400))
    o.append(_cs_r(X(COUCH_X0), Y(HS_Y0), S * COUCH_LEN, S * HS_W, _CS_HARD, '#5A3A00', 1.6))
    o.append(_cs_r(X(COUCH_X0), Y(RL_Y0), S * (SH_DIV - COUCH_X0), S * .75, _CS_WOOD, _CS_INK, 1)); o.append(_cs_r(X(RL_X0), Y(RL_Y0), S * (RL_X1 - RL_X0), S * .75, _CS_WOOD, _CS_INK, 1))
    for px in POST_X: o.append(_cs_r(X(px), Y(FR_Y - POST), S * POST, S * POST, _CS_HARD, _CS_INK, 1))
    for tc in TB_C: o.append(_cs_r(X(tc - TB_L / 2), Y(HS_Y0), S * TB_L, S * HS_W, '#8A6B4D', '#3E230B', 1.2))
    for k, hc in enumerate(HINGE_C):
        o.append(_cs_r(X(hc - HINGE_L / 2), Y(HS_Y0), S * HINGE_L, S * HS_W, _CS_HIF, _CS_HI, 2.2)); o.append(_cs_t(X(hc), Y(26) + 18, f'hinge {k + 1}', 11.5, _CS_INK, 'middle', 700)); o.append(_cs_t(X(hc), Y(26) + 32, fr16(hc), 10.5, _CS_MUT, 'middle', 400))
    for px in (CB_X0, C0): o.append(_cs_r(X(px), Y(20), S * CB_T, S * 6, '#8A6B4D', _CS_INK, 1.2, '', .75))
    o.append(_cs_r(X(CB_X0), Y(CB_Y1 - 1.5), S * CB_T, S * 1.5, _CS_RED, _CS_RED, 1, '', .35)); o.append(_cs_t(X(CB_X0) - 8, Y(19.2), 'west cabinet panel:', 11.5, _CS_RED, 'end', 700)); o.append(_cs_t(X(CB_X0) - 8, Y(19.2) + 14, 'a 1/8 in notch in its front top', 11.5, _CS_RED, 'end', 400)); o.append(_cs_t(X(CB_X0) - 8, Y(19.2) + 28, 'corner, under hinge 3', 11.5, _CS_RED, 'end', 400))
    o.append(_cs_t(X(LID_X0), Y(21.2), 'tie blocks (brown) at 50 and 61 5/8', 11.5, '#5A3A00', 'start', 600)); o.append(_cs_t(X(RL_X0) + 6, Y(RL_Y0) - 6, 'rail RB6', 11, _CS_INK, 'start', 600)); o.append(_cs_t(X(COUCH_X0) + 6, Y(RL_Y0) - 6, 'front rail RB3', 11, _CS_INK, 'start', 600))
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
    f = _cs_base_fig(h=470, oy=410); f.parts(['floor'])
    f.parts(['back', 'end', 'cross', 'front', 'beam', 'posts', 'deck', 'strip', 'rail', 'ties', 'hinges'])
    f.parts(['leaf'], hl=('leaf',), dy={'leaf': 0})
    for hc in HINGE_C: f.line((hc - HINGE_L / 2 - .15, CB_Y1 + .05, DECK_U - .12), (hc + HINGE_L / 2 + .3, CB_Y1 + .05, DECK_U - .12), _CS_RED, 3)
    f.arrow((COUCH_X0 - 3.0, CB_Y1 + .5, DECK_U + 1.6), (COUCH_X0 + 3.2, CB_Y1 + .5, DECK_U - .1), _CS_RED, 2.2)
    f.label(HINGE_C[3], CB_Y1 + .5, DECK_U - .12, 'one pin through each hinge,|pushed in from the rear-door end,|a clip on the other end', dx=40, dy=-86, col=_CS_RED)
    f.label(40, CB_Y1 + .9, 10, 'leaf RB11: hangs 1/4 in off the floor,|legs folded in their slots', dx=-60, dy=46)
    f.note(40, 440, 'Hang the leaf on the five hinge halves, line the knuckles up, push each pin in (head toward the rear doors), fit a hairpin clip or set screw,', 12, _CS_INK, 'start', 400)
    f.note(40, 456, 'then swing it up, fold the legs down, and check it is level and the bed does not rock. Then catches: two turn buttons or magnets to hold the hanging leaf.', 12, _CS_INK, 'start', 400)
    return f.render('The leaf hung on its five hinges with the pins in')


def _cs_f_test():
    """step 14: a side section: the person test, and the hold-down strap"""
    W, H = 940, 440; S = 10.5; Y = lambda y: 80 + S * y; Z = lambda z: 390 - S * z
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>The couch base in place: the load test and the hold-down</title><rect width="{W}" height="{H}" fill="#fff"/>']
    o.append(_cs_t(40, 28, 'In place over the cabinet, seen from the end (wall on the left, aisle on the right)', 13, _CS_INK, 'start', 700))
    o.append(_cs_l(Y(0), Z(0), Y(34), Z(0), _CS_INK, 2.4)); o.append(_cs_l(Y(0), Z(0), Y(0), Z(24), _CS_INK, 4))
    o.append(_cs_r(Y(0), Z(BR_Z0 + 0), S * BLK_D, S * BR_Z0, '#6B3C14', '#fff', 1, '', .95)); o.append(_cs_t(Y(1.8), Z(7), 'wall block', 11.5, '#6B3C14', 'start', 700))
    o.append(_cs_r(Y(0), Z(DECK_U), S * .75, S * BR_H, _CS_WOOD, _CS_INK, 1.2)); o.append(_cs_r(Y(.75), Z(DECK_U), S * .75, S * BR_H, _CS_WOOD, _CS_INK, 1.2))
    o.append(_cs_r(Y(0), Z(DECK_T), S * HS_Y0, S * .75, _CS_PLY, _CS_INK, 1.2)); o.append(_cs_r(Y(HS_Y0), Z(DECK_T), S * HS_W, S * .75, _CS_HARD, '#5A3A00', 1.5))
    o.append(_cs_r(Y(RL_Y0), Z(RL_Z1), S * RL_T, S * RL_H, _CS_HARD, '#5A3A00', 1.5))
    o.append(_cs_r(Y(0), Z(SEAT_T), S * CB_Y1, S * CUSH, '#E6E1F3', '#7B3FA0', 1, '', .6)); o.append(_cs_t(Y(10), Z(PLAT + 2.5) + 3, 'seat cushion', 11.5, '#7B3FA0', 'middle', 600))
    o.append(_cs_r(Y(CB_Y1 + .12), Z(DECK_U - .12), S * .75, S * (DECK_U - .37), _CS_AMB, '#5A3A00', 1.2, '', .9))
    o.append(_cs_r(Y(SH_Y0), Z(SH_Z0 + .5), S * (SH_Y1 - SH_Y0), S * .5, '#B98A57', _CS_INK, 1)); o.append(_cs_r(Y(INV['y0']), Z(SH_Z1 + INV['h']), S * (INV['y1'] - INV['y0']), S * INV['h'], '#7C8087', _CS_INK, 1, '', .7))
    o.append(f'<polygon points="{Y(23):.1f},{Z(SEAT_T) - 4:.1f} {Y(23) - 7:.1f},{Z(SEAT_T) - 22:.1f} {Y(23) + 7:.1f},{Z(SEAT_T) - 22:.1f}" fill="{_CS_HI}"/>'); o.append(_cs_l(Y(23), Z(SEAT_T) - 22, Y(23), Z(SEAT_T) - 56, _CS_HI, 3))
    o.append(_cs_t(Y(23) + 14, Z(SEAT_T) - 44, 'a person sits on the front edge', 12, _CS_HI, 'start', 700)); o.append(_cs_t(Y(23) + 14, Z(SEAT_T) - 29, 'before the cushions go on: it should feel solid, about 1/16 in of give', 11.5, _CS_INK, 'start', 400))
    o.append(_cs_dim(Y(CB_Y1 + 1.5), Z(0), Y(CB_Y1 + 1.5), Z(DECK_U - .25), '', 0, _CS_MUT))
    # the strap
    o.append(_cs_r(Y(31), Z(0.4), 18, 6, _CS_DK, _CS_INK, 1)); o.append(f'<path d="M {Y(31) + 9:.1f} {Z(0.4):.1f} L {Y(29):.1f} {Z(DECK_T + 5):.1f} L {Y(6):.1f} {Z(DECK_T + 5):.1f}" fill="none" stroke="{_CS_RED}" stroke-width="3" stroke-dasharray="7 4"/>')
    o.append(_cs_t(Y(31) + 24, Z(1), 'floor anchor', 11.5, _CS_RED, 'start', 700)); o.append(_cs_t(Y(33), Z(14), 'hold-down strap over the cushion', 11.5, _CS_RED, 'start', 700)); o.append(_cs_t(Y(33), Z(14) + 15, '(or two turn buttons on the cabinet panels):', 11.5, _CS_RED, 'start', 400)); o.append(_cs_t(Y(33), Z(14) + 30, 'the base only sits, so tie it down to drive', 11.5, _CS_RED, 'start', 400))
    o.append(_cs_t(40, 424, 'The dowels in the wall blocks and the panel tops stop it sliding sideways; nothing is screwed to the van or the cabinet.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


def _cs_f_out():
    """step 15: taking it out, in three pictures"""
    W, H = 940, 330; o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg"><title>Taking the couch base out: leaf, lid, then the base</title><rect width="{W}" height="{H}" fill="#fff"/>']
    for k, (ox, title) in enumerate(((0, '1  Pull the pins, lift the leaf off'), (312, '2  Lift the gear lid out'), (624, '3  Two people lift the base up and out'))):
        f = _CSFig(312, 330, 3.2, 12, 215)
        _cs_scene(f, 'floor'); _cs_scene(f, 'panels'); _cs_scene(f, 'blocks'); _cs_scene(f, 'gear')
        base = ('back', 'end', 'cross', 'front', 'beam', 'posts', 'deck', 'strip', 'rail', 'ties', 'hinges')
        if k == 0:
            for n in base: _cs_scene(f, n)
            _cs_scene(f, 'lid'); _cs_scene(f, 'leaf', 'h', dz=22, dy=6)
        elif k == 1:
            for n in base: _cs_scene(f, n)
            _cs_scene(f, 'lid', 'h', dz=8)
        else:
            for n in base + ('lid',): _cs_scene(f, n, 'h', dz=10)
        f.f_title = title
        body = f.render(title); body = body[body.index('<rect'):body.rindex('</svg>')]
        o.append(f'<g transform="translate({ox},0)">' + body.replace(f'<rect width="312" height="330" fill="#fff"/>', '') + '</g>')
        o.append(_cs_t(ox + 14, 24, title, 12.5, _CS_INK, 'start', 700))
    o.append(_cs_t(30, 312, 'To put it back, do it in the reverse order: the base lowered over the dowels, the lid in its opening, the leaf hung on its hinges and the pins pushed in.', 12, _CS_INK, 'start', 400))
    o.append('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- the page: the steps, in building order
def _cs_steps():
    I = lambda v: fr16(v)
    return [
        ('Cut the wood', _cs_f_cut(), [
            'Mark every piece with its tag (RB1, RB2 and so on, as in the parts list of diagram C6) in pencil as you cut it. Saw kerf is about 1/8 in: the layout above allows for it.',
            '<b>Plywood:</b> from the one 3/4 in birch sheet cut the deck blank, 69 x 24 1/2 in, and the leaf, 68 3/4 x 20 in. The sheet is 48 in wide, so both fit with about 3 in to spare. Cut the long pieces along the 8 ft edge.',
            '<b>Boards:</b> from the first 1x4 cut RB1 (69 in) and one RB4 (23 in). From the second 1x4 cut RB2 (34 5/8), RB3 (33 5/8) and the second RB4 (23). From the first 1x2 cut RB15, the hinge strip (69 in), and two 3 in tie blocks (RB16). From the second 1x2 rip a strip 1 in wide (table saw) and cut RB6 from it, 34 5/8 in. From the 2x2 cut two posts, RB5, 15 3/4 in each.',
            '<b>Check:</b> every piece square and the right length. Lay them out by tag against the parts list; the cuts decide how well every joint closes.']),
        ('Build the ladder: back rail, end rail, cross rail and front rail', _cs_f_ladder(), [
            'Work on a flat bench with the rails on edge. Stand the back rail (RB1) on edge. Glue and screw the end rail to its west end and the cross rail to it about 21 3/4 in along: glue on the end grain and two #8 x 2 1/2 in screws through the back rail into each (pilot holes, or use pocket screws). Then glue and screw the front rail (RB3) across the other ends of the end rail and the cross rail the same way.',
            'The front rail\'s front face ends up 24 1/2 in from the back face of the back rail: the rails stand 1 1/2 in back from where the deck\'s front edge will be, which leaves room for the hinges. Keep all the tops flush.',
            '<b>Check:</b> measure both diagonals of the west rectangle (from the back rail to the front rail, 5 to 38 5/8 in along). If they differ, rack it square before the glue sets.']),
        ('Glue on the back beam', _cs_f_beam(), [
            'Over the gear cabinet the back rail is doubled. Glue the back beam (RB2, 34 5/8 in) to the front face of the back rail from 39 3/8 to 74 in along, with its top and bottom flush with the rail. Clamp every foot and wipe off the squeeze-out.',
            'The beam makes the back rail 1 1/2 in thick there so its ends can rest on the two ledgers on the cabinet panels. It needs only the glue; the deck screws tie it in later.']),
        ('Fit the posts and their feet', _cs_f_posts(), [
            'Drill a 1/4 in hole in the bottom end of each post, tap in a 1/4-20 T-nut and screw in a leveling foot. The foot adds about 1 in, so post and foot together reach the floor from the underside of the rails (16 3/4 in up).',
            'Stand the first post under the corner where the end rail meets the front rail, flush with both outer faces (5 to 6 1/2 in along, 23 to 24 1/2 in out). Stand the second under the east end of the front rail (37 1/8 to 38 5/8 in along, same depth). Glue each to the rail bottoms and drive two #8 x 2 in screws through it into the rails (pilot holes; my suggestion: the plan only says glued and screwed).',
            'Stand the frame on its feet and turn the feet until the tops of all the rails are level.']),
        ('Cut the deck: hand slot, lid opening and hinge strip', _cs_f_deck(), [
            'The deck is the 69 x 24 1/2 in blank. The plan draws it as plywood areas around the lid opening; the easiest way to get them is one blank with the opening cut out of its front edge.',
            '<b>Hand slot:</b> 1 1/2 x 5 in, centered 22 in out from the wall and 13 5/8 in along. Drill a 1 1/2 in hole at each end, join them with a jigsaw and ease the top edge with a 1/4 in roundover. It is the handhold you lift the base by; the seat cushion covers it.',
            '<b>Lid opening:</b> 25 1/8 x 17 3/4 in, from 47 1/4 to 72 3/8 in along and from 6 3/4 in out to the front edge. Plunge in and cut three sides with a jigsaw or a track saw. The piece that falls out is the lid blank (step 9).',
            '<b>Hinge strip (RB15):</b> cut #20 biscuit slots every 6 in in the front edge of the plywood and in the strip, but only where there is plywood (west of the opening and the last 1 5/8 in at the east end). Glue, clamp the strip flush with the plywood top and bottom and flush at both ends, and wipe the squeeze-out off the underside before it sets. Prop the part of the strip that crosses the opening on a scrap. The deck is now 69 x 26 in.']),
        ('Glue and screw the deck to the frame', _cs_f_deckon(), [
            'Put glue on the top edges of every rail and the beam, lay the deck on with its back edge flush with the back face of the back rail, and clamp. Drive #8 x 1 1/4 in screws down through the deck into the rails every 8 in (pilot holes, countersunk).',
            'The strip overhangs the front rail by 1 1/2 in; that is on purpose, it is where the hinges go. Keep glue off the underside of the strip.',
            '<b>Check:</b> the deck sits flat on every rail and the frame is still square; stand it on its feet and look along the front edge.']),
        ('Add the rail across the cabinet and the two tie blocks', _cs_f_rail(), [
            '<b>Rail RB6</b> (3/4 x 1 in hardwood, 34 5/8 in): glue its top edge and clamp it under the deck from 39 3/8 to 74 in along, with its front face against the back edge of the hinge strip. Drive #8 x 1 1/2 in screws up through it every 6 in where there is plywood above it (pilot holes; stop 1/4 in short of the top face). Over the lid opening there is no plywood above it, so no screws there.',
            '<b>Check:</b> the rail\'s bottom is 19 1/4 in up and straight along its length (use a straightedge); the tallest unit under the deck, the DC-DC charger, tops out at 15 1/2 in, so it clears by 3 3/4 in.',
            '<b>Tie blocks (RB16):</b> glue each block to the underside of the strip and to the rail\'s front face, at 50 and 61 5/8 in along (between hinges 4 and 5), and drive two #8 x 1 1/4 in screws up through each into the strip. Over the opening the strip has no plywood behind it, so the blocks keep it from flexing.',
            'Let the glue set a day before you move the base.']),
        ('Fit it to the gear base and drill the dowel holes', _cs_f_dry(), [
            'This step needs the gear cabinet and the three wall blocks built and in the van (the previous pages), with the seven 3/8 x 1 in dowels glued into them: one in the top of each wall block (8, 20 and 41 in along) and two in the top of each cabinet panel, 4 and 22 in out, standing 1/2 in proud.',
            'Dab paint on every dowel tip. Lower the base straight down: the back rail onto the three blocks, the ends of the back beam onto the two ledgers, the front posts on the floor. Lift it off: each dowel left a paint mark.',
            'Drill a 3/8 in hole, 3/4 in deep, at every mark: in the underside of the back rail over each wall block and in the underside of the deck over each panel. Use a depth stop, and drill into the deck from below, so the top face stays clean.',
            '<b>Check:</b> lowered again, the base drops onto the dowels and sits flat; the lid opening is over the tray; nothing is screwed.']),
        ('Make the gear lid', _cs_f_lid(), [
            'Take the lid blank that fell out of the opening and cut it 1/8 in smaller on every edge, so it lies in the opening with 1/8 in clearance all round. Ease the edges, cut a finger slot in the front edge, and finish the lid like the deck.',
            '<b>Check:</b> the lid lies flat and does not rock (it rests on the rail RB6 at the front and on the back beam and the tray lip at the back); lift it out with a finger; it comes straight up.']),
        ('Make the leaf: slots and hinge positions', _cs_f_leaf(), [
            'Cut four leg slots through the leaf, each 1 1/2 in wide and 13 in long, centered 1 3/4, 23 1/2, 45 1/4 and 67 in from the rear end (1 in in from each end and evenly between, about 22 in apart). Start each slot about 4 in down from the hinge edge so about 4 in of solid plywood is left there. Drill a 1 1/2 in hole at each end and join them with a jigsaw.',
            'Band the edges (iron-on birch banding; my suggestion), sand, and finish the leaf the same as the deck and the lid before the hardware goes on.',
            'The five hinge positions are marked on the hinge (top) edge: 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end.']),
        ('Fit the legs', _cs_f_leg(), [
            'Each leg is a 3/8 x 1 1/4 in aluminum bar, 12 5/8 in long, with a screw-out foot (about 7 3/4 in of travel) so the leg reaches the floor with the leaf level. It lies in its slot, on a 1/4 in stainless pin through the plywood either side of the slot, 3 in from the free edge, so it lands 43 in out from the wall.',
            'Drill the 1/4 in pivot holes with the leg in its slot (a drill guide helps: my suggestion). Fit a stop at the end of the slot so the leg cannot pass vertical, and a ball catch or magnet that holds it up in the slot.',
            '<b>Check:</b> folded, the leg lies inside the plywood and the leaf is flat on both faces; standing, it is vertical.',
            'The plan flags the foot: a 7 3/4 in screw-out foot is longer than a usual leveling foot turns out (about 5 in). Use a threaded rod with a rubber pad, or a two-piece leg, and check the length against the real parts before you commit.']),
        ('Fit the hinges', _cs_f_hinges(), [
            'Turn the base upside down on the bench. Mark the five hinge centers on the underside of the hinge strip: 10 1/8, 24 7/8, 39 5/8, 54 3/8 and 68 7/8 in along the wall (the leaf starts 1/8 in in from the couch end). Set each hinge half with the knuckles at the strip\'s front edge, drill pilot holes and screw it up into the strip with #8 x 5/8 in screws, four to a half, into solid hardwood.',
            'Then screw the other half of each hinge to the inner face of the leaf at its top edge, knuckles lined up.',
            '<b>Hinge 3</b> (39 5/8 in along) lies right over the west cabinet panel. The plan has you cut a 1/8 in notch in that panel\'s front top corner. A way that leaves the panel alone is to cut a 1/8 in mortise for each hinge half in the strip and set the halves flush; decide before you screw them on.',
            '<b>Check:</b> with the pins in (next step) the leaf swings freely through 90 degrees and hangs straight, 1/4 in off the floor.']),
        ('Hang the leaf and fit the pins, clips and catches', _cs_f_hang(), [
            'Hang the leaf on the five hinges, line up the knuckles and push one pin through each hinge from the rear-door end, head toward the rear doors. Fit a hairpin clip or a set screw in the other end of each pin so it cannot walk out while you drive.',
            'Swing the leaf up level with the deck, fold the four legs down, screw the feet out to the floor and check that the leaf is level and the bed does not rock.',
            'Fit two turn buttons or magnetic catches on the cabinet panels to hold the hanging leaf against the front while you drive.']),
        ('Set it in place, test it and hold it down', _cs_f_test(), [
            'Set the base on the gear base so the dowels find their holes, put the lid in its opening and hang the leaf. Check the top of the deck is level along its length.',
            '<b>Test the front edge:</b> before the cushions go on, put a person on the front edge of the deck over the cabinet (34 5/8 in between the panels). It should feel solid with no more than about 1/16 in of give (the plan\'s estimate, not a measurement). If it springs more, add a second row of screws through the rail, or glue a second strip under the first.',
            'The base only sits, so it can slide or lift in a hard stop. Tie it down with a strap to two floor anchors, or with two turn buttons on the cabinet panels that swing over the deck (the plan leaves the exact fitting to you). Nothing is screwed to the van or the cabinet.',
            'Last, the cushions: the seat cushion (5 in, 26 x 69) lies on the deck and covers the hand slot; the back cushion (5 in, 20 x 69) leans against the wall.']),
        ('Taking it out and putting it back', _cs_f_out(), [
            'Take the cushions and the hold-downs off. Pull the five hinge pins with pliers and lift the leaf off (about 33 lb with its legs; one person can, two is easier). Lift the gear lid out (about 10 lb).',
            'Then two people lift the base straight up off its dowels, one with a hand through the slot in the deck and the other through the lid opening (about 36 lb), and carry it out end first through the rear doors. The gear, the battery and the cabinet stay.',
            'Put it back the other way round: base on the dowels, lid in, leaf on its hinges, pins in.']),
    ]


def couchsteps_html():
    steps = _cs_steps()
    o = ['<h3>Building the couch base, step by step</h3>',
         '<p>The couch base is the part that lifts out of the van (diagram C6, parts RB1 to RB16): the frame, the deck with its hinge strip and gear lid, and the hanging leaf with its legs and hinges. It sits on the gear base (the cabinet panels and the wall blocks, built on the earlier pages) and is held by seven dowels, with nothing screwed. Build it on the bench in this order: the frame (steps 2 to 4), the deck (5 and 6), the front rail (7), the lid (9), the leaf and legs (10 and 11), then the hinges (12 and 13). Steps 8 and 14 need the gear base in the van; steps 1 to 7 and 9 to 12 can be done before.</p>',
         '<p><b>Tools:</b> a saw that cuts square (a track saw, table saw or circular saw with a guide), a jigsaw, a drill/driver with countersink, 1/4 in, 3/8 in and 1 1/2 in bits, a biscuit joiner (or 3/8 in dowels and a doweling jig), 6 or more clamps at least 3 ft long, a square, a tape, a straightedge, a hammer, pliers, and a router with a 1/4 in roundover bit (or sandpaper). A table saw to rip the 1 in rail; a pocket-hole jig is optional.</p>',
         '<p><b>What is the plan\'s and what is not:</b> the sizes, the order of parts and the hardware are the plan\'s (diagrams C3, C5 and C6 and the hardware table). Anything marked <i>my suggestion</i> is not in the plan: check it against the real parts. The shopping list is a separate page.</p>']
    for n, (title, svg, texts) in enumerate(steps, 1):
        o.append(f'<h3>{n}. {title}</h3>')
        o.append('<div class="wide">' + svg + '</div>')
        o.append('<ul>' + ''.join(f'<li>{t}</li>' for t in texts) + '</ul>')
    o.append('<p><b>Not settled:</b> the leg pivots and the screw-out foot (the plan flags the foot), how hinge 3 clears the west panel (a notch in the panel or a mortise in the strip), the hold-down (strap or turn buttons), and how much the front edge gives with the rail 1 1/2 in back from it: test it before the cushions go on. Weights are estimates.</p>')
    return '\n'.join(o)


if __name__ == '__main__':
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'couch-base-steps.html'), 'w').write('<!doctype html><meta charset=utf-8><title>Couch base steps</title><body style="font:15px/1.5 system-ui;max-width:980px;margin:20px auto;padding:0 16px">' + couchsteps_html())
    print('wrote couch-base-steps.html')
