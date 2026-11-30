# C5: the removable couch base: a ladder of rails (a back rail on three wall blocks, a front rail on two posts, an end rail at each end and two cross rails) with the deck glued on top, its east end on a cleat on the closet's side panel. It stands on its own and does not touch the gear box.
# Uses the helpers of shelf.py (_t, _r, _l, colors, _MK) and the numbers of shelfdata.py. Four drawings: from the aisle, a section through a wall block, from above, and two details (the cleat at the closet and the hinge strip joint).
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
    a(_t(OX,24,'1  Seen from the aisle: the frame (grey), the wall blocks (dark) and the gear box under it; the deck is over it',13,INK,'start',700))
    a(_l(X(-1),Z(0),X(80),Z(0),INK,2.5))
    # wheel well, battery, chairs (dashed)
    pts=[(42,0),(76,0),(76,2),(66.75,7.5),(51.25,7.5),(42,2)]
    a('<polygon points="'+' '.join(f'{X(x):.1f},{Z(z):.1f}' for x,z in pts)+f'" fill="#D8B79A" fill-opacity=".45" stroke="{BRN}" stroke-width="1" stroke-dasharray="4 3"/>')
    a(_r(X(BAT[0]),Z(9.5),S5*(BAT[1]-BAT[0]),S5*9.5,'#F2B84B',AMB,1.2,'4 3',.3))
    a(_r(X(0),Z(5.625),S5*34.5,S5*5.625,'#7FB08F',GRN,1.2,'4 3',.35)); a(_t(X(17),Z(2.8)+3,'lawn chairs (they go in from the rear doors)',9.5,GRN))
    a(_r(X(74),Z(19.5),S5*2.4,S5*19.5,GRY,INK,1.2,'',.55)); a(_t(X(75.2),Z(14.5),'closet',9.5,INK,'middle',400,f'transform="rotate(-90 {X(75.2):.1f} {Z(14.5):.1f})"'))
    _gearbox5(a,X,Z)
    a(_t(X((BOX_X0+BOX_X1)/2),Z(5.5),'gear box: carries only the gear; the deck does not touch it',10,'#5A3A00','middle',700))
    # the frame: back rail (dashed, behind), front rail the whole length, posts
    a(_r(X(COUCH_X0),Z(DECK_U),S5*COUCH_LEN,S5*BR_H,'none',INK,1.1,'5 3',1))
    a(_r(X(COUCH_X0),Z(DECK_U),S5*COUCH_LEN,S5*BR_H,'#B9BCC2',INK,1.4,'',.55))
    for px in POST_X: a(_r(X(px),Z(BR_Z0),S5*POST,S5*BR_Z0,'#B9BCC2',INK,1.4,'',.9))
    a(_t(X(24),Z(BR_Z0+BR_H/2)+3,f'front rail 3/4 x 3 1/2 on edge, {COUCH_LEN} long (the back rail is behind it)',10,INK,'middle',700))
    # the deck on top: pieces around the lid's opening, and the hinge strip in front
    a(_r(X(COUCH_X0),Z(DECK_T),S5*(LID_X0-COUCH_X0),S5*.75,BRN,'#3E230B',1,'',.95)); a(_r(X(LID_X1),Z(DECK_T),S5*(C0-LID_X1),S5*.75,BRN,'#3E230B',1,'',.95)); a(_r(X(LID_X0),Z(DECK_T),S5*(LID_X1-LID_X0),S5*.75,'#C9A263','#3E230B',1.4,'',.95))
    a(_r(X(COUCH_X0),Z(DECK_T),S5*COUCH_LEN,S5*.75,RAILC,'#3E230B',1.2,'',1))      # the hinge strip: seen from the aisle it is the deck's front face, the whole length
    a(_t(X(COUCH_X0+1),Z(DECK_T)-4,f'deck {fr8(DECK_U)} to {fr8(DECK_T)} up (the leaf hangs from its front edge)',9.5,INK,'start'))
    a(_t(X(COUCH_X0+1),Z(DECK_T)-22,'hinge strip (hardwood, the deck\'s front rim); 5 hinges under it',9.5,'#5A3A00','start',700))
    # the cleat on the closet's panel (the east end of the frame rests on it)
    a(_r(X(CLEAT_X0),Z(CLEAT_Z1),S5*CLEAT_T,S5*CLEAT_H,RAILC,INK,1.3,'',1)); a(_t(X(74)+3,Z(CLEAT_Z0)+9,'cleat',9,INK,'start',700))
    # wall blocks
    for bx in BLK_X:
        a(_r(X(bx-BLK_W/2),Z(BLK_Z1),S5*BLK_W,S5*BLK_H,BLKC,'#fff',1,'',.95))
        a(_t(X(bx),Z(0)+22,f'{bx:g} in'+(' (if needed)' if bx==20 else ''),9.5,BLKC,'middle',700))
    a(_tag5(X(BLK_X[0]),Z(BR_Z0+BR_H/2),'1')); a(_tag5(X(BOX_X0+4),Z(8.5),'2'))
    for hc in HINGE_C: a(_r(X(hc-HINGE_L/2),Z(DECK_U),S5*HINGE_L,S5*.3,'#55595F','#222',1,'',1))       # the five hinge halves on the strip's underside, in front of the rails
    a(_r(X(BB_X0),Z(27),S5*BB_T,S5*(27-BB_Z0),'#C9A263','#5A3A00',1.4,'',1)); a(_t(X(BB_X1)+4,Z(25.6),f'backboard (half moon) edge-on, cut off here: {fr8(BB_Z1)} up at the middle, drawing 5',9.5,'#5A3A00','start',700))
    for sx in STRAP_X:      # the two hold-down straps: down the outside of the hanging leaf from the deck's front edge to a floor ring
        a(_r(X(sx-STRAP_W/2),Z(DECK_T+.06),S5*STRAP_W,S5*(DECK_T+.06-.4),'#2F6B4F','#173D2B',1,'',.9)); a(_r(X(sx-.6),Z(.5),S5*1.2,S5*.5,'#173D2B','#173D2B',1,'',1))
    a(_t(X(STRAP_X[0])+9,Z(7),'hold-down strap',9.5,'#2F6B4F','start',700)); a(_t(X(STRAP_X[1])+9,Z(7),'hold-down strap',9.5,'#2F6B4F','start',700))
    return '\n'.join(o)
def _section5():
    S=14.0; OX=60; FLY=760
    Y=lambda y: OX+S*y; Z=lambda z: FLY-S*z
    o=[]; a=o.append
    a(_t(OX-10,376,'2  Section at a wall block (wall on the left, aisle on the right)',13,INK,'start',700))
    a(_l(Y(-1),Z(0),Y(28),Z(0),INK,2.5)); a(_l(Y(0),Z(0),Y(0),Z(24),INK,4)); a(_t(Y(0.4),Z(21.4),'wall (finished face)',9.5,INK,'start'))
    # furring rails S1, S2 behind the planks
    a(_r(Y(-1.5),Z(12.75),S*1.5,S*1.5,'#7A4A1E','#3E230B',1.1,'',.9)); a(_t(Y(-1.7),Z(12.0)+3,'S2',9,'#3E230B','end'))
    a(_r(Y(-1.5),Z(3.75),S*1.5,S*1.5,'#7A4A1E','#3E230B',1.1,'',.9)); a(_t(Y(-1.7),Z(3.0)+3,'S1',9,'#3E230B','end'))
    # block, rail, deck, hinge strip, leaf, cushion
    a(_r(Y(0),Z(BLK_Z1),S*BLK_D,S*BLK_H,BLKC,'#fff',1,'',.95)); a(_t(Y(BLK_D+.3),Z(7.0)+3,'wall block: a 2x2 post standing on the floor',9.5,BLKC,'start',700))
    a(_r(Y(0),Z(DECK_U),S*.75,S*BR_H,RAILC,INK,1.3,'',1)); a(_t(Y(1.2),Z(BR_Z0+BR_H*.75)+3,'back rail',9.5,INK,'start',700))
    a(_r(Y(0),Z(DECK_T),S*HS_Y0,S*.75,BRN,'#3E230B',1,'',.95)); a(_r(Y(HS_Y0),Z(DECK_T),S*HS_W,S*.75,RAILC,'#5A3A00',1.5,'',1)); a(_r(Y(HS_Y0),Z(DECK_U),S*HINGE_W,3.5,'#55595F','#222',1,'',1)); a(_r(Y(26),Z(DECK_U),S*.75,S*(DECK_U-.25),'#B07A2A','#5A3A00',1,'',.85))
    a(_t(Y(13),Z(PLAT+2.5)+3,'seat cushion',9.5,PUR,'middle')); a(_t(Y(26.9),Z(6),'leaf, hanging',9.5,'#5A3A00','start'))
    # the screws: the wall screws (horizontal, through the block and the planks into S2) and the dowel in the post top
    for zz in (12.0,3.0): a(_l(Y(BLK_D+.6),Z(zz),Y(-1.2),Z(zz),RED,2.2))
    a(_t(Y(BLK_D+.8),Z(11.0)-5,'2 screws #8 x 3 into S2',9.5,RED,'start',700)); a(_t(Y(BLK_D+.8),Z(3.0)-5,'2 screws #8 x 3 into S1',9.5,RED,'start',700))
    a(_l(Y(.375),Z(DECK_U),Y(.375),Z(BLK_Z1-1.0),RED,2.2)); a(_t(Y(1.2),Z(BR_Z0+.9)+3,'dowel in the post top: nothing is screwed',9.5,RED,'start',700))
    # the front rail (behind the hinge strip) and the post under it
    a(_r(Y(FR_Y-.75),Z(DECK_U),S*.75,S*BR_H,RAILC,INK,1.3,'',1)); a(_t(Y(FR_Y-.75)-3,Z(DECK_U-BR_H)+13,'front rail',9.5,INK,'end',700))
    a(_r(Y(POST_Y[0]),Z(BR_Z0),S*(POST_Y[1]-POST_Y[0]),S*BR_Z0,'#B9BCC2',INK,1.2,'',.9)); a(_t(Y(POST_Y[0])-3,Z(8),'post 1 1/2 sq.',9.5,INK,'end'))
    a(_l(Y(0),Z(0)+12,Y(BLK_D),Z(0)+12,INK,1.2,'',_MK)); a(_t(Y(0.8),Z(0)+24,'1 1/2',9.5,INK,'middle',700))
    a(_t(Y(CB_Y1)+4,Z(13.7),'hinge strip 3/4 x 1 1/2 hardwood: the deck\'s front rim,',9.5,'#5A3A00','end',700)); a(_t(Y(CB_Y1)+4,Z(13.7)+11,'the hinge half is screwed up into it',9.5,'#5A3A00','end',700))
    a(_l(Y(25.3),Z(13.7)-9,Y(25.3),Z(DECK_U)+4,'#5A3A00',1,'3 2'))
    for i in range(3): a(_l(Y(STRAP_PTS[i][0]),Z(STRAP_PTS[i][1]),Y(STRAP_PTS[i+1][0]),Z(STRAP_PTS[i+1][1]),'#2F6B4F',4,''))      # the hold-down strap: wall pad eye, over the deck under the cushion, down the leaf, floor ring
    a(f'<circle cx="{Y(0):.1f}" cy="{Z(STRAP_EYE_Z):.1f}" r="5" fill="#173D2B"/><circle cx="{Y(STRAP_RING_Y):.1f}" cy="{Z(.4):.1f}" r="5" fill="#173D2B"/>')
    a(_t(Y(STRAP_RING_Y)+9,Z(2),'floor ring (flush)',9.5,'#2F6B4F','start',700)); a(_t(Y(1.3),Z(23.4),'wall pad eye on S3, strap under the cushion',9.5,'#2F6B4F','start',700)); a(_t(Y(STRAP_RING_Y)+9,Z(10),'hold-down strap',9.5,'#2F6B4F','start',700))
    return '\n'.join(o)
def _plan5():
    S=6.5; OX=470; OY=410
    X=lambda x: OX+S*x; Y=lambda y: OY+S*y
    o=[]; a=o.append
    a(_t(OX,376,'3  From above, driver wall at the top (deck off)',13,INK,'start',700))
    a(_l(X(-1),Y(0),X(80),Y(0),INK,4))
    a(_r(X(42),Y(0),S*34,S*7,'#D8B79A',BRN,1.1,'',.6)); a(_r(X(BAT[0]),Y(BAT_Y[0]),S*21,S*10,'#F2B84B',AMB,1.2,'4 3',.35))
    a(_r(X(0),Y(1.5),S*34.5,S*21.7,'#7FB08F',GRN,1.2,'4 3',.2)); a(_t(X(17),Y(13),'lawn chairs',9.5,GRN))
    # the gear box under the frame (the sides, the plate, the clear zone)
    a(_r(X(BOX_X0),Y(0),S*(BOX_X1-BOX_X0),S*BOX_D,'#D6B27A',INK,1.1,'',.5)); 
    a(_r(X(BOX_X0-LEFT_CLEAR),Y(0),S*LEFT_CLEAR,S*BOX_D,'none',RED,1.1,'4 3',1))
    a(_r(X(C0),Y(0),S*3,S*25,GRY,INK,1.1,'',.45))
    # frame: back rail and front rail the whole length, an end rail at each end, two cross rails, posts, blocks, the cleat
    a(_r(X(COUCH_X0),Y(0),S*COUCH_LEN,S*.75,RAILC,INK,1.2,'',.95)); a(_r(X(COUCH_X0),Y(FR_Y-.75),S*COUCH_LEN,S*.75,RAILC,INK,1.2,'',.95))
    for ex in END_X: a(_r(X(ex),Y(.75),S*.75,S*(FR_Y-1.5),RAILC,INK,1.2,'',.95))
    for cx in CROSS_X: a(_r(X(cx),Y(.75),S*.75,S*(FR_Y-1.5),RAILC,INK,1.2,'',.95))
    a(_r(X(CLEAT_X0),Y(CLEAT_Y0),S*CLEAT_T,S*(CLEAT_Y1-CLEAT_Y0),'#8A6B4D','#3E230B',1.1,'',.9))
    for px in POST_X: a(_r(X(px),Y(POST_Y[0]),S*POST,S*(POST_Y[1]-POST_Y[0]),'#B9BCC2',INK,1.4,'',1))
    for bx in BLK_X: a(_r(X(bx-BLK_W/2),Y(0),S*BLK_W,S*BLK_D,BLKC,'#fff',1,'',.95))
    # the hinge strip is part of the deck (the deck is off in this view), so it is dashed; the five hinge halves under it
    a(_r(X(COUCH_X0),Y(HS_Y0),S*COUCH_LEN,S*HS_W,RAILC,'#5A3A00',1.4,'5 3',.35)); a(_t(X(COUCH_X0+COUCH_LEN/2),Y(CB_Y1)+11,f'hinge strip (in the deck, {fr8(HS_W)} wide), hinges under it',8.5,'#5A3A00','middle',700))
    for hc in HINGE_C: a(_r(X(hc-HINGE_L/2),Y(HS_Y0),S*HINGE_L,S*HINGE_W,'#55595F','#222',1,'',.85))
    for lx0,lx1,ly0,ly1 in LEDGES: a(_r(X(lx0),Y(ly0),S*(lx1-lx0),S*(ly1-ly0),'#C9A263','#5A3A00',.9,'',.75))
    a(_r(X(FSLOT_X0),Y(FSLOT_Y0),S*FSLOT_L,S*FSLOT_W,'#2B2D31','#2B2D31',1,'',.85))
    a(_r(X(LID_X0),Y(LID_Y0),S*(LID_X1-LID_X0),S*(LID_Y1-LID_Y0),'none',RED,1.8,'4 2',1)); a(_t(X((LID_X0+LID_X1)/2),Y(LID_Y1)-5,'opening for the gear lid (a handhold)',8.5,RED,'middle',700))
    a(_t(X(COUCH_X0+COUCH_LEN/2),Y(CB_Y1)+24,'frame: back and front rails, 2 end rails, 2 cross rails, 2 posts',9.5,INK,'middle',700))
    a(_l(X(0),Y(CB_Y1)+40,X(BLK_X[0]),Y(CB_Y1)+40,BLKC,1,'',_MK)); a(_t(X(BLK_X[0])+4,Y(CB_Y1)+44,f'blocks at {BLK_X[0]:g}, {BLK_X[1]:g} (if needed) and {BLK_X[2]:g} in from the back mark',9.5,BLKC,'start',700))
    a(_t(X(C0)+4,Y(CLEAT_Y1)+11,'cleat on the closet panel',9,'#5A3A00','end',700))
    a(_r(X(BB_X0),Y(BB_Y0),S*BB_T,S*(BB_Y1-BB_Y0),'#C9A263','#5A3A00',1.4,'',.55)); a(_t(X(BB_X0)-3,Y(BB_Y1)+11,'backboard (in the deck)',8.5,'#5A3A00','start',700))
    for sx in STRAP_X: a(_r(X(sx-STRAP_W/2),Y(0),S*STRAP_W,S*STRAP_RING_Y,'#2F6B4F','#173D2B',1,'',.35)); a(_r(X(sx-.6),Y(STRAP_RING_Y-.4),S*1.2,S*.8,'#173D2B','#173D2B',1,'',1))
    a(_t(X(STRAP_X[0])+5,Y(4.5),'hold-down straps (on the deck, under the cushion)',8.5,'#2F6B4F','start',700))
    return '\n'.join(o)
def _detail5():
    """two details: the east end of the frame on the cleat (a section from the aisle, looking at the wall) and the front edge (a section from the side); both cut off below 10 in up"""
    o = []; a = o.append
    GLU = '#D4A017'
    a(_t(40, 806, '4  Two details: the east end on the closet\'s cleat, and the front edge at the hinge strip', 13, INK, 'start', 700))
    # --- (a) the cleat, a section across the deck's depth looking at the wall (x to the right) ---
    S = 26.0; FLY = 1190
    X = lambda x: 150 + S * (x - 69.5); Z = lambda z: FLY - S * (z - 10)
    a(_t(60, 832, 'the east end, seen from the aisle (section; cut off 10 in up)', 12, '#5F5E5A', 'start'))
    a(_r(X(C0), Z(22.6), S * CLOSET_PANEL_T, S * 12.6, GRY, INK, 1.2, '', .6)); a(_t(X(C0) - 8, Z(22.6) - 6, 'closet side panel: 1/2 ply', 10, INK, 'start', 700))
    a(_r(X(C0 + CLOSET_PANEL_T), Z(22.6), S * 1.6, S * 12.6, 'none', GRY, 1, '4 3', 1)); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(20.0), 'inside the closet:', 9, INK, 'start', 400)); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(20.0) + 11, 'the 3rd drawer\'s slide', 9, INK, 'start', 400)); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(20.0) + 22, 'screws to this face', 9, INK, 'start', 400))
    a(_r(X(BOX_X1 - BOX_T), Z(BOX_ZB), S * BOX_T, S * (BOX_ZB - 10), PLY, INK, 1.2, '', 1)); a(_r(X(BOX_X1 - 4.5), Z(BOX_ZT), S * 4.5, S * BOX_T, '#D6B27A', INK, 1.2, '', 1))
    a(_t(X(BOX_X1 - 2.2), Z(BOX_ZT) + 14 + 12, 'gear box plate', 9.5, INK, 'middle', 700))
    a(_r(X(BRKR['x0']), Z(BOX_ZT + BRKR['h']), S * (BRKR['x1'] - BRKR['x0']), S * BRKR['h'], '#9C4FD0', INK, 1.1, '3 2', .5)); a(_t(X(BRKR['x0']) - 3, Z(BOX_ZT + BRKR['h'] / 2) + 3, '100 A breaker', 9.5, INK, 'end', 700))
    a(_r(X(CLEAT_X0), Z(CLEAT_Z1), S * CLEAT_T, S * CLEAT_H, RAILC, '#5A3A00', 1.6, '', 1)); a(_t(X(C0) + S * 2.2, Z(CLEAT_Z1) + 2, 'cleat 3/4 x 1', 10, INK, 'start', 700))
    a(_r(X(C0 - .75), Z(DECK_U), S * .75, S * BR_H, '#B9BCC2', INK, 1.3, '', .95)); a(_t(X(C0 - .75) - 4, Z(DECK_U) + 14, 'east end rail', 10, INK, 'end', 700))
    a(_r(X(LID_X1), Z(DECK_T), S * (C0 - LID_X1), S * .75, BRN, '#3E230B', 1.2, '', .95)); a(_t(X(LID_X1) - 4, Z(DECK_T) - 4, 'deck (east strip)', 9.5, INK, 'end'))
    a(_r(X(C0 - .75) + S * .75 / 2 - S * .19, Z(CLEAT_Z1 + .5), S * .38, S * 1, '#C9A263', INK, 1, '', 1)); a(_t(X(C0 - .375) - S * .7, Z(CLEAT_Z1 + .5) + 14, 'dowel', 9.5, RED, 'end', 700))
    a(_l(X(C0 - .75), Z(CLEAT_Z0 + .5), X(C0 + .5), Z(CLEAT_Z0 + .5), RED, 2.4)); a(f'<circle cx="{X(C0-.75):.1f}" cy="{Z(CLEAT_Z0+.5):.1f}" r="3.2" fill="{RED}"/>'); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(CLEAT_Z0 + .5) + 4, f'{CLEAT_SCREWS} screws #8 x 1, every {CLEAT_SCREW_PITCH} in + glue:', 9.5, RED, 'start', 700)); a(_t(X(C0 + CLOSET_PANEL_T) + 4, Z(CLEAT_Z0 + .5) + 16, '1/4 in into the panel, 1/4 in short of this face', 9.5, RED, 'start', 400))
    a(_l(X(BRKR['x0'] + .6), Z(CLEAT_Z0), X(BRKR['x0'] + .6), Z(BOX_ZT + BRKR['h']), RED, 1.6, '', _MK)); a(_t(X(BRKR['x0'] + 1.0), (Z(CLEAT_Z0) + Z(BOX_ZT + BRKR['h'])) / 2 + 3, f'{fr8(CLEAT_Z0 - BOX_ZT - BRKR["h"])} in', 9.5, RED, 'start', 700))
    # --- (b) the front edge, a section from the side, large (the post is cut off at 10 in up) ---
    S4 = 26.0; OX4 = 520
    Y4 = lambda y: OX4 + S4 * (y - 20); Z4 = lambda z: FLY - S4 * (z - 10)
    a(_t(OX4 - 20, 832, 'the front edge (section from the side)', 12, '#5F5E5A', 'start'))
    a(_r(Y4(20), Z4(DECK_T), S4 * (HS_Y0 - 20), S4 * .75, BRN, '#3E230B', 1.2, '', .95)); a(_t(Y4(20.2), Z4(DECK_T) - 4, 'deck 3/4', 9.5, INK, 'start', 700))
    a(_r(Y4(HS_Y0), Z4(DECK_T), S4 * HS_W, S4 * .75, RAILC, '#5A3A00', 1.8, '', 1)); a(_l(Y4(HS_Y0), Z4(DECK_U), Y4(HS_Y0), Z4(DECK_T), GLU, 3.2))
    a(_t(Y4(26) + 6, Z4(DECK_T) - 4, 'hinge strip 3/4 x 1 1/2', 10, '#5A3A00', 'start', 700))
    a(_r(Y4(HS_Y0), Z4(DECK_U), S4 * HINGE_W, S4 * .12, '#55595F', '#222', 1, '', 1)); a(f'<circle cx="{Y4(26):.1f}" cy="{Z4(DECK_U - .12):.1f}" r="{S4 * .17:.1f}" fill="#55595F" stroke="#222" stroke-width="1"/>')
    a(_r(Y4(26.12), Z4(DECK_U - .12), S4 * .75, S4 * 6, '#B07A2A', '#5A3A00', 1.2, '', .85)); a(_t(Y4(26.95) + 4, Z4(DECK_U - 3), 'leaf (hangs)', 9.5, '#5A3A00', 'start', 700))
    a(_r(Y4(FR_Y - .75), Z4(DECK_U), S4 * .75, S4 * BR_H, '#B9BCC2', INK, 1.5, '', 1)); a(_t(Y4(FR_Y - .75) - 4, Z4(DECK_U - BR_H / 2) + 4, 'front rail 3/4 x 3 1/2', 10, INK, 'end', 700)); a(_l(Y4(FR_Y - .75), Z4(DECK_U), Y4(FR_Y), Z4(DECK_U), GLU, 3.2))
    a(_r(Y4(POST_Y[0]), Z4(BR_Z0), S4 * (POST_Y[1] - POST_Y[0]), S4 * (BR_Z0 - 10), '#B9BCC2', INK, 1.3, '', .9)); a(_t(Y4(POST_Y[0]) - 4, Z4(BR_Z0 - 3), 'post, 1/2 in proud of the rail', 10, INK, 'end', 700))
    a(_l(Y4((FR_Y - .75 + FR_Y) / 2), Z4(BR_Z0 + 1.4), Y4((FR_Y - .75 + FR_Y) / 2), Z4(DECK_T) + 2, RED, 2.4)); a(f'<circle cx="{Y4((FR_Y-.75+FR_Y)/2):.1f}" cy="{Z4(BR_Z0+1.4):.1f}" r="3.2" fill="{RED}"/>')
    for i, tx in enumerate(['The front rail stands 1 1/2 in back from', 'the front edge: the front 1 1/2 in of the', 'deck is the hardwood hinge strip (glued', 'edge to edge, with biscuits); its hinge', 'halves screw up into it. The rail is glued', 'and screwed up into the deck plywood', '(#8 x 1 1/4 in every 8 in) and runs the', 'whole 69 in, right behind the strip, so', 'there is no unsupported span at the edge.']):
        a(_t(770, 1070 + 14 * i, tx, 10.5, INK, 'start', 400))
    return '\n'.join(o)
def _bb5():
    S=14.0; OX=90; TOP=1285
    Y=lambda y: OX+S*y; Z=lambda z: TOP+S*(BB_Z1+1-z)
    o=[]; a=o.append
    a(_t(40,1250,'5  The backboard (half moon) seen from the rear doors: the wall on the left, the aisle on the right',13,INK,'start',700))
    a(_l(Y(0),Z(BB_Z1+1),Y(0),Z(16),INK,4))
    a(_r(Y(0),Z(DECK_U),S*.75,S*BR_H,RAILC,INK,1.2,'',1)); a(_r(Y(.75),Z(DECK_U),S*(FR_Y-1.5),S*BR_H,RAILC,INK,1.3,'',1)); a(_r(Y(FR_Y-.75),Z(DECK_U),S*.75,S*BR_H,RAILC,INK,1.2,'',1))
    a(_t(Y(CB_Y1)+8,Z(DECK_U-BR_H/2)+3,'west end rail 3/4 x 3 1/2 (its rear face)',9.5,INK,'start',700)); a(_t(Y(CB_Y1)+8,Z(DECK_U-BR_H/2)+16,'the back and front rails end beside it',9.5,INK,'start'))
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
 ('1','Back rail','3/4 x 3 1/2 in hardwood or 3/4 in plywood ripped to 3 1/2',f'{fr8(COUCH_LEN)} long','1',f'full length, {fr8(BR_Z0)} to {fr8(DECK_U)} in up, against the wall on the wall blocks (5 to 74 in along)'),
 ('2','Front rail','3/4 x 3 1/2 in hardwood, on edge',f'{fr8(COUCH_LEN)} long','1',f'under the deck, the whole length, its front face {fr8(FR_Y)} in out from the wall: {fr8(HS_W)} in behind the deck\'s front edge (behind the hinge strip); it runs over the box and carries the strip'),
 ('3','End rails and cross rails','3/4 x 3 1/2 in, on edge',f'{fr8(FR_Y-1.5)} long','4',f'between the back and front rails: an end rail at each end (x = {COUCH_X0} and {fr16(END_X[1])}) and a cross rail at {CROSS_X[0]:g} and {CROSS_X[1]:g} in from the back (the lid\'s opening, 50 to 73, is between the second and the east end); glue and two #8 x 2 1/2 in screws at each end (or pocket screws); the east end rail rests on the cleat (part 8)'),
 ('4','Posts','1 1/2 x 1 1/2 in hardwood, with a T-nut and a 1/4-20 leveling foot',f'{fr8(BR_Z0-1)} long','2',f'under the front rail, at the front corner ({POST_X[0]} to {fr16(POST_X[0]+POST)} in) and at {fr16(POST_X[1])} to {fr16(POST_X[1]+POST)}, just west of the kept-clear zone beside the box; glued to the rail\'s bottom edge and fixed with two pocket-hole screws (#8 x 1 1/4 in, drilled up from the post\'s back face; my suggestion), a permanent joint: the posts are not removable legs, only their feet turn; each stands {fr8(POST_Y[1]-FR_Y)} in proud of the rail\'s face ({fr8(POST_Y[0])} to {fr8(POST_Y[1])} out), so the lawn chairs (they reach {fr8(23.2)} out) clear it; the foot adds about 1 in and screws out a little more to level. They are {fr16(POST_X[1]-POST_X[0]-POST)} in apart clear, less than a 34 1/2 in lawn chair, so the chairs go in from the rear doors along the wall, behind the posts, as the plan assumes'),
 ('5','Wall blocks (posts)','2x2 (1 1/2 x 1 1/2 in actual), 16 3/4 in long','1 1/2 x 1 1/2 x 16 3/4','3 (the middle one if needed)',f'stand on the floor against the wall at {BLK_X[0]}, {BLK_X[1]} and {BLK_X[2]} in from the back mark (centers; the rear one is 3 in in from the rear end of the couch, at 5), tops at the rail\'s underside ({fr8(BR_Z0)} in up): they carry the back of the couch to the floor; two #8 x 3 in screws through each and the planks into S1 (3 up) and two into S2 (12 up) hold them upright; the one at 41 is 40 1/4 to 41 3/4 in, clear of the box\'s kept-clear zone ({fr8(BOX_X0-LEFT_CLEAR)} to {fr8(BOX_X0)}); the lawn chairs sit 1 1/2 in off the wall to clear them'),
 ('6','Dowels','3/8 x 1 in','','5','one glued into the top of each wall block (3) and two into the cleat (2, at 6 and 18 in out from the wall), standing 1/2 in proud; each fits a 3/8 in hole, 3/4 in deep, in the underside of the frame (the back rail over a block, the east end rail over the cleat) so the frame cannot slide; nothing is screwed'),
 ('7','Deck',f'3/4 in plywood, {COUCH_LEN} x {fr8(HS_Y0)}, with the hinge strip (7b) in front of it, so {COUCH_LEN} x 26 overall (the leaf hangs from the strip, diagrams C2 and C3)',f'{COUCH_LEN} x {fr8(HS_Y0)} plywood, with a {fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)} opening','4 pieces',f'four plywood pieces round the opening for the gear lid (diagram C4): the west part ({COUCH_X0} to {fr16(LID_X0)} in along), the east strip ({fr16(LID_X1)} to {C0}, 1 1/2 in wide), a strip behind the opening (0 to {fr16(LID_Y0)} out) and a piece in front of it ({fr16(LID_Y1)} to {fr8(HS_Y0)} out, which is what the hinge strip (7b) is glued to over the opening); the lid rests on four ledges (7c); glued and screwed down to the rails (#8 x 1 1/4 in every 8 in), so the deck, the rails and the posts are ONE permanent piece (user, 2026-11-30: "the deck can be put on permanent to the legs") that lifts out together once the leaf and the lid are off (about 40 lb: two people, one hand in the handhold under the rear backboard, part 9, the other in the opening; the leaf with its legs is about 33 lb more, the lid about 10)'),
 ('7b','Hinge strip','3/4 x 1 1/2 in hardwood (maple or oak), a straight board',f'{COUCH_LEN} long','1',f'the front rim of the deck (user, 2026-11-30: "Add a blocking strip under the deck edge for the hinges"; asked whether it goes under the deck, which lowers the hinge line and shortens the leaf, or into the deck edge, the answer was into the deck edge, so the hinge line and the 20 in leaf do not change): glued edge to edge to the plywood along {fr8(HS_Y0)} in out from the wall with waterproof glue and #20 biscuits every 6 in, flush with the plywood top and bottom, so the deck is 26 deep again; the five hinge halves (about 1 1/2 in wide) are screwed to its underside with #8 x 5/8 in screws in pilot holes, into solid hardwood; it lifts out with the deck. The front rail (part 2) runs the whole length right behind it, so there is no unsupported span'),
 ('7c','Lid ledges','3/4 x 1 1/2 in hardwood, flat',f'two {fr8(LID_X1-LID_X0+2*LEDGE_T)} long (back and front), two {fr8(LID_Y1-LID_Y0-2*LEDGE_T)} long (sides)','4',f'glued and screwed (#8 x 1 1/4 in every 6 in, up from below) flat under the deck, centered on the opening\'s edges: {fr8(LEDGE_T)} in under the plywood and {fr8(LEDGE_T)} in into the opening, so the loose lid rests on them all round (my addition, 2026-11-30: with the rail across the old cabinet and the tray lip gone, nothing under the deck carried the lid). The opening ({fr16(LID_X0)} to {fr16(LID_X1)} along, {fr16(LID_Y0)} to {fr16(LID_Y1)} out) is placed so they clear the back rail, the east end rail, the first cross rail and the front rail: the lid is {fr16(LID_X1-LID_X0-.25)} x {fr16(LID_Y1-LID_Y0-.25)}'),
 ('8','Cleat on the closet panel','3/4 x 1 in hardwood',f'{fr8(CLEAT_Y1)} long','1',f'on the closet\'s west face ({fr8(CLEAT_X0)} to {fr8(C0)} in), its top {fr8(CLEAT_Z1)} in up (the rails\' underside), {fr8(CLEAT_Y0)} to {fr8(CLEAT_Y1)} out: the east end rail, and the east ends of the back and front rails, rest on it; two dowels in its top. 3/4 x 1, not 1 1/2: the 100 A breaker reaches {fr8(BOX_ZT+BRKR["h"])} up and the cleat\'s underside is {fr8(CLEAT_Z0)}. Fixed to the closet\'s panel with waterproof glue and {CLEAT_SCREWS} #8 x 1 in screws about {CLEAT_SCREW_PITCH} in apart (countersunk, in pilot holes, staggered 1/4 in up and down): the closet\'s panel is {fr8(CLOSET_PANEL_T)} in plywood (user, 2026-11-30), so they go only 1/4 in into it and stop 1/4 in short of its inside face. Behind the panel is the side of the closet\'s third drawer from the floor; its slides screw to the inside face, so if a cleat screw lands on a slide screw shift it 1 in. Rough hand figure: {CLEAT_SCREWS} screws at about {CLEAT_SCREW_LB} lb each carry only about {CLEAT_SCREWS*CLEAT_SCREW_LB} lb against a worst case of about {CLEAT_LOAD_LB} lb on the east end, so the GLUE (about {CLEAT_GLUE_SQIN:g} sq in of glue line) is what holds it: clamp it while it dries, then test it with a person on the end of the couch; if you want more margin, a third post under the east end rail is the simplest'),
 ('9','Handholds','none cut in the deck','','','(user, 2026-11-30: "I don\'t need the hand slot. I will have a piece of plywood at the end by the back door that will be like a backboard for the couch and the hand slots will be under that.") the 1 1/2 x 5 in hand slot in the deck is gone. To lift the base out, one hand goes in the handhold under the backboard (part 10; the handholds you will cut under it are not drawn: where and how big were not given) and the other in the gear lid opening. Until they are cut, lift by the lid opening and the rear end of the frame'),
 ('10','Backboard (half moon, RB19)','3/4 in plywood, a half disc',f'{fr8(BB_Y1-BB_Y0)} wide x {fr8(BB_R)} high','1',f'user, 2026-11-30: "the backboard is half moon and prevents a pillow from falling between the couch and back door". It stands on the deck at its rear end ({fr8(BB_X0)} to {fr8(BB_X1)} in along, over the west end rail), flat edge down, as wide as the deck: {fr8(BB_Z1)} in up at the middle, {fr8(BB_ABOVE)} in over the seat cushion. Glued to the deck and held by two flat steel mending plates (1 1/2 x 6 in, HW24) on its rear face; the cushions end against its front face. Size, place and fixing are my suggestion (diagram 5)'),
 ('11','Hold-down straps (RB9)','cam-buckle strap 1 in wide with a hook at each end',f'about {fr8(STRAP_LEN+18)} long','2',f'user, 2026-11-30: "show me". Each hooks to a pad eye on the wall (GB20, {fr8(STRAP_EYE_Z)} up on furring rail S3), runs across the deck under the seat cushion, over the deck\'s front edge and down the outside of the hanging leaf to a flush floor ring (GB19, {fr8(STRAP_RING_Y)} in out), at {STRAP_X[0]:g} and {STRAP_X[1]:g} in along. They are undone first when the couch comes out. My suggestion: places, sizes and hardware'),
 ('12','Hardware','','','','all the sizes and counts are in the hardware table of diagram C6 (HW1 to HW27): the #8 screws (1 1/4, 1 5/8, 2, 2 1/2, 3 in and 5/8 for the hinges), the biscuits, the dowels, the T-nuts and feet, the hinges and pins, the leg pivots and feet, the leaf catches, the hold-down straps'),
]
_STEPS5=[
 '<b>Make the three blocks.</b> Cut a 2x2 into three 16 3/4 in posts (a stop block on the saw keeps them identical; the floor is level but check each post is square), and seal them. The one at 20 in is the one you said "maybe, if needed": cut it, but fit it only if the frame feels springy.',
 f'<b>Mark them on the wall.</b> Centers at {BLK_X[0]}, {BLK_X[1]} and {BLK_X[2]} in from the back mark; each stands on the finished floor and its top must be {fr8(BLK_Z1)} in up, so shim under any that comes up short and plane or trim any that is long: the back rail rests on all three tops. The furring rails S1 (3 up) and S2 (12 up) sit behind the planks, so each post has two screws into each.',
 '<b>Screw each block on:</b> a bead of construction adhesive on its back, then two #8 x 3 in screws into S1 and two into S2 through the 3/8 in planks (pilot holes). The posts stand on the floor, so the furring rails only keep them upright and stop the couch sliding sideways; the furring rails are glued to the steel only at their dots (S2: 15, 30 3/4, 40), but that is enough for that job.',
 f'<b>Fix the cleat to the closet\'s west face:</b> 3/4 x 1 x {fr8(CLEAT_Y1)} in, its top {fr8(CLEAT_Z1)} in up, level, flush with the wall end; waterproof glue and {CLEAT_SCREWS} #8 x 1 in screws about {CLEAT_SCREW_PITCH} in apart (the first at 2 in out from the wall, countersunk, in pilot holes, staggered 1/4 in up and down) into the closet\'s side panel: it is 1/2 in plywood, so they go only 1/4 in into it and stop 1/4 in short of its inside face, where the third drawer\'s slides are screwed (if a cleat screw lands on a slide screw, shift it 1 in). Then glue a 3/8 in dowel into its top at 6 and 18 in out from the wall. The gear box and its 100 A breaker are underneath: the cleat\'s underside is {fr8(CLEAT_Z0)} up and the breaker reaches {fr8(BOX_ZT+BRKR["h"])}.',
 f'<b>Fit the strap eyes and the floor rings (GB20, GB19):</b> at {STRAP_X[0]:g} and {STRAP_X[1]:g} in along, screw a low-profile pad eye to the wall {fr8(STRAP_EYE_Z)} in up with two #10 x 2 in screws through the plank into furring rail S3 (19 1/2 to 23 up), and bolt a flush recessed tie-down ring through the floor {fr8(STRAP_RING_Y)} in out from the wall, with a backing plate under it. They stay in the van; the straps (RB9) hook to them when the couch is in and come off first when it comes out.',
 f'<b>Build the frame on the bench as a ladder:</b> lay the back rail and the front rail ({fr8(COUCH_LEN)} long) parallel, {fr8(FR_Y)} in out to out, and between them glue and screw the two end rails (at {COUCH_X0} and {fr16(END_X[1])}) and the two cross rails (at {CROSS_X[0]:g} and {CROSS_X[1]:g}), all 3/4 x 3 1/2 on edge with the tops flush; two #8 x 2 1/2 in screws at each end of each. Check the diagonals match. The front rail stands {fr8(HS_W)} in back from where the deck\'s front edge will be (its front face is {fr8(FR_Y)} in out from the wall), so the hinge halves lie on bare deck. Glue and screw the two posts to the front rail ({fr8(POST_Y[1]-FR_Y)} in proud of its face), fit the T-nuts and feet, and screw the feet in so each post and foot is about {fr8(BR_Z0)} in to start.',
 f'<b>Cut the lid opening, glue the lid ledges and the hinge strip on, and put the deck on.</b> Cut the deck plywood in four pieces round the opening for the gear lid ({fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)} in, diagram C4). <b>Glue and screw the four lid ledges (7c) flat under the plywood</b> around the opening, centered on its edges (3/4 in under the plywood, 3/4 in into the opening): #8 x 1 1/4 in screws every 6 in up from below, in pilot holes. <b>Glue the hinge strip (7b) to the front edge of the plywood:</b> cut a #20 biscuit slot every 6 in in the plywood edge and the strip, glue and clamp it flush top and bottom, and wipe the squeeze-out off the underside before it sets; the deck is now {COUCH_LEN} x 26 overall. Lay it on the ladder (its front rail right behind the strip), glue and screw it down (#8 x 1 1/4 in every 8 in). Let the glue set a day.',
 f'<b>Make the backboard and glue it on (part 10):</b> from 3/4 in plywood mark a 26 in line and a 13 in radius from its middle with a pencil on a string, cut the half disc with a jigsaw, sand and seal the edges. Stand it on the deck at its rear end ({fr8(BB_X0)} to {fr8(BB_X1)} in along, right over the west end rail, its rear face flush with the deck\'s end), with waterproof glue under its flat edge, and screw the two mending plates (1 1/2 x 6 in) on its rear face at {BB_PLATE_Y[0]:g} and {BB_PLATE_Y[1]:g} in out from the wall: two #8 x 5/8 screws into the plywood above the deck and two into the rail\'s face below it, in pilot holes. Check it is square to the deck; the cushions will end against its front face. Nothing shows on the cushion side.',
 '<b>Lift the frame in:</b> the back rail goes onto the three blocks, the east end onto the cleat, the front posts on the floor. Adjust the two feet until the tops of the rails are level (use a level on the front rail and a straightedge from the front rail to the cleat). Check the gear box underneath: nothing of the frame may touch it (the deck is 3 1/4 in over its tallest unit), and nothing may stand in the kept-clear zone on its west side.',
 '<b>Fit the dowels:</b> glue a 3/8 x 1 in dowel into the top of each wall block, and drill matching 3/8 in holes, 3/4 in deep, in the underside of the back rail over each block and in the underside of the east end rail over the cleat\'s two dowels. Nothing is screwed: the back stands on the three blocks, the front on its two posts, and the east end on the cleat.',
 '<b>Try it in place:</b> lift the gear lid out and put it back: it must sit flat on its four ledges, flush with the deck, and not rock. Then put a person on the front edge of the deck over the box (the middle of the lid\'s front side, the longest span between a post and the cleat is about 31 in): it should feel solid, with no more than about 1/16 in of give. If it springs more, glue a second 3/4 x 3 1/2 rail under the deck beside the first.',
 '<b>To take the couch out:</b> unhook the two hold-down straps (the cam buckles), take the cushions off, pull the five hinge pins of the hanging leaf with pliers and lift it off its hinges (about 33 lb with its legs: one person can, two is easier), and lift the gear lid out of its opening. Then two people lift the whole frame straight up off its dowels, one with a hand in the handhold under the backboard (the handholds are not drawn) and the other in the opening the lid left (about 40 lb), and carry it out end first through the rear doors (its cross-section is about 26 x 21 in, 34 in high at the middle of the half-moon backboard). Everything else, the gear box, the gear, the battery, the cleat and the wall blocks, stays. To put it back, lower the frame so the dowels find their holes, set the lid in its opening, then hang the leaf on its hinges and push the five pins in (and fit their clips).',
]
def _c5_html():
    pt='<table><tr><th>#</th><th>Part</th><th>Material</th><th>Size (in)</th><th>Qty</th><th>Notes</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a,b,c,d,e,f in _PARTS5)+'</table>'
    st='<ol>'+''.join(f'<li>{x}</li>' for x in _STEPS5)+'</ol>'
    svg=['<svg viewBox="0 0 1000 1700" role="img"><title>The removable couch base: the frame, the wall blocks, the cleat, the deck and the gear box under it</title>','<defs><marker id="c4a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>',_aisle5(),_section5(),_plan5(),_detail5(),_bb5(),'</svg>']
    return ('<h3>Driver side: the removable couch base (frame, wall blocks and deck), how to make it</h3>\n<div class="wide">'+'\n'.join(svg)+'</div>\n'
     f'<p>The couch base is a separate piece from the gear box (diagram C4), and it does not rest on the box (user, 2026-11-30: the box has only a top and two sides, with the gear on top, so it cannot carry the couch). The gear box, with the battery on the floor under it, is permanent, and so are the wall blocks and the cleat on the closet\'s panel. The couch base, a ladder of rails with the deck glued on top, lifts up and out of the van in one piece once its leaf has been lifted off its hinges and the gear lid out of its opening, and when it is set down it just sits: nothing is screwed to the van, and dowels in the block tops and the cleat fit holes in its underside so it cannot slide. <b>The frame</b> is a full-length back rail ({fr8(COUCH_LEN)} in, 3/4 x 3 1/2 on edge) that rests on three wall blocks, which are 2x2 posts standing on the floor against the wall at {BLK_X[0]}, {BLK_X[1]} (if needed) and {BLK_X[2]} in from the back mark, a full-length front rail {fr8(FR_Y)} in out, an end rail at each end and two cross rails. The couch is {COUCH_LEN} in long, from {COUCH_X0} to {C0} in: it lost 5 in at the rear end for the nook behind it. <b>What holds it up:</b> at the back the three wall blocks, at the front two posts (at {POST_X[0]} and {fr16(POST_X[1])} in along, the second just west of the {fr8(LEFT_CLEAR)} in kept clear beside the box), and at the east end a cleat on the closet\'s west face ({fr8(CLEAT_Z1)} in up); the wall carries none of the weight and the gear box carries none. The longest span between supports is about 32 in, from the post at {fr16(POST_X[1])} (or the block at {BLK_X[2]}) to the cleat, which a 3/4 x 3 1/2 hardwood rail with plywood glued on it spans with a rough hand figure of about 1/64 in of sag at 75 lb. <b>The leaf\'s hinges</b> (user, 2026-11-30: a blocking strip for the hinges) screw up into the <b>hinge strip</b>, a 3/4 x 1 1/2 in hardwood board that forms the front {fr8(HS_W)} in of the deck, glued edge to edge to the plywood, so the hinge line stays at the deck\'s underside and the leaf stays 20 in; the front rail runs right behind it. <b>The deck</b> (3/4 in plywood, {COUCH_LEN} x {fr8(HS_Y0)} in four pieces around the opening for the gear lid, and the hinge strip in front of it, with the leaf and cushions of diagrams C, C2 and C3) is glued and screwed to the rails, so deck and frame are one piece of about 40 lb (without the leaf and the lid) that two people can lift. Because it only sits, add two straps to hold it down when you drive.</p>\n'
     '<p><b>Parts</b> (the numbers 1 and 2 on the drawing are the wall blocks and the gear box):</p>\n'+pt+'\n<p><b>How to build it, in order:</b></p>\n'+st+
     f'\n<p><b>Not settled:</b> how stiff the frame feels over its longest span (a rough hand figure: test it with a person before the cushions go on), the weights (about 40 lb for the frame and deck, about 33 lb for the leaf with its legs and about 10 lb for the lid are estimates), and the hold-down straps (drawn now, user 2026-11-30: \'show me\'; the places, sizes and hardware are my suggestion), the backboard (shape given by you, size and fixing mine) and how well the cleat holds (the closet\'s panel is 1/2 in, so its screws bite 1/4 in and the glue does the work).</p>\n')
_h=open((ROOT+'/sides.html')).read()
assert '<h2>2. Passenger side</h2>' in _h
_h=_h.replace('<h2>2. Passenger side</h2>',_c5_html()+'<h2>2. Passenger side</h2>',1)
open((ROOT+'/sides.html'),'w').write(_h)
