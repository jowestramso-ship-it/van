# The layout of the 3/8 in plywood on the two side walls (user, 2026-12-10: 'show me the layout of the wall plywood for both sides'): the sheets as they stand on each wall, with
# their joints, the cut-outs and the pieces named WS1 to WS9 (new prefix: Wall Sheets; WS1 to WS5 on the driver side, WS6 to WS9 on the passenger side).
# Exec'd after shelfdata.py and furring.py (their numbers are in FD), and by buildguide.py for the Walls page; run alone it writes a test page.
# Everything is from the plan: joints every 48 in from the rear-door edge (wall mark -6) on the driver side and from the 0 mark on the passenger side (PASS_X0: a wall at the back of the van, user 2026-12-29), the lower band behind the couch (BAND_*), the nook (CN_*), the wheel well (WELL_PROF),
# the side window (WIN_C*), the shower nook and the valve door (SN_*, VD_*), the counter nook (72 to 90, 40 to 55 up: user, 2027-01-01) and the sliding door (104 on, 67 up).
# The sheets are drawn as they stand, from the plan's wall height at the ceiling plywood (74 13/16 at the wall); each top is scribed to the ceiling on the job.

def _fr(v):
    """inches as whole and sixteenths: 45.1875 -> '45 3/16'"""
    n = round(v * 16); w, f = divmod(n, 16)
    if f == 0: return f'{w}'
    from math import gcd
    g = gcd(f, 16); fs = f'{f // g}/{16 // g}'
    return fs if w == 0 else f'{w} {fs}'

def wallply_data(FD):
    H = FD['CAB_TOP_W']                       # 74 13/16: the plywood ceiling's underside at the wall
    BX0, BX1, BH, BG = FD['BAND_X0'], FD['BAND_X1'], FD['BAND_H'], FD['BAND_GAP']
    UZ = BH + BG                              # the upper sheets start here (29 5/8)
    NX0, NX1, NZ1 = FD['CN_X0'], FD['CN_X1'], FD['CN_OZ1']
    WP = FD['WELL_PROF']                      # (42,0) (42,2) (51.25,7.5) (66.75,7.5) (76,2) (76,0)
    wx = [p[0] for p in WP]; w0, w1 = min(wx), max(wx)
    J = [BX0 + 48, BX1, BX1 + 48]             # the DRIVER side's joints: 42, 88 (behind the closet, 1 in inside its east face at 89: the band ends here and the upper sheets meet it) and 136
    PX0 = FD['PASS_X0']; JP = list(FD['PASS_J'])   # the passenger side starts at the 0 mark (user, 2026-12-29: a wall at the back of the van) and its joints are 48, 96, 144
    PWP = FD['PWELL_PROF']; pw0, pnh = FD['PWELL_X0'], FD['PWELL_NOTCH_H']   # the passenger wheel well: starts at 41 1/2, 7 in tall where WS6 ends at 48
    CAB = 154
    wcx0, wcx1, wcz0, wcz1 = FD['WIN_CX0'], FD['WIN_CX1'], FD['WIN_CZ0'], FD['WIN_CZ1']
    # each piece: name, outline (x, z), what it is, holes [(name, x0, x1, z0, z1)]
    well = [(x, z) for x, z in WP[1:-1]]      # the well's outline between its two vertical ends (42,2) ... (76,2)
    drv = [
        ('WS1', [(BX0, 0), (w0, 0)] + well + [(w1, 0), (BX1, 0), (BX1, BH), (BX0, BH)], f'lower band, {_fr(BX1 - BX0)} x {_fr(BH)}', f'wheel well cut, {w0} to {w1}', []),
        ('WS2', [(BX0, UZ), (NX0, UZ), (NX0, NZ1), (J[0], NZ1), (J[0], H), (BX0, H)], f'{_fr(J[0] - BX0)} x {_fr(H - UZ)}', f'nook notch, {NX0} to {J[0]}', []),
        ('WS3', [(J[0], NZ1), (NX1, NZ1), (NX1, UZ), (J[1], UZ), (J[1], H), (J[0], H)], f'{_fr(J[1] - J[0])} x {_fr(H - UZ)}', f'nook notch, {J[0]} to {NX1}', []),
        ('WS4', [(J[1], 0), (J[2], 0), (J[2], wcz0), (wcx0, wcz0), (wcx0, wcz1), (J[2], wcz1), (J[2], H), (J[1], H)], f'{_fr(J[2] - J[1])} x {_fr(H)}', 'window cut-out 39 11/16 x 22 5/8, goes on into WS5', []),
        ('WS5', [(J[2], 0), (CAB, 0), (CAB, H), (J[2], H), (J[2], wcz1), (wcx1, wcz1), (wcx1, wcz0), (J[2], wcz0)], f'{_fr(CAB - J[2])} x {_fr(H)}', 'the end of the window cut-out; rip from the band\'s offcut', [('cable hole WH1', CAB - 1 - 3 / 8, CAB - 1 + 3 / 8, 46.375 - 3 / 8, 46.375 + 3 / 8), ('cable hole WH2', CAB - 2.1 - 1 / 4, CAB - 2.1 + 1 / 4, 69.4 - 1 / 4, 69.4 + 1 / 4)]),   # WH1 3/4 in at the side of the box BX4, WH2 1/2 in into the dinette cabinet: the same numbers as WH in elwires.js
    ]
    sx0, sx1, sz0, sz1 = FD['SN_X0'], FD['SN_X1'], FD['SN_Z0'], FD['SN_Z1']
    vx0, vx1, vz0, vz1 = FD['VD_X0'], FD['VD_X1'], FD['VD_Z0'], FD['VD_Z1']
    cn0, cn1, cz0, cz1 = FD['JNK_X0'], FD['JNK_X1'], FD['JNK_Z0'], FD['JNK_Z1']
    dx0, dz = 104, 67
    J_d, J = J, JP                            # below, the passenger pieces use J (48, 96, 144)
    pwell = [(x, z) for x, z in PWP[2:-1]]    # WS7's bottom edge: from 7 up at 48, over the well, down to 2 at 76 (then 0)
    pas = [
        ('WS6', [(PX0, 0), (pw0, 0), (pw0, pnh), (J[0], pnh), (J[0], H), (PX0, H)], f'{_fr(J[0] - PX0)} x {_fr(H)}', f'wheel well notch {_fr(J[0] - pw0)} x {_fr(pnh)}|shower nook and valve door cut out', [('shower nook', sx0, sx1, sz0, sz1), ('valve door', vx0, vx1, vz0, vz1)]),
        ('WS7', pwell + [(w1, 0), (J[1], 0), (J[1], H), (J[0], H)], f'{_fr(J[1] - J[0])} x {_fr(H)}', f'wheel well cut, {J[0]} to {w1} (7 up at {J[0]})|counter nook {cn0} to {cn1} and three electric cut-outs', [('counter nook', cn0, cn1, cz0, cz1), ('BX6', FD['BX6_X0'], FD['BX6_X1'], FD['BX6_Z0'], FD['BX6_Z1']), ('BX8', FD['BX8_X0'], FD['BX8_X1'], FD['BX8_Z0'], FD['BX8_Z1']), ('control panel', FD['CP_X0'], FD['CP_X1'], FD['CP_Z0'], FD['CP_Z1'])]),
        ('WS8', [(J[1], 0), (dx0, 0), (dx0, dz), (J[2], dz), (J[2], H), (J[1], H)], f'{_fr(J[2] - J[1])} x {_fr(H)}', f'sliding door opening from {dx0}, {dz} up', []),
        ('WS9', [(J[2], dz), (CAB, dz), (CAB, H), (J[2], H)], f'{_fr(CAB - J[2])} x {_fr(H - dz)}', 'the header over the door opening', []),
    ]
    return dict(H=H, UZ=UZ, J=J_d, JP=J, PX0=PX0, CAB=CAB, drv=drv, pas=pas, door=(dx0, dz), win=(wcx0, wcx1, wcz0, wcz1), well=WP, wellP=PWP)

def _furniture(side):
    """the light outlines of the furniture and cabinets in front of each wall: (label or '', x0, x1, z0, z1, label x, label z), from wall_items.json (written by wallmap.js
    from the plan's layout; nothing is drawn if the file is missing)"""
    import json, os
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wall_items.json')
    if not os.path.exists(f): return []
    items = json.load(open(f))[side]
    def box(name, k=0):
        m = [i for i in items if i['name'] == name]
        return (m[k]['x0'], m[k]['x1'], m[k]['z0'], m[k]['z1']) if len(m) > k else None
    def merge(*names):
        bs = [box(n) for n in names]; bs = [b for b in bs if b]
        return (min(b[0] for b in bs), max(b[1] for b in bs), min(b[2] for b in bs), max(b[3] for b in bs)) if bs else None
    if side == 'driver':
        spec = [(merge('Couch frame and deck (removable)', 'Seat cushion'), 'couch', 24, 23), (box('Back cushion, upright'), 'back cushion (it leans into the nook)', 39.5, 33),
                (box('Closet'), 'closet', 81.5, 62), (box('Wall cabinet', 0), 'wall cabinet', 30, 70), (box('Wall cabinet', 1), 'wall cabinet', 121.5, 68.5),
                (box('Dinette bench', 0), 'bench', 98.7, 8), (box('Dinette bench', 1), 'bench', 144.2, 8), (box('Dinette table'), 'table', 121.5, 31.5),
                (box('Floor-to-ceiling wall', 0), '', 0, 0), (box('Floor-to-ceiling wall', 1), '', 0, 0)]
    else:
        spec = [(box('Wet bath (shower)'), 'shower stall', 18, 27), (box('Toilet'), 'toilet', 26.7, 11), (box('Fridge'), 'fridge', 47, 50), (box('Microwave'), 'microwave', 47.4, 66.5),
                (box('Counter cabinet'), 'counter cabinet', 80, 33), (box('Sink cabinet'), 'sink cabinet', 113, 33), (box('TV'), 'TV', 98, 58.5), (box('Fold-out table (when open)'), 'fold-out table, open', 137.5, 31.5),
                (box('Floor-to-ceiling wall', 0), '', 0, 0), (box('Floor-to-ceiling wall', 1), '', 0, 0)]
    return [(lab, b[0], b[1], b[2], b[3], lx, lz) for b, lab, lx, lz in spec if b]

def wallply_svg(FD):
    d = wallply_data(FD); H, CAB = d['H'], d['CAB']
    S = 5.6; OX = 84; RX0 = -6
    PW = OX + S * (CAB - RX0) + 24                # panel width
    PH = S * H + 134                              # one panel's height
    o = []; a = o.append
    FILL, INK, BRN = '#EFDDB8', '#2C2C2A', '#6B4A1E'
    def T(x, y, t, sz=11, anc='middle', w=400, fill=INK, halo=True):
        st = f'font-size:{sz}px;font-weight:{w};fill:{fill};' + ('paint-order:stroke;stroke:#fff;stroke-width:3px;' if halo else '')
        a(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anc}" style="{st}">{t}</text>')
    def line(x1, y1, x2, y2, c='#444', w=1, dash=''):
        a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def panel(k, flip, title, sub, pieces, extras):
        y0 = 96 + k * PH                                      # the top of this panel's drawing (the ceiling line)
        X = (lambda x: OX + S * (CAB - x)) if flip else (lambda x: OX + S * (x - RX0))
        Z = lambda z: y0 + S * (H - z)
        T(OX - 60, y0 - 56, title, 15, 'start', 700); T(OX - 60, y0 - 39, sub, 11.5, 'start', 400, '#5F5E5A', False)
        # the floor and the ceiling
        line(OX - 14, Z(0), OX + S * (CAB - RX0) + 14, Z(0), '#555', 2); T(OX - 18, Z(0) + 4, 'floor', 10, 'end', 400, '#555', False)
        line(OX - 14, Z(H), OX + S * (CAB - RX0) + 14, Z(H), '#9a9da3', 1, '5 3'); T(OX - 18, Z(H) + 4, f'{_fr(H)}', 10, 'end', 400, '#555', False)
        for nm, pts, desc, note, holes in pieces:
            a('<polygon points="' + ' '.join(f'{X(x):.1f},{Z(z):.1f}' for x, z in pts) + f'" fill="{FILL}" stroke="{BRN}" stroke-width="2.2" stroke-linejoin="round"/>')
            for hn, hx0, hx1, hz0, hz1 in holes:
                xa, xb = sorted((X(hx0), X(hx1)))
                hcol = '#B3261E' if hn in ('BX6', 'BX8', 'control panel') else '#534AB7'
                if hn.startswith('cable hole'):        # a small hole is drawn as a ring big enough to see (the real size is in the label and the notes)
                    a(f'<circle cx="{(xa + xb) / 2:.1f}" cy="{Z((hz0 + hz1) / 2):.1f}" r="5" fill="#fff" stroke="#B3261E" stroke-width="1.8"/><circle cx="{(xa + xb) / 2:.1f}" cy="{Z((hz0 + hz1) / 2):.1f}" r="1.7" fill="#B3261E"/>')
                    continue
                a(f'<rect x="{xa:.1f}" y="{Z(hz1):.1f}" width="{xb - xa:.1f}" height="{S * (hz1 - hz0):.1f}" fill="#fff" stroke="{hcol}" stroke-width="1.5" stroke-dasharray="5 3"/>')
        # the wheel well ghost
        for xs, zs in extras.get('wells', []): pass
        a('<polygon points="' + ' '.join(f'{X(x):.1f},{Z(z):.1f}' for x, z in extras.get('well', d['well'])) + '" fill="#E24B4A" fill-opacity=".3" stroke="#A32D2D" stroke-width="1.3" stroke-dasharray="5 3"/>')
        T(X(59), Z(3.4), 'wheel well', 10.5, 'middle', 700, '#791F1F')
        if extras.get('back'):      # the wall at the back of the van, where the passenger sheets start 6 in in (user, 2026-12-29)
            xa, xb = sorted((X(extras['back'][0]), X(extras['back'][1])))
            a(f'<rect x="{xa:.1f}" y="{Z(H):.1f}" width="{xb - xa:.1f}" height="{S * H:.1f}" fill="#D9DCE0" fill-opacity=".7" stroke="#8a8f96" stroke-width="1"/>')
            T((xa + xb) / 2, Z(H / 2), 'wall', 10, 'middle', 700, '#5F5E5A'); 
        # the furniture and cabinets in front of the wall, as light dashed outlines (labels in grey)
        for lab, fx0, fx1, fz0, fz1, lx, lz in extras.get('furn', []):
            xa, xb = sorted((X(fx0), X(fx1)))
            a(f'<rect x="{xa:.1f}" y="{Z(fz1):.1f}" width="{xb - xa:.1f}" height="{S * (fz1 - fz0):.1f}" fill="none" stroke="#7a8088" stroke-opacity=".8" stroke-width="1.3" stroke-dasharray="3 3"/>')
            if lab: T(X(lx), Z(lz), lab, 9.5, 'middle', 600, '#6a6f77')
        # the nooks, window and door as empty areas that are not inside a polygon (the cut-outs that open on an edge are already notches): label them
        for (lx, lz, lt, col) in extras['labels']:
            for i, ln in enumerate(lt.split('|')): T(X(lx), Z(lz) + 12 * i, ln, 10.5, 'middle', 700, col)
        # the piece names and sizes
        for nm, pts, desc, note, holes in pieces:
            cx, cz = extras['name'][nm]
            T(X(cx), Z(cz), nm, 17, 'middle', 700, BRN); T(X(cx), Z(cz) + 14, desc, 10.5, 'middle', 600)
            if note and extras.get('note', {}).get(nm, True):
                for i, ln in enumerate(note.split('|')): T(X(cx), Z(cz) + 27 + 11 * i, ln, 9.5, 'middle', 400, '#5F5E5A')
        # the joints and the ends along the top, and the wall marks along the bottom
        J = extras['J']; ys = Z(H) - 12; x00 = extras.get('x0', RX0)
        for x in [x00] + J + [CAB]:
            line(X(x), Z(H) - 4, X(x), ys - 6, '#888', .8)
        for x0, x1 in zip([x00] + J, J + [CAB]):
            T((X(x0) + X(x1)) / 2, ys, f'{_fr(x1 - x0)}', 11, 'middle', 700, '#1f4e8c')
        yb = Z(0) + 22
        for x in sorted({0} | set(J) | {CAB}):
            line(X(x), Z(0) + 3, X(x), yb - 12, '#aaa', .7, '2 3'); T(X(x), yb, f'{_fr(x)}', 10.5, 'middle', 600, '#555', False)
        T(OX + S * (CAB - RX0) / 2, yb + 15, 'wall marks, inches from the back mark (6 in in from the rear-door edge)', 10.5, 'middle', 400, '#5F5E5A', False)
        # which end is which
        rear, cab = (X(RX0), X(CAB))
        T(rear, Z(0) + 46, 'rear doors' if not flip else 'cab', 10.5, 'start' if not flip else 'start', 700, '#5F5E5A', False) if False else None
    # the driver wall: rear doors on the left (as you face it from inside)
    names_d = {'WS1': (24, 14.5), 'WS2': (18, 62.5), 'WS3': (66, 62.5), 'WS4': (114, 20), 'WS5': (146, 28)}
    labels_d = [(39.5, 50, 'couch nook, 5 to 74 and 29 5/8 to 55 1/2: no plywood', '#3C3489'), (121, 50, 'side window cut-out', '#1d4e6e'), (148.7, 45.9, 'WH1', '#B3261E'), (147.7, 68.9, 'WH2', '#B3261E')]
    panel(0, False, 'Driver side (the couch wall), as you face it from inside: rear doors on the left, cab on the right',
          f'WS1 is the lower band, floor to 29 1/2, ending at {_fr(d["J"][1])} behind the closet, where the sheets above meet it (they start 1/8 in higher).', d['drv'],
          dict(name=names_d, labels=labels_d, note={'WS5': False}, furn=_furniture('driver'), J=d['J']))
    names_p = {'WS6': (24, 66), 'WS7': (72, 66), 'WS8': (126, 72.2), 'WS9': (149, 72.2)}
    labels_p = [((FD['SN_X0'] + FD['SN_X1']) / 2, 46, 'shower|nook', '#3C3489'), ((FD['VD_X0'] + FD['VD_X1']) / 2, 37, 'valve', '#3C3489'), ((FD['JNK_X0'] + FD['JNK_X1']) / 2, 47.5, 'counter nook', '#3C3489'), (129, 52, 'sliding door opening: no plywood', '#854F0B'), ((FD['BX6_X0'] + FD['BX6_X1']) / 2, FD['BX6_Z1'] + 2.3, 'BX6 (two gang)', '#B3261E'), (FD['BX8_X1'] + 8.5, FD['BX8_Z0'] + .6, 'BX8 (TV outlet)', '#B3261E'), ((FD['CP_X0'] + FD['CP_X1']) / 2 + .8, FD['CP_Z1'] + 4, 'control|panel', '#B3261E')]
    panel(1, True, 'Passenger side, as you face it from inside: cab on the left, rear doors on the right',
          f'WS6 starts at the 0 mark (a wall stands at the back of the van); joints at {_fr(d["JP"][0])}, {_fr(d["JP"][1])} and {_fr(d["JP"][2])}. The well starts at 41 1/2 and is 7 in tall at 48 (measured); the rest is the driver side\'s.', d['pas'],
          dict(name=names_p, labels=labels_p, note={'WS9': False, 'WS8': False}, furn=_furniture('pass'), J=d['JP'], x0=d['PX0'], back=(RX0, d['PX0']), well=d['wellP']))
    # notes
    ny = 96 + 2 * PH - 52
    notes = ['Grey dashed outlines: the furniture and cabinets standing in front of each wall (from the plan).',
             'Each piece is 3/8 in birch plywood; every top is scribed to the ceiling plywood and every bottom to the floor, with 1/16 in between sheets (the Walls page has the trim).',
             'Stock (my arithmetic, 4 x 8 ft sheets): driver side 3 sheets: WS2 and WS3 stood end to end on one (WS3 is ' + _fr(d['J'][1] - d['J'][0]) + ' wide, ' + _fr(48 - (d['J'][1] - d['J'][0])) + ' in off its width), WS1 lying (' + _fr(d['J'][1] + 6) + ' of the 96 in),',
             'WS5 (' + _fr(CAB - d['J'][2]) + ' wide) ripped from WS1\'s 18 1/2 in offcut, WS4 whole; the driver joint is at ' + _fr(d['J'][1]) + ', behind the closet (its east face is at 89). Passenger side 3 sheets: WS6, WS7 and WS8, each whole',
             '(WS9 comes from any offcut). Six sheets for both walls.',
             'Three electric cut-outs in WS7 (user, 2027-01-01; in from the WS6 edge, up from the floor): BX6 two gang box 16 3/4 to 20 3/4 and 47 to 50 3/4 (4 x 3 3/4); BX8 TV outlet 26 5/8 to 30 1/2',
             'and 56 1/4 to 58 1/2 (3 7/8 x 2 1/4); control panel 42 5/8 to 46 7/8 and 45 1/8 to 49 1/4 (4 1/4 x 4 1/8). Which box is which is my reading, from the sizes.',
             'Two cable holes in WS5 for the dinette wiring: WH1 (3/4 in, 1 in back from W2, 46 3/8 up) and WH2 (1/2 in, 2 1/8 back, 69 3/8 up): measure from the face of W2.']
    for i, n in enumerate(notes): T(OX - 60, ny + 15 * i, n, 10.5, 'start', 400, '#444', False)
    W = int(PW + 40); Ht = int(ny + 108)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Ht}" width="{W}" height="{Ht}" role="img" style="max-width:100%;height:auto;font-family:Helvetica,Arial,sans-serif"><title>Layout of the wall plywood, both sides</title><rect width="{W}" height="{Ht}" fill="#fff"/>' + ''.join(o) + '</svg>'

if __name__ == '__main__':
    import os, sys
    here = os.path.dirname(os.path.abspath(__file__)); FD = {}
    exec(open(os.path.join(here, 'shelfdata.py')).read(), FD); exec(open(os.path.join(here, 'furring.py')).read(), FD)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'wallply_test.html')
    open(out, 'w').write('<!doctype html><meta charset="utf-8"><body style="margin:0">' + wallply_svg(FD))
    print(out)
