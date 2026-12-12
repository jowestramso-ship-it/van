# C5: the removable couch base: a ladder of rails (a back rail on three back legs screwed to the wall, a front rail on three posts, an end rail at each end and two cross rails) with the deck glued on top, its east end on a cleat on the closet's side panel. It stands on its own and does not touch the gear box.
# Uses the helpers of shelf.py (_t, _r, _l, colors, _MK) and the numbers of shelfdata.py. Six drawings: from the aisle, a section through a back leg, from above, two details (the cleat at the closet and the hinge strip joint), the backboard, and the cleat with its notch over the breaker.
BLKC='#5A2E0A'; RAILC='#C9A263'; GRN='#2F5E3F'
def _tag5(x,y,k): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'+_t(x,y+3.5,k,10,INK,'middle',700).replace('stroke-width:3px','stroke-width:0px')
def _gearbox5(a,X,Z):
    """the gear box under the couch base, from the aisle (thin, behind the frame): two sides, the plate, the gear, the parts on the left face"""
    a(_r(X(BOX_X0),Z(BOX_ZB),S5*BOX_T,S5*BOX_ZB,PLY,INK,1.1,'',.9)); a(_r(X(BOX_X1-BOX_T),Z(BOX_ZB),S5*BOX_T,S5*BOX_ZB,PLY,INK,1.1,'',.9)); a(_r(X(BOX_X0),Z(BOX_ZT),S5*(BOX_X1-BOX_X0),S5*BOX_T,'#D6B27A',INK,1.1,'',.95))
    for u in (DC,INV,CHG): a(_r(X(u['x0']),Z(BOX_ZT+u['h']),S5*(u['x1']-u['x0']),S5*u['h'],'#F6C28B',AMB,1.1,'3 2',.55))
    a(_r(X(BOX_X0-LEFT_PARTS),Z(LEFT_Z[1]),S5*LEFT_PARTS,S5*(LEFT_Z[1]-LEFT_Z[0]),'#8A8F96',INK,1.1,'4 3',.55))
S5=11.5
def _aisle5():
    global S5
    S5=11.5; OX=40; FLY=330
    X=lambda x: OX+S5*x; Z=lambda z: FLY-S5*z
    o=[]; a=o.append
    a(_t(OX,24,'1  Seen from the aisle: the frame (grey), the back legs (dark) and the gear box under it; the deck is over it',13,INK,'start',700))
    a(_l(X(-1),Z(0),X(80),Z(0),INK,2.5))
    # wheel well, battery (dashed)
    pts=[(42,0),(76,0),(76,2),(66.75,7.5),(51.25,7.5),(42,2)]
    a('<polygon points="'+' '.join(f'{X(x):.1f},{Z(z):.1f}' for x,z in pts)+f'" fill="#D8B79A" fill-opacity=".45" stroke="{BRN}" stroke-width="1" stroke-dasharray="4 3"/>')
    a(_r(X(BAT[0]),Z(9.5),S5*(BAT[1]-BAT[0]),S5*9.5,'#F2B84B',AMB,1.2,'4 3',.3))
    a(_r(X(74),Z(19.5),S5*2.4,S5*19.5,GRY,INK,1.2,'',.55)); a(_t(X(75.2),Z(14.5),'closet',9.5,INK,'middle',400,f'transform="rotate(-90 {X(75.2):.1f} {Z(14.5):.1f})"'))
    _gearbox5(a,X,Z)
    a(_t(X((BOX_X0+BOX_X1)/2),Z(5.5),'gear box: carries only the gear; the deck does not touch it',10,'#5A3A00','middle',700))
    # the frame: back rail (dashed, behind), front rail the whole length, posts
    a(_r(X(COUCH_X0),Z(DECK_U),S5*COUCH_LEN,S5*BR_H,'none',INK,1.1,'5 3',1))
    a(_r(X(COUCH_X0),Z(DECK_U),S5*COUCH_LEN,S5*BR_H,'#B9BCC2',INK,1.4,'',.55))
    for px in POST_X: a(_r(X(px),Z(BR_Z0),S5*POST,S5*BR_Z0,'#B9BCC2',INK,1.4,'',.9))
    a(_t(X(24),Z(BR_Z0+BR_H/2)+3,f'front rail 2x4 on edge, {COUCH_LEN} long (the back rail is behind it)',10,INK,'middle',700))
    # the deck on top: pieces around the lid's opening, and the hinge strip in front
    a(_r(X(COUCH_X0),Z(DECK_T),S5*(LID_X0-COUCH_X0),S5*.75,BRN,'#3E230B',1,'',.95)); a(_r(X(LID_X1),Z(DECK_T),S5*(C0-LID_X1),S5*.75,BRN,'#3E230B',1,'',.95)); a(_r(X(LID_X0),Z(DECK_T),S5*(LID_X1-LID_X0),S5*.75,'#C9A263','#3E230B',1.4,'',.95))
    a(_r(X(COUCH_X0),Z(DECK_T),S5*COUCH_LEN,S5*.75,RAILC,'#3E230B',1.2,'',1))      # the hinge strip: seen from the aisle it is the deck's front face, the whole length
    a(_t(X(COUCH_X0+1),Z(DECK_T)-4,f'deck {fr8(DECK_U)} to {fr8(DECK_T)} up (the leaf hangs from its front edge)',9.5,INK,'start'))
    a(_t(X(COUCH_X0+1),Z(DECK_T)-22,'hinge strip (hardwood, the deck\'s front rim); 5 hinges under it',9.5,'#5A3A00','start',700))
    # the cleat on the closet's panel (the east end of the frame rests on it)
    a(_r(X(CLEAT_X0),Z(CLEAT_Z1),S5*CLEAT_T,S5*CLEAT_H,RAILC,INK,1.3,'',1)); a(_t(X(74)+3,Z(CLEAT_Z0)+9,'cleat',9,INK,'start',700))
    # the back legs (the old wall blocks)
    for bx in BLK_X:
        a(_r(X(bx-BLK_W/2),Z(BLK_Z1),S5*BLK_W,S5*BLK_H,BLKC,'#fff',1,'',.95))
        a(_t(X(bx),Z(0)+22,f'{bx:g} in'+(' (if needed)' if bx==20 else ''),9.5,BLKC,'middle',700))
    a(_tag5(X(BLK_X[0]),Z(BR_Z0+BR_H/2),'1')); a(_tag5(X(BOX_X0+4),Z(8.5),'2'))
    for hc in HINGE_C: a(_r(X(hc-HINGE_L/2),Z(DECK_U),S5*HINGE_L,S5*.3,'#55595F','#222',1,'',1))       # the five hinge halves on the strip's underside, in front of the rails
    a(_r(X(BB_X0),Z(27),S5*BB_T,S5*(27-BB_Z0),'#C9A263','#5A3A00',1.4,'',1)); a(_t(X(BB_X1)+4,Z(25.6),f'backboard (half moon) edge-on, cut off here: {fr8(BB_Z1)} up at the middle, drawing 5',9.5,'#5A3A00','start',700))
    return '\n'.join(o)
def _section5():
    S=14.0; OX=60; FLY=760
    Y=lambda y: OX+S*y; Z=lambda z: FLY-S*z
    o=[]; a=o.append
    a(_t(OX-10,376,'2  Section at a back leg (wall on the left, aisle on the right)',13,INK,'start',700))
    a(_l(Y(-1),Z(0),Y(28),Z(0),INK,2.5)); a(_l(Y(0),Z(0),Y(0),Z(24),INK,4)); a(_t(Y(0.4),Z(21.4),'wall (finished face)',9.5,INK,'start'))
    # furring rails S1, S2 behind the planks
    a(_r(Y(-1.5),Z(12.75),S*1.5,S*1.5,'#7A4A1E','#3E230B',1.1,'',.9)); a(_t(Y(-1.7),Z(12.0)+3,'S2',9,'#3E230B','end'))
    a(_r(Y(-1.5),Z(3.75),S*1.5,S*1.5,'#7A4A1E','#3E230B',1.1,'',.9)); a(_t(Y(-1.7),Z(3.0)+3,'S1',9,'#3E230B','end'))
    # block, rail, deck, hinge strip, leaf, cushion
    a(_r(Y(0),Z(BLK_Z1),S*BLK_D,S*BLK_H,BLKC,'#fff',1,'',.95)); a(_t(Y(BLK_D+.3),Z(7.0)+3,'back leg (RB20): a 2x2 leg of the base, on the floor',9.5,BLKC,'start',700))
    a(_r(Y(0),Z(DECK_U),S*RAIL_T,S*BR_H,RAILC,INK,1.3,'',1)); a(_t(Y(RAIL_T+.4),Z(BR_Z0+BR_H*.75)+3,'back rail (2x4)',9.5,INK,'start',700))
    a(_r(Y(0),Z(DECK_T),S*HS_Y0,S*.75,BRN,'#3E230B',1,'',.95)); a(_r(Y(HS_Y0),Z(DECK_T),S*HS_W,S*.75,RAILC,'#5A3A00',1.5,'',1)); a(_r(Y(HS_Y0),Z(DECK_U),S*HINGE_W,3.5,'#55595F','#222',1,'',1)); a(_r(Y(26),Z(DECK_U),S*.75,S*(DECK_U-.25),'#B07A2A','#5A3A00',1,'',.85))
    a(_t(Y(13),Z(PLAT+2.5)+3,'seat cushion',9.5,PUR,'middle')); a(_t(Y(26.9),Z(6),'leaf, hanging',9.5,'#5A3A00','start'))
    # the screws: the wall screws (horizontal, through the leg and the planks into S1 and S2); the leg is glued and pocket-screwed under the back rail
    for zz in (12.0,3.0): a(_l(Y(BLK_D+.6),Z(zz),Y(-1.2),Z(zz),RED,2.2))
    a(_t(Y(BLK_D+.8),Z(11.0)-5,'2 screws #8 x 3 into S2',9.5,RED,'start',700)); a(_t(Y(BLK_D+.8),Z(3.0)-5,'2 screws #8 x 3 into S1 (you unscrew these 4 to take the couch out)',9.5,RED,'start',700))
    a(_t(Y(1.8),Z(BR_Z0+.9)+3,'glued and pocket-screwed to the back rail',9.5,'#5A3A00','start',700))
    # the front rail (behind the hinge strip) and the post under it
    a(_r(Y(FR_Y-RAIL_T),Z(DECK_U),S*RAIL_T,S*BR_H,RAILC,INK,1.3,'',1)); a(_t(Y(FR_Y-RAIL_T)-3,Z(DECK_U-BR_H)+13,'front rail (2x4)',9.5,INK,'end',700))
    a(_r(Y(POST_Y[0]),Z(BR_Z0),S*(POST_Y[1]-POST_Y[0]),S*BR_Z0,'#B9BCC2',INK,1.2,'',.9)); a(_t(Y(POST_Y[0])-3,Z(8),'post 1 1/2 sq.',9.5,INK,'end'))
    a(_l(Y(0),Z(0)+12,Y(BLK_D),Z(0)+12,INK,1.2,'',_MK)); a(_t(Y(0.8),Z(0)+24,'1 1/2',9.5,INK,'middle',700))
    a(_t(Y(CB_Y1)+4,Z(13.7),'hinge strip 3/4 x 1 1/2 hardwood: the deck\'s front rim,',9.5,'#5A3A00','end',700)); a(_t(Y(CB_Y1)+4,Z(13.7)+11,'the hinge half is screwed up into it',9.5,'#5A3A00','end',700))
    a(_l(Y(25.3),Z(13.7)-9,Y(25.3),Z(DECK_U)+4,'#5A3A00',1,'3 2'))
    return '\n'.join(o)
def _plan5():
    S=6.5; OX=470; OY=410
    X=lambda x: OX+S*x; Y=lambda y: OY+S*y
    o=[]; a=o.append
    a(_t(OX,376,'3  From above, driver wall at the top (deck off)',13,INK,'start',700))
    a(_l(X(-1),Y(0),X(80),Y(0),INK,4))
    a(_r(X(42),Y(0),S*34,S*7,'#D8B79A',BRN,1.1,'',.6)); a(_r(X(BAT[0]),Y(BAT_Y[0]),S*21,S*10,'#F2B84B',AMB,1.2,'4 3',.35))
    # the gear box under the frame (the sides, the plate, the clear zone)
    a(_r(X(BOX_X0),Y(0),S*(BOX_X1-BOX_X0),S*BOX_D,'#D6B27A',INK,1.1,'',.5)); 
    a(_r(X(BOX_X0-LEFT_CLEAR),Y(0),S*LEFT_CLEAR,S*BOX_D,'none',RED,1.1,'4 3',1))
    a(_r(X(C0),Y(0),S*3,S*25,GRY,INK,1.1,'',.45))
    # frame: back rail and front rail the whole length, an end rail at each end, two cross rails, posts, blocks, the cleat
    a(_r(X(COUCH_X0),Y(0),S*COUCH_LEN,S*RAIL_T,RAILC,INK,1.2,'',.95)); a(_r(X(COUCH_X0),Y(FR_Y-RAIL_T),S*COUCH_LEN,S*RAIL_T,RAILC,INK,1.2,'',.95))
    for ex in END_X: a(_r(X(ex),Y(RAIL_T),S*RAIL_T,S*RAIL_SHORT,RAILC,INK,1.2,'',.95))
    for cx in CROSS_X: a(_r(X(cx),Y(RAIL_T),S*RAIL_T,S*RAIL_SHORT,RAILC,INK,1.2,'',.95))
    a(_r(X(CLEAT_X0),Y(CLEAT_Y0),S*CLEAT_T,S*(CLEAT_Y1-CLEAT_Y0),'#8A6B4D','#3E230B',1.1,'',.9))
    for px in POST_X: a(_r(X(px),Y(POST_Y[0]),S*POST,S*(POST_Y[1]-POST_Y[0]),'#B9BCC2',INK,1.4,'',1))
    for bx in BLK_X: a(_r(X(bx-BLK_W/2),Y(0),S*BLK_W,S*BLK_D,BLKC,'#fff',1,'',.95))
    # the hinge strip is part of the deck (the deck is off in this view), so it is dashed; the five hinge halves under it
    a(_r(X(COUCH_X0),Y(HS_Y0),S*COUCH_LEN,S*HS_W,RAILC,'#5A3A00',1.4,'5 3',.35)); a(_t(X(COUCH_X0+COUCH_LEN/2),Y(CB_Y1)+11,f'hinge strip (in the deck, {fr8(HS_W)} wide), hinges under it',8.5,'#5A3A00','middle',700))
    for hc in HINGE_C: a(_r(X(hc-HINGE_L/2),Y(HS_Y0),S*HINGE_L,S*HINGE_W,'#55595F','#222',1,'',.85))
    for lx0,lx1,ly0,ly1 in LEDGES: a(_r(X(lx0),Y(ly0),S*(lx1-lx0),S*(ly1-ly0),'#C9A263','#5A3A00',.9,'',.75))
    a(_r(X(FSLOT_X0),Y(FSLOT_Y0),S*FSLOT_L,S*FSLOT_W,'#2B2D31','#2B2D31',1,'',.85))
    a(_r(X(LID_X0),Y(LID_Y0),S*(LID_X1-LID_X0),S*(LID_Y1-LID_Y0),'none',RED,1.8,'4 2',1)); a(_t(X((LID_X0+LID_X1)/2),Y(LID_Y1)-5,'opening for the gear lid (a handhold)',8.5,RED,'middle',700))
    a(_t(X(COUCH_X0+COUCH_LEN/2),Y(CB_Y1)+24,'frame: back and front rails, 2 end rails, 2 cross rails, 3 posts',9.5,INK,'middle',700))
    a(_l(X(0),Y(CB_Y1)+40,X(BLK_X[0]),Y(CB_Y1)+40,BLKC,1,'',_MK)); a(_t(X(BLK_X[0])+4,Y(CB_Y1)+44,f'back legs at {BLK_X[0]:g}, {BLK_X[1]:g} (if needed) and {BLK_X[2]:g} in from the back mark',9.5,BLKC,'start',700))
    a(_t(X(C0)+4,Y(CLEAT_Y1)+11,'cleat on the closet panel',9,'#5A3A00','end',700))
    a(_r(X(BB_X0),Y(BB_Y0),S*BB_T,S*(BB_Y1-BB_Y0),'#C9A263','#5A3A00',1.4,'',.55)); a(_t(X(BB_X0)-3,Y(BB_Y1)+11,'backboard (in the deck)',8.5,'#5A3A00','start',700))
    return '\n'.join(o)
def _detail5():
    """two details: the east end of the frame on the cleat (a section from the aisle, looking at the wall) and the front edge (a section from the side); both cut off below 10 in up"""
    o = []; a = o.append
    GLU = '#D4A017'
    a(_t(40, 806, '4  Two details: the east end on the closet\'s cleat, and the front edge at the hinge strip', 13, INK, 'start', 700))
    # --- (a) the cleat, a section across the deck's depth looking at the wall (x to the right) ---
    S = 26.0; FLY = 1190
    X = lambda x: 150 + S * (x - 69.5); Z = lambda z: FLY - S * (z - 10)
    a(_t(60, 832, 'the east end, from the aisle (section through the notch)', 12, '#5F5E5A', 'start'))
    a(_r(X(C0), Z(22.6), S * CLOSET_PANEL_T, S * 12.6, GRY, INK, 1.2, '', .6)); a(_t(X(C0) - 8, Z(22.6) - 6, 'closet side panel: 1/2 ply', 10, INK, 'start', 700))
    a(_r(X(C0 + CLOSET_PANEL_T), Z(22.6), S * 1.6, S * 12.6, 'none', GRY, 1, '4 3', 1)); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(20.0), 'inside the closet:', 9, INK, 'start', 400)); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(20.0) + 11, 'the 3rd drawer\'s slide', 9, INK, 'start', 400)); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(20.0) + 22, 'screws to this face', 9, INK, 'start', 400))
    a(_r(X(BOX_X1 - BOX_T), Z(BOX_ZB), S * BOX_T, S * (BOX_ZB - 10), PLY, INK, 1.2, '', 1)); a(_r(X(BOX_X1 - 4.5), Z(BOX_ZT), S * 4.5, S * BOX_T, '#D6B27A', INK, 1.2, '', 1))
    a(_t(X(BOX_X1 - 2.2), Z(BOX_ZT) + 14 + 12, 'gear box plate', 9.5, INK, 'middle', 700))
    a(_r(X(BRKR['x0']), Z(BOX_ZT + BRKR['h']), S * (BRKR['x1'] - BRKR['x0']), S * BRKR['h'], '#9C4FD0', INK, 1.1, '3 2', .5)); a(_t(X(BRKR['x0']) - 3, Z(BOX_ZT + BRKR['h'] / 2) + 3, '100 A breaker', 9.5, INK, 'end', 700))
    a(_r(X(CLEAT_X0), Z(CLEAT_Z0 + CLEAT_NOTCH_H), S * CLEAT_T, S * CLEAT_NOTCH_H, 'none', '#5A3A00', 1.2, '3 2', 1)); a(_r(X(CLEAT_X0), Z(CLEAT_Z1), S * CLEAT_T, S * (CLEAT_H - CLEAT_NOTCH_H), RAILC, '#5A3A00', 1.6, '', 1)); a(_t(X(C0) + S * 2.2, Z(CLEAT_Z1) + 2, 'cleat 3/4 x 1 (cut here: 1/2 tall)', 10, INK, 'start', 700))
    a(_r(X(C0 - RAIL_T), Z(DECK_U), S * RAIL_T, S * BR_H, '#B9BCC2', INK, 1.3, '', .95)); a(_t(X(C0 - RAIL_T) - 4, Z(DECK_U) + 14, 'east end rail (2x4)', 10, INK, 'end', 700))
    a(_r(X(LID_X1), Z(DECK_T), S * (C0 - LID_X1), S * .75, BRN, '#3E230B', 1.2, '', .95)); a(_t(X(LID_X1) - 4, Z(DECK_T) - 4, 'deck (east strip)', 9.5, INK, 'end'))
    a(_r(X(C0 - .75) + S * .75 / 2 - S * .19, Z(CLEAT_Z1 + .5), S * .38, S * 1, '#C9A263', INK, 1, '', 1)); a(_t(X(C0 - .375) - S * .7, Z(CLEAT_Z1 + .5) + 14, 'dowel', 9.5, RED, 'end', 700))
    a(_l(X(C0 - .75), Z(CLEAT_Z0 + .5), X(C0 + .5), Z(CLEAT_Z0 + .5), RED, 2.4, '5 3')); a(f'<circle cx="{X(C0-.75):.1f}" cy="{Z(CLEAT_Z0+.5):.1f}" r="3.2" fill="{RED}"/>'); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(CLEAT_Z0 + .5) + 4, f'{CLEAT_SCREWS} screws #8 x 1 (not in the notch) + glue:', 9.5, RED, 'start', 700)); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(CLEAT_Z0 + .5) + 16, '1/4 in into the panel, 1/4 in short of this face', 9.5, RED, 'start', 400))
    a(_l(X(BRKR['x0'] + .6), Z(CLEAT_Z0 + CLEAT_NOTCH_H), X(BRKR['x0'] + .6), Z(BOX_ZT + BRKR['h']), GRN, 1.8, '', _MK)); a(_t(X(BRKR['x0'] + .6) - 5, Z(BOX_ZT + BRKR['h'] + CLEAT_NOTCH_CLEAR / 2) + 3, f'{fr8(CLEAT_NOTCH_CLEAR)} in of air', 9.5, GRN, 'end', 700))
    # --- (b) the front edge, a section from the side, large (the post is cut off at 10 in up) ---
    S4 = 26.0; OX4 = 520
    Y4 = lambda y: OX4 + S4 * (y - 20); Z4 = lambda z: FLY - S4 * (z - 10)
    a(_t(OX4 - 20, 832, 'the front edge (section from the side)', 12, '#5F5E5A', 'start'))
    a(_r(Y4(20), Z4(DECK_T), S4 * (HS_Y0 - 20), S4 * .75, BRN, '#3E230B', 1.2, '', .95)); a(_t(Y4(20.2), Z4(DECK_T) - 4, 'deck 3/4', 9.5, INK, 'start', 700))
    a(_r(Y4(HS_Y0), Z4(DECK_T), S4 * HS_W, S4 * .75, RAILC, '#5A3A00', 1.8, '', 1)); a(_l(Y4(HS_Y0), Z4(DECK_U), Y4(HS_Y0), Z4(DECK_T), GLU, 3.2))
    a(_t(Y4(26) + 6, Z4(DECK_T) - 4, 'hinge strip 3/4 x 1 1/2', 10, '#5A3A00', 'start', 700))
    a(_r(Y4(HS_Y0), Z4(DECK_U), S4 * HINGE_W, S4 * .12, '#55595F', '#222', 1, '', 1)); a(f'<circle cx="{Y4(26):.1f}" cy="{Z4(DECK_U - .12):.1f}" r="{S4 * .17:.1f}" fill="#55595F" stroke="#222" stroke-width="1"/>')
    a(_r(Y4(26.12), Z4(DECK_U - .12), S4 * .75, S4 * 6, '#B07A2A', '#5A3A00', 1.2, '', .85)); a(_t(Y4(26.95) + 4, Z4(DECK_U - 3), 'leaf (hangs)', 9.5, '#5A3A00', 'start', 700))
    a(_r(Y4(FR_Y - RAIL_T), Z4(DECK_U), S4 * RAIL_T, S4 * BR_H, '#B9BCC2', INK, 1.5, '', 1)); a(_t(Y4(FR_Y - RAIL_T) - 4, Z4(DECK_U - BR_H / 2) + 4, 'front rail 2x4', 10, INK, 'end', 700)); a(_l(Y4(FR_Y - RAIL_T), Z4(DECK_U), Y4(FR_Y), Z4(DECK_U), GLU, 3.2))
    a(_r(Y4(POST_Y[0]), Z4(BR_Z0), S4 * (POST_Y[1] - POST_Y[0]), S4 * (BR_Z0 - 10), '#B9BCC2', INK, 1.3, '', .9)); a(_t(Y4(POST_Y[0]) - 4, Z4(BR_Z0 - 3), 'post, flush under the rail', 10, INK, 'end', 700))
    a(_l(Y4((FR_Y - RAIL_T + FR_Y) / 2), Z4(BR_Z0 + 1.4), Y4((FR_Y - RAIL_T + FR_Y) / 2), Z4(DECK_T) + 2, RED, 2.4)); a(f'<circle cx="{Y4((FR_Y-RAIL_T+FR_Y)/2):.1f}" cy="{Z4(BR_Z0+1.4):.1f}" r="3.2" fill="{RED}"/>')
    for i, tx in enumerate(['The front rail (2x4) stands 1 1/2 in back', 'from the front edge: the front 1 1/2 in of', 'the deck is the hardwood hinge strip (glued', 'edge to edge, and screwed); its hinge', 'halves screw up into it. The rail is glued', 'and screwed up into the deck plywood', '(#8 x 1 1/4 in every 8 in) and runs the', 'whole 69 in, right behind the strip, so', 'there is no unsupported span at the edge.']):
        a(_t(770, 1070 + 14 * i, tx, 10.5, INK, 'start', 400))
    return '\n'.join(o)
def _bb5():
    S=14.0; OX=90; TOP=1285
    Y=lambda y: OX+S*y; Z=lambda z: TOP+S*(BB_Z1+1-z)
    o=[]; a=o.append
    a(_t(40,1250,'5  The backboard (half moon) seen from the rear doors: the wall on the left, the aisle on the right',13,INK,'start',700))
    a(_l(Y(0),Z(BB_Z1+1),Y(0),Z(16),INK,4))
    a(_r(Y(0),Z(DECK_U),S*RAIL_T,S*BR_H,RAILC,INK,1.2,'',1)); a(_r(Y(RAIL_T),Z(DECK_U),S*RAIL_SHORT,S*BR_H,RAILC,INK,1.3,'',1)); a(_r(Y(FR_Y-RAIL_T),Z(DECK_U),S*RAIL_T,S*BR_H,RAILC,INK,1.2,'',1))
    a(_t(Y(CB_Y1)+8,Z(DECK_U-BR_H/2)+3,'west end rail 2x4 (its rear face)',9.5,INK,'start',700)); a(_t(Y(CB_Y1)+8,Z(DECK_U-BR_H/2)+16,'the back and front rails end beside it',9.5,INK,'start'))
    a(_r(Y(0),Z(DECK_T),S*HS_Y0,S*.75,BRN,'#3E230B',1,'',.95)); a(_r(Y(HS_Y0),Z(DECK_T),S*HS_W,S*.75,RAILC,'#5A3A00',1.3,'',1)); a(_t(Y(CB_Y1)+8,Z(DECK_T)+3,'deck, 3/4 (the hinge strip is its front rim)',9.5,INK,'start'))
    a(_l(Y(0),Z(SEAT_T),Y(CB_Y1),Z(SEAT_T),PUR,1.3,'5 3')); a(_t(Y(CB_Y1)+8,Z(SEAT_T)+3,f'seat cushion top, {SEAT_T:g} up',9.5,PUR,'start'))
    n=36; pts=[(BB_CY+BB_R*_m.cos(_m.pi*i/n),BB_Z0+BB_R*_m.sin(_m.pi*i/n)) for i in range(n+1)]
    a('<polygon points="'+' '.join(f'{Y(y):.1f},{Z(z):.1f}' for y,z in pts)+'" fill="#C9A263" fill-opacity=".8" stroke="#5A3A00" stroke-width="1.8"/>')
    a(_t(Y(BB_CY),Z(23.6),'backboard: 3/4 plywood,',11,'#5A3A00','middle',700)); a(_t(Y(BB_CY),Z(23.6)+14,'a half disc',11,'#5A3A00','middle',700))
    for py in BB_PLATE_Y:      # the two mending plates on this (the rear) face, straddling the joint with the rail
        a(_r(Y(py-BB_PLATE_W/2),Z(BB_PLATE_Z1),S*BB_PLATE_W,S*BB_PLATE_L,'#B9BCC2',INK,1.2,'',.95))
        for zz in (BB_PLATE_Z0+.75,BB_PLATE_Z0+1.75,BB_PLATE_Z1-1.75,BB_PLATE_Z1-.75): a(f'<circle cx="{Y(py):.1f}" cy="{Z(zz):.1f}" r="2.4" fill="{INK}"/>')
    a(_t(Y(BB_PLATE_Y[0]),Z(BB_PLATE_Z1)-6,'mending plate',9,INK,'middle',700))
    a(_l(Y(0),Z(BR_Z0)+22,Y(BB_Y1),Z(BR_Z0)+22,RED,1.4,'',_MK)); a(_t(Y(BB_CY),Z(BR_Z0)+38,f'{fr8(BB_Y1-BB_Y0)} wide: the whole depth of the deck, wall to front edge',10,RED,'middle',700))
    a(_l(Y(BB_CY),Z(BB_Z0),Y(BB_CY),Z(BB_Z1),RED,1.4,'',_MK)); a(_t(Y(BB_CY)-6,Z(BB_Z1)+16,f'{fr8(BB_R)} high at the middle ({fr8(BB_Z1)} up)',10,RED,'end',700))
    a(_l(Y(BB_CY+3.5),Z(SEAT_T),Y(BB_CY+3.5),Z(BB_Z1),'#2F5E3F',1.4,'',_MK)); a(_t(Y(BB_CY+4.2),Z((SEAT_T+BB_Z1)/2)+3,f'{fr8(BB_ABOVE)} in over the cushion: the pillow stops here',10,'#2F5E3F','start',700))
    for i,tx in enumerate(['user, 2026-11-30: "the backboard is half moon and prevents a pillow from falling between the couch and back door".',
        'Stands on the deck at its rear end (5 to 5 3/4 in along), flat edge down, over the west end rail. Glued to the deck with waterproof glue,',
        'and held by two flat steel mending plates (1 1/2 x 6 in, #8 x 5/8 screws) on this rear face: two screws into the plywood, two into the rail.',
        'The seat and back cushions end against its other face (they are 3/4 in shorter). Its size and fixing are my suggestion; the handholds',
        'you will cut under it are not drawn (where and how big were not given).']): a(_t(40,1612+15*i,tx,10.5,INK,'start',400))
    return '\n'.join(o)
_PARTS5=[
 ('1','Back rail','2x4 pine (1 1/2 x 3 1/2 in actual), on edge; user, 2026-12-02: "for the front and back rail and sides I\'ll use 2x4"',f'{fr8(COUCH_LEN)} long','1',f'full length, {fr8(BR_Z0)} to {fr8(DECK_U)} in up, against the wall on the back legs (5 to 74 in along)'),
 ('2','Front rail','2x4 pine (1 1/2 x 3 1/2 in actual), on edge',f'{fr8(COUCH_LEN)} long','1',f'under the deck, the whole length, its front face {fr8(FR_Y)} in out from the wall: {fr8(HS_W)} in behind the deck\'s front edge (behind the hinge strip); it runs over the box and carries the strip'),
 ('3','End rails and cross rails','2x4 pine (1 1/2 x 3 1/2 in actual), on edge',f'{fr8(RAIL_SHORT)} long','4',f'between the back and front rails (1 1/2 + 21 1/2 + 1 1/2 = 24 1/2): an end rail at each end (x = {COUCH_X0} to {fr16(COUCH_X0+RAIL_T)} and {fr16(END_X[1])} to {fr16(C0)}) and a cross rail at {CROSS_X[0]:g} and {CROSS_X[1]:g} in along the wall ({CROSS_X[0]-COUCH_X0:g} and {CROSS_X[1]-COUCH_X0:g} in from the west end of the board; measured to each rail\'s west face), each 1 1/2 in thick (the lid\'s opening, 50 to 72 1/2 along the wall (45 to 67 1/2 from the deck\'s west end), is between the second and the east end); glue and two #8 x 3 in screws at each end (or pocket screws); the east end rail rests on the cleat (part 8), which is under its east half'),
 ('4','Posts','1 1/2 x 1 1/2 in hardwood, with a 3/8-16 T-nut and a heavy-duty 3/8-16 leveling foot',f'{fr8(BR_Z0-1)} long','3',f'under the front rail, at the west front corner ({POST_X[0]} to {fr16(POST_X[0]+POST)} in), at {fr16(POST_X[1])} to {fr16(POST_X[1]+POST)}, just west of the kept-clear zone beside the box, and (user, 2026-12-01: "Put another leg in front corner of the couch where the gear box is") at the east front corner, {fr16(POST_X[2])} to {fr16(POST_X[2]+POST)} in along, just west of the closet cleat and in front of the gear box (its front edge is {fr8(POST_Y[0]-BOX_D)} in behind the post); glued to the rail\'s bottom edge and fixed with two pocket-hole screws (#8 x 1 1/4 in, drilled up from the post\'s back face; my suggestion), a permanent joint: the posts are not removable legs, only their feet turn; each stands directly under the rail, flush with its faces ({fr8(POST_Y[0])} to {fr8(POST_Y[1])} out; user, 2026-12-04: "don\'t extend them out for chairs under"; lawn chair storage left the plan, user, 2026-12-07); the foot adds about 1 in and screws out a little more to level. The first two are {fr16(POST_X[1]-POST_X[0]-POST)} in apart clear.'),
 ('5','Back legs (RB20, the old wall blocks)','2x2 (1 1/2 x 1 1/2 in actual) hardwood, with a 3/8-16 T-nut and a heavy-duty 3/8-16 leveling foot',f'{fr8(BR_Z0-1)} long','3 (the middle one if needed)',f'user, 2026-12-01: "the three wall blocks are what I mean, instead of wall blocks, they\'ll be legs that I will screw into the furring strip on the wall. I\'ll unscrew it if the couch needs to be removed". Under the back rail at {BLK_X[0]}, {BLK_X[1]} (if needed) and {BLK_X[2]} in from the back mark (centers; the rear one is 3 in in from the rear end of the couch, at 5), against the wall, glued to the rail\'s bottom edge and fixed with two pocket-hole screws each (#8 x 1 1/4 in, drilled up from the leg\'s aisle face; the same as the posts); they are part of the base and lift out with it. Each stands on its foot (the foot adds about 1 in) and is screwed through the planks into the furring rails S1 (3 up) and S2 (12 up) with 4 #8 x 3 in screws (HW1): that is what attaches the base to the van and stops it moving, and you unscrew them to take the couch out; the one at 41 is 40 1/4 to 41 3/4 in, clear of the box\'s kept-clear zone ({fr8(BOX_X0-LEFT_CLEAR)} to {fr8(BOX_X0)}); the lawn chairs sit 1 1/2 in off the wall to clear them'),
 ('6','Dowels','3/8 x 1 in','','2',f'two glued into the top of the cleat (at 6 and 18 in out from the wall), standing 1/2 in proud; each fits a 3/8 in hole, 3/4 in deep, in the underside of the east end rail, so the east end cannot slide (the back legs are screwed to the wall, so they need none)'),
 ('7','Deck',f'3/4 in plywood, {COUCH_LEN} x {fr8(HS_Y0)}, with the hinge strip (7b) in front of it, so {COUCH_LEN} x 26 overall (the leaf hangs from the strip, diagrams C2 and C3)',f'{COUCH_LEN} x {fr8(HS_Y0)} plywood, with a {fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)} opening','4 pieces',f'four plywood pieces round the opening for the gear lid (diagram C4): the west part ({COUCH_X0} to {fr16(LID_X0)} in along), the east strip ({fr16(LID_X1)} to {C0}, 1 1/2 in wide), a strip behind the opening (0 to {fr16(LID_Y0)} out) and a piece in front of it ({fr16(LID_Y1)} to {fr8(HS_Y0)} out, which is what the hinge strip (7b) is glued to over the opening); the lid rests on four ledges (7c); glued and screwed down to the rails (#8 x 1 1/4 in every 8 in), so the deck, the rails and the posts are ONE permanent piece (user, 2026-11-30: "the deck can be put on permanent to the legs") that lifts out together once the leaf and the lid are off (about 45 lb: two people, one hand in the handhold under the rear backboard, part 9, the other in the opening; the leaf with its legs is about 33 lb more, the lid about 10)'),
 ('7b','Hinge strip','3/4 x 1 1/2 in hardwood (maple or oak), a straight board',f'{COUCH_LEN} long','1',f'the front rim of the deck (user, 2026-11-30: "Add a blocking strip under the deck edge for the hinges"; asked whether it goes under the deck, which lowers the hinge line and shortens the leaf, or into the deck edge, the answer was into the deck edge, so the hinge line and the 19 1/2 in leaf do not change): glued edge to edge to the plywood along {fr8(HS_Y0)} in out from the wall with waterproof glue and {len(HS_SCREW_X)} #8 x 2 1/2 in screws driven back through its front face into the plywood edge in the gaps between the hinge halves (HW33; user, 2026-12-02: no biscuit joiner), flush with the plywood top and bottom, so the deck is 26 deep again; the five hinge halves (about 1 1/2 in wide) are screwed to its underside with #8 x 5/8 in screws in pilot holes, into solid hardwood; it lifts out with the deck. The front rail (part 2) runs the whole length right behind it, so there is no unsupported span'),
 ('7c','Lid ledges','3/4 x 1 1/2 in hardwood',f'two {fr8(LID_X1-LID_X0+LEDGE_T)} long (back and front), two {fr8(LID_Y1-LID_Y0-2*LEDGE_T)} long (sides)','4',f'the loose lid rests on them all round (my addition, 2026-11-30: with the rail across the old cabinet and the tray lip gone, nothing under the deck carried the lid). The opening ({fr16(LID_X0)} to {fr16(LID_X1)} along the wall, {fr16(LID_X0-COUCH_X0)} to {fr16(LID_X1-COUCH_X0)} from the deck\'s west end, {fr16(LID_Y0)} to {fr16(LID_Y1)} out) starts exactly at the back rail\'s front face and ends at the east end rail\'s west face, because the rails are 2x4 (user, 2026-12-02): so the BACK and EAST ledges stand on edge against those faces ({fr8(LEDGE_T)} in proud into the opening, {fr8(LEDGE_W)} tall, glued and screwed into the rail with #8 x 1 1/2 in every 6 in, HW34), and the FRONT and WEST ledges lie flat under the plywood, centered on the opening\'s edges ({fr8(LEDGE_T)} in under it and {fr8(LEDGE_T)} in into the opening, #8 x 1 1/4 in every 6 in up from below); they clear the first cross rail and the front rail. The lid is {fr16(LID_X1-LID_X0-.25)} x {fr16(LID_Y1-LID_Y0-.25)}'),
 ('8','Cleat on the closet panel','3/4 x 1 in hardwood',f'{fr8(CLEAT_Y1)} long','1',f'on the closet\'s west face ({fr8(CLEAT_X0)} to {fr8(C0)} in), its top {fr8(CLEAT_Z1)} in up (the rails\' underside), {fr8(CLEAT_Y0)} to {fr8(CLEAT_Y1)} out: the east end rail, and the east ends of the back and front rails, rest on it; two dowels in its top. 3/4 x 1, not 1 1/2: the 100 A breaker reaches {fr8(BOX_ZT+BRKR["h"])} up and the cleat\'s underside is {fr8(CLEAT_Z0)}, so a NOTCH {fr8(CLEAT_NOTCH_H)} deep is cut in its lower edge over the breaker, {fr8(CLEAT_NOTCH_Y0)} to {fr8(CLEAT_NOTCH_Y1)} in from the wall end (user, 2026-12-12: "notch the cleat over the breaker"; the size is mine; drawing 6): {fr8(CLEAT_NOTCH_CLEAR)} in of air over the breaker, {fr8(CLEAT_H-CLEAT_NOTCH_H)} in of cleat left over it. Fixed to the closet\'s panel with waterproof glue and {CLEAT_SCREWS} #8 x 1 in screws {fr8(CLEAT_SCREW_PITCH)} in apart, the first {fr8(CLEAT_SCREW_YS[0])} in from the wall end and none in the notch (countersunk, in pilot holes, staggered 1/4 in up and down): the closet\'s panel is {fr8(CLOSET_PANEL_T)} in plywood (user, 2026-11-30), so they go only 1/4 in into it and stop 1/4 in short of its inside face. Behind the panel is the side of the closet\'s third drawer from the floor; its slides screw to the inside face, so if a cleat screw lands on a slide screw shift it 1 in. Rough hand figure: {CLEAT_SCREWS} screws at about {CLEAT_SCREW_LB} lb each carry only about {CLEAT_SCREWS*CLEAT_SCREW_LB} lb against a worst case of about {CLEAT_LOAD_LB} lb on the east end, so the GLUE (about {CLEAT_GLUE_SQIN:g} sq in of glue line) is what holds it: clamp it while it dries, then test it with a person on the end of the couch; if you want more margin, a third post under the east end rail is the simplest'),
 ('9','Handholds','none cut in the deck','','','(user, 2026-11-30: "I don\'t need the hand slot. I will have a piece of plywood at the end by the back door that will be like a backboard for the couch and the hand slots will be under that.") the 1 1/2 x 5 in hand slot in the deck is gone. To lift the base out, one hand goes in the handhold under the backboard (part 10; the handholds you will cut under it are not drawn: where and how big were not given) and the other in the gear lid opening. Until they are cut, lift by the lid opening and the rear end of the frame'),
 ('10','Backboard (half moon, RB19)','3/4 in plywood, a half disc',f'{fr8(BB_Y1-BB_Y0)} wide x {fr8(BB_R)} high','1',f'user, 2026-11-30: "the backboard is half moon and prevents a pillow from falling between the couch and back door". It stands on the deck at its rear end ({fr8(BB_X0)} to {fr8(BB_X1)} in along, over the west end rail), flat edge down, as wide as the deck: {fr8(BB_Z1)} in up at the middle, {fr8(BB_ABOVE)} in over the seat cushion. Glued to the deck and held by two flat steel mending plates (1 1/2 x 6 in, HW24) on its rear face; the cushions end against its front face. Size, place and fixing are my suggestion (diagram 5)'),
 ('11','Hardware','','','','all the sizes and counts are in the hardware table of diagram C6 (HW1 to HW25): the #8 screws (1 1/4, 1 5/8, 2, 2 1/2, 3 in and 5/8 for the hinges), the dowels, the T-nuts and feet, the hinges and pins, the leg pivots and feet, the leaf catches, the hold-down straps'),
]
_STEPS5=[
 f'<b>Make the three back legs (RB20).</b> Cut a 2x2 into three {fr8(BR_Z0-1)} in legs (a stop block on the saw keeps them identical; check each is square), drill a 7/16 in hole in the bottom end of each (match the T-nut\'s barrel), tap in a 3/8-16 T-nut, screw in a heavy-duty 3/8-16 leveling foot (it adds about 1 in) and seal the wood, exactly like the front posts. The one at {BLK_X[1]} in is the one you said "maybe, if needed": cut it, but fit it only if the frame feels springy. They go under the back rail while you build the frame (the ladder step below), and the base is screwed to the wall through them when it is set in place.',
 f'<b>Cut the notch and fix the cleat to the closet\'s west face:</b> first cut a notch {fr8(CLEAT_NOTCH_H)} in deep in the cleat\'s lower edge, {fr8(CLEAT_NOTCH_Y0)} to {fr8(CLEAT_NOTCH_Y1)} in from the wall end (drawing 6), so it passes {fr8(CLEAT_NOTCH_CLEAR)} in over the breaker. The cleat is 3/4 x 1 x {fr8(CLEAT_Y1)} in, its top {fr8(CLEAT_Z1)} in up, level, flush with the wall end; waterproof glue and {CLEAT_SCREWS} #8 x 1 in screws {fr8(CLEAT_SCREW_PITCH)} in apart (the first {fr8(CLEAT_SCREW_YS[0])} in out from the wall, none in the notch, countersunk, in pilot holes, staggered 1/4 in up and down) into the closet\'s side panel: it is 1/2 in plywood, so they go only 1/4 in into it and stop 1/4 in short of its inside face, where the third drawer\'s slides are screwed (if a cleat screw lands on a slide screw, shift it 1 in). Then glue a 3/8 in dowel into its top at 6 and 18 in out from the wall. The gear box and its 100 A breaker are underneath: the cleat\'s underside is {fr8(CLEAT_Z0)} up and the breaker reaches {fr8(BOX_ZT+BRKR["h"])}, so the notch\'s ceiling ({fr8(CLEAT_Z0+CLEAT_NOTCH_H)} up) clears it by {fr8(CLEAT_NOTCH_CLEAR)} in.',
 f'<b>Build the frame on the bench as a ladder:</b> lay the back rail and the front rail ({fr8(COUCH_LEN)} long) parallel, {fr8(FR_Y)} in out to out, and between them glue and screw the two end rails (at {COUCH_X0} and {fr16(END_X[1])}) and the two cross rails (at {CROSS_X[0]:g} and {CROSS_X[1]:g} in along the wall, which is {CROSS_X[0]-COUCH_X0:g} and {CROSS_X[1]-COUCH_X0:g} in from the west end of the board), all 2x4 on edge (1 1/2 x 3 1/2 in; the four short rails are {fr8(RAIL_SHORT)} long) with the tops flush; two #8 x 3 in screws at each end of each. Check the diagonals match. The front rail stands {fr8(HS_W)} in back from where the deck\'s front edge will be (its front face is {fr8(FR_Y)} in out from the wall), so the hinge halves lie on bare deck. Glue the three posts to the front rail (at {POST_X[0]:g}, {POST_X[1]:g} and {POST_X[2]:g} in along, {fr8(POST_Y[1]-FR_Y)} in proud of its face) and the three back legs to the back rail (flush with the wall face, at {BLK_X[0]}, {BLK_X[1]} and {BLK_X[2]} in), each with two pocket-hole screws (#8 x 1 1/4 in, fine thread) drilled up from the leg\'s aisle face; screw the feet in so each leg and foot is about {fr8(BR_Z0)} in to start.',
 f'<b>Cut the lid opening, glue the lid ledges and the hinge strip on, and put the deck on.</b> Cut the deck plywood in four pieces round the opening for the gear lid ({fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)} in, diagram C4). <b>Fix the four lid ledges (7c):</b> the front and west ones lie flat under the plywood, centered on the opening\'s edges (3/4 in under the plywood, 3/4 in into the opening), #8 x 1 1/4 in screws every 6 in up from below, in pilot holes; the back and east ones stand on edge against the faces of the back rail and the east end rail (the opening\'s edges are those faces since the rails are 2x4), 3/4 in proud, tops flush with the rails\' tops, glued and screwed into the rail with #8 x 1 1/2 in every 6 in (HW34). <b>Glue the hinge strip (7b) to the front edge of the plywood:</b> glue and clamp it flush top and bottom and wipe the squeeze-out off the underside before it sets, then drive the {len(HS_SCREW_X)} #8 x 2 1/2 in screws (HW33) straight back through its front face into the plywood edge, in the gaps between the hinge halves (pilot holes, countersunk); the deck is now {COUCH_LEN} x 26 overall. Lay it on the ladder (its front rail right behind the strip), glue and screw it down (#8 x 1 1/4 in every 8 in). Let the glue set a day.',
 f'<b>Make the backboard and glue it on (part 10):</b> from 3/4 in plywood mark a 26 in line and a 13 in radius from its middle with a pencil on a string, cut the half disc with a jigsaw, sand and seal the edges. Stand it on the deck at its rear end ({fr8(BB_X0)} to {fr8(BB_X1)} in along, right over the west end rail, its rear face flush with the deck\'s end), with waterproof glue under its flat edge, and screw the two mending plates (1 1/2 x 6 in) on its rear face at {BB_PLATE_Y[0]:g} and {BB_PLATE_Y[1]:g} in out from the wall: two #8 x 5/8 screws into the plywood above the deck and two into the rail\'s face below it, in pilot holes. Check it is square to the deck; the cushions will end against its front face. Nothing shows on the cushion side.',
 f'<b>Lift the frame in and screw the back legs to the wall:</b> the three back legs go on the floor against the wall (centers at {BLK_X[0]}, {BLK_X[1]} and {BLK_X[2]} in), the east end onto the cleat (its two dowels into the holes in the east end rail), the front posts on the floor. Adjust the feet until the tops of the rails are level (a level on the front rail and a straightedge from the front rail to the cleat). Then screw each back leg to the wall (user, 2026-12-01: "legs that I will screw into the furring strip on the wall"): in pilot holes, two #8 x 3 in screws into S1 (3 up) and two into S2 (12 up) through the leg and the 3/8 in planks, 1/2 in either side of the leg\'s middle, heads below the leg\'s face. The furring rails are glued to the steel only at their dots (S1 at 6 and 17 3/4, S2 at 15 and 40: the legs at 8 and 20 are close to S1\'s dots, the one at 41 to S2\'s at 40), so tighten the screws until the leg is snug and does not pull the rail off the wall. Check the gear box underneath: nothing of the frame may touch it (the deck is 3 1/4 in over its tallest unit), and nothing may stand in the kept-clear zone on its west side.',
 '<b>Fit the dowels:</b> glue a 3/8 x 1 in dowel into the top of the cleat at 6 and 18 in out from the wall, and drill matching 3/8 in holes, 3/4 in deep, in the underside of the east end rail (best done with the base lifted a little and the dowel tips painted). The east end then cannot slide; the back is held by the back legs\' wall screws and the front stands on its two posts.',
 '<b>Try it in place:</b> lift the gear lid out and put it back: it must sit flat on its four ledges, flush with the deck, and not rock. Then put a person on the front edge of the deck over the box (the middle of the lid\'s front side, the longest span between a post and the cleat is about 31 in): it should feel solid, with no more than about 1/16 in of give. If it springs more, glue a second 2x4 rail under the deck beside the first.',
 '<b>To take the couch out:</b> unscrew the back legs from the wall (the 4 screws in each, 12 with all three legs; the holes in S1 and S2 stay), take the cushions off, loosen the collar on each of the two hinge rods, pull the long rod out toward the rear doors and the short rod out toward the closet, then lift the leaf off its hinges (about 33 lb with its legs: one person can, two is easier), and lift the gear lid out of its opening. Then two people lift the whole frame straight up off the cleat\'s dowels, one with a hand in the handhold under the backboard (the handholds are not drawn) and the other in the opening the lid left (about 45 lb), and carry it out end first through the rear doors (its cross-section is about 26 x 20 1/2 in, 33 1/2 in high at the middle of the half-moon backboard). Everything else, the gear box, the gear, the battery, the cleat and the furring rails, stays. To put it back, lower the frame so the dowels find their holes and the back legs stand against the wall, screw the legs to the wall again, set the lid in its opening, then hang the leaf on its hinges and push the two rods in (and clamp their collars).',
]
def _wrap5(s, n):
    """split a sentence into lines of at most n characters"""
    import re
    s = re.sub(r'(\d) (\d+/\d+)', '\\1\u00a0\\2', s)      # keep a mixed number on one line
    out, cur = [], ''
    for w in s.split(' '):
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + ([cur] if cur else [])
def _cleat5():
    """6: the cleat's notch over the breaker (user, 2026-12-12: 'notch the cleat over the breaker', 'show me how this would work'; the size of the notch is mine): the whole cleat seen from the room with its notch, screws and dowels, a close-up of the notch over the breaker, and how to cut it"""
    o = []; a = o.append
    T0 = 1700
    a(_t(40, T0 + 24, '6  The cleat with its notch over the 100 A breaker (user, 2026-12-12: "notch the cleat over the breaker"; the size of the notch is my suggestion)', 13, INK, 'start', 700))
    # --- (a) the whole cleat seen from the room, the wall end on the left ---
    S = 29.0; OX = 90; A = T0 + 214
    Y = lambda y: OX + S * y; Z = lambda z: A - S * (z - 12.5)
    a(_t(60, T0 + 50, 'the cleat seen from the room side (its west face, looking east at the closet): the wall end on the left, the front end on the right', 12, '#5F5E5A', 'start'))
    a(_l(Y(0), Z(17.2), Y(0), Z(12.2), INK, 4)); a(_t(Y(0) - 6, Z(16.9), 'wall', 10, INK, 'end', 700))
    a(_r(Y(BRKR['y0']), Z(BOX_ZT + BRKR['h']), S * (BRKR['y1'] - BRKR['y0']), S * BRKR['h'], '#9C4FD0', INK, 1.1, '3 2', .5)); a(_t(Y((BRKR['y0'] + BRKR['y1']) / 2), Z(BOX_ZT + 1.3), '100 A', 10, INK, 'middle', 700)); a(_t(Y((BRKR['y0'] + BRKR['y1']) / 2), Z(BOX_ZT + 1.3) + 12, 'breaker', 10, INK, 'middle', 700))
    pts = [(0, CLEAT_Z0), (CLEAT_NOTCH_Y0, CLEAT_Z0), (CLEAT_NOTCH_Y0, CLEAT_Z0 + CLEAT_NOTCH_H), (CLEAT_NOTCH_Y1, CLEAT_Z0 + CLEAT_NOTCH_H), (CLEAT_NOTCH_Y1, CLEAT_Z0), (CLEAT_Y1, CLEAT_Z0), (CLEAT_Y1, CLEAT_Z1), (0, CLEAT_Z1)]
    a('<polygon points="' + ' '.join(f'{Y(y):.1f},{Z(z):.1f}' for y, z in pts) + f'" fill="{HRD}" stroke="#5A3A00" stroke-width="1.8"/>')
    for dy in CLEAT_DOWELS:
        a(_r(Y(dy - .19), Z(CLEAT_Z1 + .5), S * .38, S * .5, HRD, INK, 1, '', 1)); a(_t(Y(dy), Z(CLEAT_Z1 + .5) - 4, f'dowel, {fr8(dy)}', 9.5, INK, 'middle', 700))
    for i, sy in enumerate(CLEAT_SCREW_YS):
        zz = CLEAT_Z0 + CLEAT_H / 2 + (.25 if i % 2 else -.25)
        a(f'<circle cx="{Y(sy):.1f}" cy="{Z(zz):.1f}" r="3.2" fill="{RED}"/>')
    a(_t(Y(CLEAT_NOTCH_Y1 + 1), Z(CLEAT_Z0) + 22, f'{CLEAT_SCREWS} screws #8 x 1 (red dots), staggered 1/4 in up and down: the first {fr8(CLEAT_SCREW_YS[0])} in from the wall, then every {fr8(CLEAT_SCREW_PITCH)} in to {fr8(CLEAT_SCREW_YS[-1])}', 10, RED, 'start', 700))
    a(_t(Y(CLEAT_NOTCH_Y1 + 1), Z(CLEAT_Z0) + 36, 'none in the notch: a screw there would come out through its 1/2 in ceiling', 10, RED, 'start', 400))
    d1 = Z(12.5) + 24
    a(_l(Y(0), d1, Y(CLEAT_NOTCH_Y0), d1, INK, 1.2, '', _MK)); a(_t(Y(CLEAT_NOTCH_Y0 / 2), d1 - 5, fr8(CLEAT_NOTCH_Y0), 10, INK, 'middle', 700))
    a(_l(Y(CLEAT_NOTCH_Y0), d1, Y(CLEAT_NOTCH_Y1), d1, RED, 1.4, '', _MK)); a(_t(Y((CLEAT_NOTCH_Y0 + CLEAT_NOTCH_Y1) / 2), d1 + 14, f'{fr8(CLEAT_NOTCH_Y1 - CLEAT_NOTCH_Y0)}: the notch', 10, RED, 'middle', 700))
    d2 = d1 + 30
    a(_l(Y(0), d2, Y(CLEAT_Y1), d2, INK, 1.2, '', _MK)); a(_t(Y(CLEAT_Y1 / 2), d2 + 14, f'{fr8(CLEAT_Y1)} long (3/4 x 1 hardwood; 1/2 in under the notch)', 10, INK, 'middle', 700))
    # --- (b) close-up of the notch over the breaker ---
    T1 = T0 + 340
    a(_t(60, T1 - 8, 'close up of the notch (the same view, 3 times bigger)', 12, '#5F5E5A', 'start'))
    S2 = 84.0; OX2 = 90; B2 = T1 + 190
    Y2 = lambda y: OX2 + S2 * y; Z2 = lambda z: B2 - S2 * (z - 14.8)
    a(_l(Y2(0), Z2(16.9), Y2(0), Z2(14.8), INK, 4))
    a(_r(Y2(BRKR['y0']), Z2(BOX_ZT + BRKR['h']), S2 * (BRKR['y1'] - BRKR['y0']), S2 * (BOX_ZT + BRKR['h'] - 14.8), '#9C4FD0', INK, 1.1, '3 2', .5)); a(_t(Y2((BRKR['y0'] + BRKR['y1']) / 2), Z2(15.05), '100 A breaker', 10.5, INK, 'middle', 700))
    yb = 7.0
    pts = [(0, CLEAT_Z0), (CLEAT_NOTCH_Y0, CLEAT_Z0), (CLEAT_NOTCH_Y0, CLEAT_Z0 + CLEAT_NOTCH_H), (CLEAT_NOTCH_Y1, CLEAT_Z0 + CLEAT_NOTCH_H), (CLEAT_NOTCH_Y1, CLEAT_Z0), (yb, CLEAT_Z0), (yb, CLEAT_Z1), (0, CLEAT_Z1)]
    a('<polygon points="' + ' '.join(f'{Y2(y):.1f},{Z2(z):.1f}' for y, z in pts) + f'" fill="{HRD}" stroke="#5A3A00" stroke-width="2"/>')
    # the air over the breaker, the cleat left over it, the notch's depth
    ym = (BRKR['y0'] + BRKR['y1']) / 2
    a(_l(Y2(ym), Z2(CLEAT_Z0 + CLEAT_NOTCH_H), Y2(ym), Z2(BOX_ZT + BRKR['h']), GRN, 2, '', _MK)); a(_t(Y2(ym) + 8, Z2(BOX_ZT + BRKR['h'] + CLEAT_NOTCH_CLEAR / 2) + 4, f'{fr8(CLEAT_NOTCH_CLEAR)} in of air', 10.5, GRN, 'start', 700))
    a(_l(Y2((CLEAT_NOTCH_Y0 + BRKR['y0']) / 2), Z2(CLEAT_Z0), Y2((CLEAT_NOTCH_Y0 + BRKR['y0']) / 2), Z2(CLEAT_Z0 + CLEAT_NOTCH_H), RED, 1.6, '', _MK)); a(_t(Y2(.1), Z2(CLEAT_Z0) + 18, f'notch {fr8(CLEAT_NOTCH_H)} deep', 10.5, RED, 'start', 700))
    a(_l(Y2(ym), Z2(CLEAT_Z1), Y2(ym), Z2(CLEAT_Z0 + CLEAT_NOTCH_H), INK, 1.4, '', _MK)); a(_t(Y2(ym) + 8, Z2(CLEAT_Z1 - (CLEAT_H - CLEAT_NOTCH_H) / 2) + 4, f'{fr8(CLEAT_H - CLEAT_NOTCH_H)} in of cleat left', 10, INK, 'start', 700))
    d3 = Z2(CLEAT_Z1) - 16
    a(_l(Y2(CLEAT_NOTCH_Y0), d3, Y2(BRKR['y0']), d3, RED, 1.2, '', _MK)); a(_t(Y2(CLEAT_NOTCH_Y0 - .12), d3 - 5, fr8(BRKR['y0'] - CLEAT_NOTCH_Y0), 9.5, RED, 'end', 700))
    a(_l(Y2(BRKR['y1']), d3, Y2(CLEAT_NOTCH_Y1), d3, RED, 1.2, '', _MK)); a(_t(Y2(CLEAT_NOTCH_Y1 + .12), d3 - 5, fr8(CLEAT_NOTCH_Y1 - BRKR['y1']), 9.5, RED, 'start', 700))
    a(_l(Y2(BRKR['y0']), d3, Y2(BRKR['y1']), d3, INK, 1.2, '', _MK)); a(_t(Y2(ym), d3 - 5, fr8(BRKR['y1'] - BRKR['y0']), 9.5, INK, 'middle', 700))
    nx = 640
    for i, (c, s) in enumerate([(GRN, f'1/4 in of air between the notch and the top of the breaker ({fr8(BOX_ZT + BRKR["h"])} up).'),
                                (RED, f'The notch is 1/2 in longer than the breaker at each end ({fr8(CLEAT_NOTCH_Y0)} to {fr8(CLEAT_NOTCH_Y1)} in out, the breaker {fr8(BRKR["y0"])} to {fr8(BRKR["y1"])}): measure the real one and mark the notch from it.'),
                                (INK, f'The east end rail loses {fr8(CLEAT_NOTCH_Y1 - CLEAT_NOTCH_Y0)} in of its {fr8(CLEAT_Y1)} in of bearing, and the glue line goes from {fr8(CLEAT_H * CLEAT_Y1)} to {fr8(CLEAT_GLUE_SQIN)} sq in; both dowels are clear of it.')]):
        for j, line in enumerate(_wrap5(s, 44)): a(_t(nx, T1 + 22 + 74 * i + 14 * j, line, 10.5, c, 'start', 400 if c == INK else 700))
    # --- (c) how to cut it (bench measurements, from the wall end of the cleat) ---
    T2 = T1 + 250
    a(_t(40, T2, 'How to cut it (measure from the wall end of the cleat, the end that goes against the van wall):', 12, INK, 'start', 700))
    for i, tx in enumerate([f'1  Mark: square a line across the face at {fr8(CLEAT_NOTCH_Y0)} in and another at {fr8(CLEAT_NOTCH_Y1)} in from the wall end, and draw a line {fr8(CLEAT_NOTCH_H)} in up from the lower edge between them.',
        '2  Cut: saw down on the two end lines to the 1/2 in line (hand saw and a stop block, or a table saw), then take the waste out with a chisel and pare the ceiling flat.',
        f'3  Dry fit: with the cleat held on the closet panel at its height, a {fr8(CLEAT_NOTCH_CLEAR)} in scrap standing on the breaker must go under the notch. Then glue and screw it as in step 2 of the list below.']):
        a(_t(40, T2 + 20 + 16 * i, tx, 10.5, INK, 'start', 400))
    return '\n'.join(o)
def _c5_html():
    pt='<table><tr><th>#</th><th>Part</th><th>Material</th><th>Size (in)</th><th>Qty</th><th>Notes</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a,b,c,d,e,f in _PARTS5)+'</table>'
    st='<ol>'+''.join(f'<li>{x}</li>' for x in _STEPS5)+'</ol>'
    svg=['<svg viewBox="0 0 1000 2360" role="img"><title>The removable couch base: the frame, the back legs, the cleat, the deck and the gear box under it</title>','<defs><marker id="c4a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>',_aisle5(),_section5(),_plan5(),_detail5(),_bb5(),_cleat5(),'</svg>']
    return ('<h3>Driver side: the removable couch base (frame, back legs and deck), how to make it</h3>\n<div class="wide">'+'\n'.join(svg)+'</div>\n'
     f'<p>The couch base is a separate piece from the gear box (diagram C4), and it does not rest on the box (user, 2026-11-30: the box has only a top and two sides, with the gear on top, so it cannot carry the couch). The gear box, with the battery on the floor under it, is permanent, and so is the cleat on the closet\'s panel. The couch base, a ladder of rails with the deck glued on top, lifts up and out of the van in one piece once its leaf has been lifted off its hinges and the gear lid out of its opening, and when it is set down it is attached to the van only by its three back legs, which are screwed to the furring rails on the wall (user, 2026-12-01: you unscrew them to take the couch out), and by two dowels in the cleat that fit holes in the east end rail. <b>The frame</b> is a full-length back rail ({fr8(COUCH_LEN)} in, 2x4 on edge: 1 1/2 x 3 1/2 in actual; user, 2026-12-02) that stands on three back legs, which are 2x2 legs of the base (like the front posts, with the same feet) standing on the floor against the wall at {BLK_X[0]}, {BLK_X[1]} (if needed) and {BLK_X[2]} in from the back mark, a full-length front rail {fr8(FR_Y)} in out, an end rail at each end and two cross rails. The couch is {COUCH_LEN} in long, from {COUCH_X0} to {C0} in: it lost 5 in at the rear end for the nook behind it. <b>What holds it up:</b> at the back the three back legs, at the front three posts (at {POST_X[0]}, {fr16(POST_X[1])} and {fr16(POST_X[2])} in along: the second just west of the {fr8(LEFT_CLEAR)} in kept clear beside the box, the third at the east front corner in front of the box), and at the east end a cleat on the closet\'s west face ({fr8(CLEAT_Z1)} in up); the wall carries none of the weight (it only holds the legs from moving) and the gear box carries none. The longest span between supports is about 35 in, along the front rail from the first post to the second (the back rail has its legs at {BLK_X[0]}, {BLK_X[1]} and {BLK_X[2]}), and under the lid opening the front rail now spans only about {fr8(POST_X[2]-POST_X[1]-POST)} in, from the second post to the east post; a 3/4 x 3 1/2 hardwood rail with plywood glued on it would have spanned 32 in with a rough hand figure of about 1/64 in of sag at 75 lb (a little more at 35 in); the 2x4 pine rails are about twice as stiff (twice as thick), so about half that. <b>The leaf\'s hinges</b> (user, 2026-11-30: a blocking strip for the hinges) screw up into the <b>hinge strip</b>, a 3/4 x 1 1/2 in hardwood board that forms the front {fr8(HS_W)} in of the deck, glued edge to edge to the plywood, so the hinge line stays at the deck\'s underside and the leaf stays 19 1/2 in; the front rail runs right behind it. <b>The deck</b> (3/4 in plywood, {COUCH_LEN} x {fr8(HS_Y0)} in four pieces around the opening for the gear lid, and the hinge strip in front of it, with the leaf and cushions of diagrams C, C2 and C3) is glued and screwed to the rails, so deck and frame are one piece of about 45 lb (without the leaf and the lid) that two people can lift. Because it only sits, add two straps to hold it down when you drive.</p>\n'
     '<p><b>Parts</b> (the numbers 1 and 2 on the drawing are the back legs and the gear box):</p>\n'+pt+'\n<p><b>How to build it, in order:</b></p>\n'+st+
     f'\n<p><b>Not settled:</b> how stiff the frame feels over its longest span (a rough hand figure: test it with a person before the cushions go on), the weights (about 45 lb for the frame and deck, about 33 lb for the leaf with its legs and about 10 lb for the lid are estimates), the backboard (shape given by you, size and fixing mine) and how well the cleat holds (the closet\'s panel is 1/2 in, so its screws bite 1/4 in and the glue does the work; the notch over the breaker, drawing 6, takes {fr8(CLEAT_NOTCH_Y1-CLEAT_NOTCH_Y0)} in of its bearing and one screw: its size is mine, measure the real breaker).</p>\n')
_h=open((ROOT+'/sides.html')).read()
assert '<h2>2. Passenger side</h2>' in _h
_h=_h.replace('<h2>2. Passenger side</h2>',_c5_html()+'<h2>2. Passenger side</h2>',1)
open((ROOT+'/sides.html'),'w').write(_h)
