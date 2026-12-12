# C4: the gear box (a top plate on two plywood sides, the gear on top, the battery under it), reached from the top through a loose lid in the deck (user, 2026-11-30), how to make it.
# Three drawings in one: from the aisle with the leaf off (parts and the height stack), from above, and a side section with the lid in place and with it lifted off. All numbers come from shelfdata.py (the same formulas as layout() in ia_core.js).
INK='#2C2C2A'; AMB='#B45309'; BRN='#8A6B4D'; PLY='#E3C48F'; RED='#A32D2D'; BLU='#185FA5'; GRY='#9A9DA3'; PUR='#534AB7'; HRD='#C9A263'
def _t(x,y,s,sz=10,col=INK,anchor='middle',w=400,extra=''):
    return f'<text class="ts" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{sz}px;font-weight:{w};fill:{col};paint-order:stroke;stroke:#fff;stroke-width:3px" {extra}>{s}</text>'
def _r(x,y,w,h,fill='none',stroke=INK,sw=1.2,dash='',fo=1):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" fill="{fill}" fill-opacity="{fo}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def _l(x1,y1,x2,y2,col=INK,sw=1.2,dash='',mk=''):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"{d} {mk}/>'
_MK='marker-start="url(#c4a)" marker-end="url(#c4a)"'
_UNITS=[(DC,'DC-DC charger','16 x 9 x 4 1/2'),(INV,'Inverter','14 13/16 x 7 11/16 x 3 7/8'),(CHG,'Shore charger','9 1/2 x 7 x 4')]

def _front():
    S=12.0; OX=60; FLY=330
    X=lambda x: OX+S*(x-38); Z=lambda z: FLY-S*z
    o=[]; a=o.append
    a(_t(OX,26,'Seen from the aisle with the leaf off (the front of the gear box under the deck)',13,INK,'start',700))
    a(_l(X(38),Z(0),X(78),Z(0),INK,2.5))
    # wheel well behind, battery
    pts=[(42,0),(76,0),(76,2),(66.75,7.5),(51.25,7.5),(42,2)]
    a('<polygon points="'+' '.join(f'{X(x):.1f},{Z(z):.1f}' for x,z in pts)+f'" fill="#D8B79A" fill-opacity=".6" stroke="{BRN}" stroke-width="1.2"/>')
    a(_t(X(43.2),Z(.7),'wheel well (behind)',9,'#5A3A00','start'))
    a(_r(X(BAT[0]),Z(9.5),S*(BAT[1]-BAT[0]),S*9.5,'#F2B84B',AMB,1.4,'4 3',.45)); a(_t(X(62.5),Z(4.4),'battery 21 x 10 x 9 1/2 (on the floor, under the plate)',10,'#5A3A00'))
    # the closet's outside wall against the box's east side
    a(_r(X(74),Z(19.5),S*2.4,S*19.5,GRY,INK,1.2,'',.55)); a(_t(X(75.2),Z(14.5),'closet',9.5,INK,'middle',400,f'transform="rotate(-90 {X(75.2):.1f} {Z(14.5):.1f})"'))
    # the box: two sides under the plate, no back and no front
    a(_r(X(BOX_X0),Z(BOX_ZB),S*BOX_T,S*BOX_ZB,PLY,INK,1.3,'',1)); a(_r(X(BOX_X1-BOX_T),Z(BOX_ZB),S*BOX_T,S*BOX_ZB,PLY,INK,1.3,'',1))
    a(_t(X(BOX_X0+BOX_T/2)+3,Z(6),'sides 3/4 ply',9,INK,'middle',400,f'transform="rotate(-90 {X(BOX_X0+BOX_T/2)+3:.1f} {Z(6):.1f})"'))
    a(_r(X(BOX_X0),Z(BOX_ZT),S*(BOX_X1-BOX_X0),S*BOX_T,'#D6B27A',INK,1.4,'',1)); a(_t(X(55),Z(BOX_ZB)+S*BOX_T/2+3,f'top plate 3/4 ply, {fr8(BOX_X1-BOX_X0)} x {fr8(BOX_D)}',9.5,INK,'middle',700))
    # the parts on the box's west (left) face: they stick out about 4 3/4 in
    a(_r(X(BOX_X0-LEFT_PARTS),Z(LEFT_Z[1]),S*LEFT_PARTS,S*(LEFT_Z[1]-LEFT_Z[0]),'#8A8F96',INK,1.3,'4 3',.6)); [a(_t(X(BOX_X0-LEFT_PARTS/2),Z((LEFT_Z[0]+LEFT_Z[1])/2)+3+13*(k-1),w,8.5,INK,'middle',700)) for k,w in enumerate(('TS-30,','AC panel,','fuse block'))]
    a(_r(X(BOX_X0-LEFT_CLEAR),Z(BOX_ZT),S*LEFT_CLEAR,S*BOX_ZT,'none',RED,1.2,'4 3',1)); a(_t(X(BOX_X0-LEFT_CLEAR)+2,Z(BOX_ZT)-5,f'kept clear {fr8(LEFT_CLEAR)} in',9.5,RED,'start',700))
    # the gear on the plate (the real board)
    for u,nm,dm in ((INV,'Inverter','3 7/8 tall'),(DC,'DC-DC','4 1/2 tall')):
        a(_r(X(u['x0']),Z(BOX_ZT+u['h']),S*(u['x1']-u['x0']),S*u['h'],'#F6C28B',AMB,1.6,'',.7)); a(_t(X((u['x0']+u['x1'])/2),Z(BOX_ZT+u['h'])-4 if u is DC else Z(BOX_ZT+u['h']/2)+3,f'{nm}, {dm}',9.5,'#5A2A00','middle',700))
    for u,nm in ((BUS_R,'+ bus'),(BUS_K,'- bus')):
        a(_r(X(u['x0']),Z(BOX_ZT+u['h']),S*(u['x1']-u['x0']),S*u['h'],'#D93025' if u is BUS_R else '#555',INK,1.2,'',.9)); a(_t(X((u['x0']+u['x1'])/2),Z(BOX_ZT+u['h'])-3,nm,8.5,INK,'middle',700))
    a(_r(X(BRKR['x0']),Z(BOX_ZT+BRKR['h']),S*(BRKR['x1']-BRKR['x0']),S*BRKR['h'],'#9C4FD0',INK,1.2,'',.85)); a(_t(X((BRKR['x0']+BRKR['x1'])/2),Z(BOX_ZT+BRKR['h'])-3,'100 A',8.5,INK,'middle',700))
    a(_r(X(CHG['x0']),Z(BOX_ZT+CHG['h']),S*(CHG['x1']-CHG['x0']),S*CHG['h'],'#F6C28B',AMB,1.8,'',.9)); a(_t(X((CHG['x0']+CHG['x1'])/2),Z(BOX_ZT+CHG['h']/2)+3,'Shore 4 tall',9,'#5A2A00','middle',700))
    # the couch base stands over it: deck in pieces around the lid's opening, the front rail under the deck, a post west of the clear zone, the east post at the closet in its floor socket
    a(_r(X(38),Z(DECK_T),S*(LID_X0-38),S*.75,BRN,'#3E230B',1,'',.9)); a(_r(X(LID_X1),Z(DECK_T),S*(74-LID_X1),S*.75,BRN,'#3E230B',1,'',.9))
    a(_r(X(LID_X0),Z(DECK_T),S*(LID_X1-LID_X0),S*.75,HRD,'#3E230B',1.4,'',.95)); a(_t(X((LID_X0+LID_X1)/2),Z(DECK_T)-6,'loose lid (lifts straight up and off)',9.5,INK,'middle',700))
    a(_r(X(38),Z(DECK_U),S*(74-38),S*BR_H,'none',BRN,1.1,'3 3',1)); a(_t(X(38.3),Z(DECK_U)+S*BR_H/2+3,f'front rail 2x4 under the deck ({fr8(BR_Z0)} to {fr8(DECK_U)} up)',9.5,INK,'start'))
    a(_r(X(SOCK_X0),Z(SOCK_T),S*SOCK_W,S*SOCK_T,HRD,INK,1.2,'',1)); a(_t(X(74)+3,Z(SOCK_T)+9,'floor socket (east post)',9,INK,'start',700))
    a(_r(X(POST_X[1]),Z(BR_Z0),S*1.5,S*BR_Z0,HRD,INK,1.2,'',.9)); a(_t(X(POST_X[1]+.75),Z(BR_Z0/2)+3,'post',9,INK,'middle',400,f'transform="rotate(-90 {X(POST_X[1]+.75):.1f} {Z(BR_Z0/2)+3:.1f})"'))
    a(_r(X(POST_X[2]),Z(BR_Z0),S*1.5,S*BR_Z0,HRD,INK,1.2,'',.9)); a(_t(X(POST_X[2]+.75),Z(BR_Z0/2)+3,'east post',9,INK,'middle',400,f'transform="rotate(-90 {X(POST_X[2]+.75):.1f} {Z(BR_Z0/2)+3:.1f})"'))      # the east front post, in front of the gear box (user, 2026-12-01)
    a(_t(X(BOX_X0)+4,Z(DECK_T)+22,'the deck is 3 1/4 in over the gear and does not touch the box',9.5,INK,'start',700))
    # the height stack, right of the closet
    sx=X(79); st=[(0,9.5,'battery 9 1/2'),(9.5,BOX_ZB,f'gap {fr8(BOX_ZB-9.5)}'),(BOX_ZB,BOX_ZT,'plate 3/4'),(BOX_ZT,BOX_H,'tallest unit 4 1/2'),(BOX_H,DECK_U,f'air {fr8(AIR)}')]
    for (z0,z1,lab),dy in zip(st,(0,7,-3,0,0)):
        a(_l(sx,Z(z0),sx,Z(z1),RED,1.6)); a(_l(sx-4,Z(z1),sx+4,Z(z1),RED,1.2)); a(_t(sx+7,Z((z0+z1)/2)+3+dy,lab,9.5,RED,'start',700))
    a(_l(sx-4,Z(0),sx+4,Z(0),RED,1.2))
    a(_l(sx-14,Z(0),sx-14,Z(BOX_H),INK,1.6,'',_MK)); a(_t(sx-18,Z(BOX_H/2)+3,f'{fr8(BOX_H)} with the gear',10,INK,'end',700,f'transform="rotate(-90 {sx-18:.1f} {Z(BOX_H/2)+3:.1f})"'))
    return '\n'.join(o)

def _plan():
    S=8.0; OX=770; OY=60
    X=lambda x: OX+S*(x-38); Y=lambda y: OY+S*y
    o=[]; a=o.append
    a(_t(OX-4,26,'From above, driver wall at the top (deck and lid off)',13,INK,'start',700))
    a(_l(X(38),Y(0),X(78),Y(0),INK,4)); a(_t(X(39),Y(0)-6,'driver wall',9.5,INK,'start'))
    a(_r(X(42),Y(0),S*34,S*7,'#D8B79A',BRN,1.2,'',.7)); a(_t(X(76),Y(0)-6,'wheel well 42 to 76, under the back of the box',9.5,'#5A3A00','end'))
    a(_r(X(BAT[0]),Y(BAT_Y[0]),S*(BAT[1]-BAT[0]),S*(BAT_Y[1]-BAT_Y[0]),'#F2B84B',AMB,1.4,'4 3',.45)); 
    a(_r(X(74),Y(0),S*3,S*25,GRY,INK,1.2,'',.55)); a(_t(X(75.5),Y(12),'closet',9.5,INK,'middle',400,f'transform="rotate(-90 {X(75.5):.1f} {Y(12):.1f})"'))
    a(_r(X(BOX_X0-LEFT_CLEAR),Y(0),S*LEFT_CLEAR,S*BOX_D,'none',RED,1.2,'4 3',1)); a(_t(X(BOX_X0-LEFT_CLEAR)+3,Y(BOX_D)-5,f'kept clear {fr8(LEFT_CLEAR)} in',9.5,RED,'start',700))
    a(_r(X(BOX_X0-LEFT_PARTS),Y(LEFT_Y[0]),S*LEFT_PARTS,S*(LEFT_Y[1]-LEFT_Y[0]),'#8A8F96',INK,1.2,'4 3',.6)); a(_t(X(BOX_X0-LEFT_PARTS/2),Y(10)+3,'parts',8.5,INK,'middle',700))
    a(_r(X(BOX_X0),Y(0),S*(BOX_X1-BOX_X0),S*BOX_D,'#D6B27A',INK,1.4,'',.9)); a(_t(X(BOX_X0+12.5),Y(BOX_D)+14,f'top plate: {fr8(BOX_X1-BOX_X0)} x {fr8(BOX_D)} (sides under its ends, battery under)',9.5,INK,'middle',700))
    a(_r(X(BOX_X0),Y(0),S*BOX_T,S*BOX_D,PLY,INK,1,'',.9)); a(_r(X(BOX_X1-BOX_T),Y(0),S*BOX_T,S*BOX_D,PLY,INK,1,'',.9))
    a(_l(X(38),Y(CB_Y1),X(74),Y(CB_Y1),PUR,1.4,'6 3')); a(_t(X(38.5),Y(CB_Y1)+11,'couch front (the leaf hangs here)',9.5,PUR,'start'))
    a(_r(X(38),Y(47),S*22,S*5,'#9FC5C0',INK,1.2,'',.6)); a(_t(X(49),Y(50),'fridge, 21 deep (47 out)',9.5,INK))
    for u,nm in ((DC,'DC-DC'),(INV,'Inverter'),(CHG,'Charger')):
        a(_r(X(u['x0']),Y(u['y0']),S*(u['x1']-u['x0']),S*(u['y1']-u['y0']),'#F6C28B',AMB,1.5,'',.75)); a(_t(X((u['x0']+u['x1'])/2),Y((u['y0']+u['y1'])/2)+3,nm,9.5,'#5A2A00','middle',700))
    for u,nm,col in ((BUS_R,'+','#D93025'),(BUS_K,'-','#555'),(BRKR,'100 A','#9C4FD0')):
        a(_r(X(u['x0']),Y(u['y0']),S*(u['x1']-u['x0']),S*(u['y1']-u['y0']),col,INK,1.2,'',.85)); a(_t(X((u['x0']+u['x1'])/2),Y((u['y0']+u['y1'])/2)+3,nm,8,'#fff' if u is not BRKR else INK,'middle',700))
    a(_r(X(FSLOT_X0),Y(FSLOT_Y0),S*FSLOT_L,S*FSLOT_W,'#2B2D31','#2B2D31',1,'',.85,)); a(_t(X(FSLOT_X0)-4,Y((FSLOT_Y0+FSLOT_Y1)/2)+3,'finger slot 1 1/2 x 5',8.5,'#2B2D31','end',700))
    a(_r(X(LID_X0),Y(LID_Y0),S*(LID_X1-LID_X0),S*(LID_Y1-LID_Y0),'none',RED,1.8,'6 3',1)); a(_t(X((LID_X0+LID_X1)/2),Y(LID_Y1)+27,f'loose lid in the deck: {fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)}',10,RED,'middle',700))
    return '\n'.join(o)

def _section(OX,label,ymax,lifted):
    S=9.0; FLY=800
    Y=lambda y: OX+S*y; Z=lambda z: FLY-S*z
    o=[]; a=o.append
    a(_t(OX,478,label,13,INK,'start',700))
    a(_l(Y(0),Z(0),Y(ymax),Z(0),INK,2.5)); a(_l(Y(0),Z(0),Y(0),Z(26),INK,4)); a(_t(Y(0)+4,Z(25.4),'wall',9.5,INK,'start'))
    a(_r(Y(0),Z(7.5),S*7,S*7.5,'#D8B79A',BRN,1.2,'',.7)); a(_t(Y(3.5),Z(3.2),'well',9.5,'#5A3A00'))
    a(_r(Y(BAT_Y[0]),Z(9.5),S*(BAT_Y[1]-BAT_Y[0]),S*9.5,'#F2B84B',AMB,1.4,'4 3',.45)); a(_t(Y(12),Z(4.4),'battery',10,'#5A3A00'))
    # the box's side behind the cut (dashed): 20 deep and 11 3/4 tall with the well's notch at its back bottom corner
    a('<polygon points="'+' '.join(f'{Y(y):.1f},{Z(z):.1f}' for y,z in [(SIDE_NOTCH[0],0),(BOX_D,0),(BOX_D,BOX_ZB),(0,BOX_ZB),(0,SIDE_NOTCH[1]),(SIDE_NOTCH[0],SIDE_NOTCH[1])])+f'" fill="none" stroke="{BRN}" stroke-width="1.1" stroke-dasharray="4 3"/>')
    a(_t(Y(BOX_D)-4,Z(2)+3,'side (notched for the well)',9,BRN,'end'))
    # the top plate, cut through
    a(_r(Y(0),Z(BOX_ZT),S*BOX_D,S*BOX_T,'#D6B27A',INK,1.4,'',1)); a(_t(Y(BOX_D)+3,Z(BOX_ZB)-S*BOX_T/2+6,'plate',9,INK,'start'))
    # the gear (the board, cut at its middle)
    for u,nm,dy in ((INV,'inv.',0),(DC,'DC-DC',-9),(CHG,'chg.',0)):
        a(_r(Y(u['y0']),Z(BOX_ZT+u['h']),S*(u['y1']-u['y0']),S*u['h'],'#F6C28B',AMB,1.5,'',.6)); a(_t(Y((u['y0']+u['y1'])/2),Z(BOX_ZT+u['h']/2)+3+dy,nm,8,'#5A2A00','middle',700))
    # the deck in pieces around the lid's opening
    a(_r(Y(0),Z(DECK_T),S*LID_Y0,S*.75,BRN,'#3E230B',1,'',.9)); a(_r(Y(LID_Y1),Z(DECK_T),S*(HS_Y0-LID_Y1),S*.75,BRN,'#3E230B',1,'',.9))
    lift=0 if not lifted else 6.0
    for ly0,ly1 in ((LID_Y0+.125,FSLOT_Y0),(FSLOT_Y1,LID_Y1-.125)): a(_r(Y(ly0),Z(DECK_T+lift),S*(ly1-ly0),S*.75,HRD,'#3E230B',1.4,'',.95))      # the lid, cut through its finger slot
    a(_t(Y((LID_Y0+FSLOT_Y0)/2),Z(DECK_T+lift)-6,'lid',9.5,INK,'middle',700)); a(_t(Y((FSLOT_Y0+FSLOT_Y1)/2),Z(DECK_U)+24,'finger slot',8.5,'#2B2D31','middle',700)); a(_l(Y((FSLOT_Y0+FSLOT_Y1)/2),Z(DECK_U)+14,Y((FSLOT_Y0+FSLOT_Y1)/2),Z(DECK_T+lift)+S*.75+2,'#2B2D31',.8,'2 2'))
    for (_lx0,_lx1,ly0,ly1),_lh in ((LEDGES[0],LEDGE_H[0]),(LEDGES[1],LEDGE_H[1])): a(_r(Y(ly0),Z(DECK_U),S*(ly1-ly0),S*_lh,HRD,'#5A3A00',1,'',.9))      # the lid ledges (back: on edge against the 2x4 back rail's face; front: flat under the deck)
    # the front rail under the deck (behind the hinge strip), the hinge strip and the hanging leaf
    a(_r(Y(FR_Y-RAIL_T),Z(DECK_U),S*RAIL_T,S*3.5,'none',BRN,1,'3 3',1)); a(_r(Y(HS_Y0),Z(DECK_T),S*HS_W,S*.75,HRD,'#5A3A00',1.2,'',1))
    a(_r(Y(26),Z(DECK_U),S*.75,S*(DECK_U-.25),'#B07A2A','#5A3A00',1,'',.85)); a(f'<circle cx="{Y(26):.1f}" cy="{Z(DECK_U):.1f}" r="3.2" fill="{INK}"/>'); a(_t(Y(26.9),Z(DECK_U/2),'leaf',9.5,'#5A3A00','start'))
    if not lifted:
        a(_r(Y(0),Z(DECK_T+CUSH),S*26,S*CUSH,PUR,PUR,1,'',.18)); a(_t(Y(13),Z(DECK_T+2.5),'seat cushion',9.5,PUR))
    else:
        a(_r(Y(0),Z(DECK_T+CUSH+8),S*26,S*CUSH,PUR,PUR,1,'3 3',.18)); a(_t(Y(13),Z(DECK_T+CUSH+8-2.5),'seat cushion (lifted off)',9.5,PUR))
    return '\n'.join(o)

def _c4_svg():
    W=1160; H=815
    o=[f'<svg viewBox="0 0 {W} {H}" role="img"><title>The gear box: a top plate on two sides, the gear on top, the battery under it, and the lid in the deck</title>']
    o.append('<defs><marker id="c4a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>')
    o.append(_front()); o.append(_plan())
    o.append(_section(50,'Side section: lid in the deck, leaf hanging (wall left)',31,False))
    o.append(_section(450,'Side section: cushion and lid lifted off, gear open',31,True))
    o.append('</svg>')
    return '\n'.join(o)

_PARTS=[
 ('1','Top plate','3/4 in plywood',f'{fr8(BOX_X1-BOX_X0)} x {fr8(BOX_D)}','1',f'the plate the whole board sits on: {fr8(BOX_X0)} to {fr8(BOX_X1)} in along the wall, 0 to {fr8(BOX_D)} out; saw it square (check the diagonals)'),
 ('2','Sides','3/4 in plywood',f'{fr8(BOX_D)} x {fr8(BOX_ZB)}, with a {fr8(SIDE_NOTCH[0])} x {fr8(SIDE_NOTCH[1])} notch','2',f'one at each end under the plate, {fr8(BOX_D)} deep and {fr8(BOX_ZB)} tall; the notch is cut out of the back bottom corner of each (the wheel well, 7 1/2 up and 7 out, is under the back of the box); the west one carries the TS-30, the AC panel and the fuse block on its outer face; the east one stands against the closet\'s outside wall'),
 ('3','Corner strips','3/4 x 3/4 in hardwood',f'{fr8(BOX_D)} long','2','glued and screwed into the inside corners where each side meets the plate, to stop the box racking along the wall (it has no back and no front); my suggestion'),
 ('4','Floor cleat','3/4 x 1 1/2 in hardwood',f'{fr8(BOX_D)} long','1',f'against the outside of the west side (at {fr8(BOX_X0-1.5)} to {fr8(BOX_X0)} in), glued and screwed to the side (#8 x 1 1/4 every 6 in) and screwed to the floor (#10 x 2 in, about 4); bolt into a floor anchor or crossmember where you can find one, the box carries the gear and the battery sits under it; my suggestion'),
 ('5','Gear lid','3/4 in plywood, with the deck\'s finish',f'{fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)}','1',f'sits in an opening of that size in the deck ({fr16(LID_X0)} to {fr16(LID_X1)} in along the wall, which is {fr16(LID_X0-COUCH_X0)} to {fr16(LID_X1-COUCH_X0)} in from the deck\'s west end; {fr16(LID_Y0)} to {fr16(LID_Y1)} out from the wall), 1/8 in clearance all round; a finger slot through it ({fr8(FSLOT_W)} x {fr8(FSLOT_L)} in, rounded ends, centered across the lid, its front edge {fr8(FSLOT_BACK)} in behind the lid\'s front edge so the fingertips hook under the lid in front of it, {fr8(FSLOT_HOOK)} in clear of the front ledge); it rests on four 3/4 x 1 1/2 in hardwood ledges glued flat under the deck all round the opening (part 7c of C5): lift the seat cushion off, then the lid straight up and off. The deck around it is four pieces (the west part, the east strip and a strip behind and in front of the lid), see C5'),
 ('6','Hardware','','','','all the sizes and counts are in the hardware tables of diagram C6 (HW1 to HW20): #8 screws for the box and the strips, #10 x 2 for the floor, #10 pan head screws and washers through the units\' mounting ears, wood glue, cable clamps, adhesive-lined heat shrink'),
]
_STEPS=[
 f'<b>Mark the box on the floor</b> after the subfloor is down: {fr16(BOX_X0)} to {fr16(BOX_X1)} in from the back, 0 to {fr8(BOX_D)} out from the wall, its east side against the closet\'s west face ({fr8(BOX_X1)} in). The wheel well (42 to 76 in along, 7 out, 7 1/2 up) is under the back of the box, so the sides have a notch there (the plan\'s Does it fit check).',
 f'<b>Cut the plate, the sides and the strips.</b> The plate {fr8(BOX_X1-BOX_X0)} x {fr8(BOX_D)}; two sides {fr8(BOX_D)} x {fr8(BOX_ZB)}, each with a {fr8(SIDE_NOTCH[0])} x {fr8(SIDE_NOTCH[1])} in notch cut out of the back bottom corner (the corner at the wall and the floor); two corner strips {fr8(BOX_D)} long. Check the two sides match exactly.',
 f'<b>Build the box upside down on the bench.</b> Lay the plate face down, set the two sides on their top edges at its ends (outside faces flush with the plate\'s ends, back edges flush), and glue and screw down through the plate into each side (#8 x 1 5/8 every 4 in), then glue and screw a corner strip into each inside corner. Check the diagonals and that the sides are square to the plate. The box is {fr8(BOX_H-GEAR_H)} tall, with no back and no front.',
 f'<b>Set the battery, then the box over it.</b> The battery ({fr16(BAT[1]-BAT[0])} x {fr16(BAT_Y[1]-BAT_Y[0])} x 9 1/2) stands on the floor {fr16(BAT[0])} to {fr16(BAT[1])} in along the wall and {BAT_Y[0]} to {BAT_Y[1]} out, in front of the wheel well; it leaves {fr8(BOX_ZB-9.5)} in under the plate for the terminals and lugs. Slide the box over it from the front, east side to the closet\'s west face and the notches over the wheel well.',
 f'<b>Fix the box.</b> Glue and screw the floor cleat to the outside of the west side and down into the floor\'s ribs (find them first); screw the east side to the closet\'s outside panel from inside the box (three #8 x 1 in screws along it at 4 in up, 2, 10 and 18 in out, before the gear goes on: 3/4 in side + 1 in screw = 1/4 in into the 1/2 in closet panel; a longer screw would come out inside the closet). Check the plate is level and that the box does not rock.',
 f'<b>Set the gear on the plate as on your real board.</b> The inverter lengthwise across the plate at {fr16(INV["x0"])} to {fr16(INV["x1"])} in along the wall and {fr16(INV["y0"])} to {fr16(INV["y1"])} out; the red bus bar at {fr16(BUS_R["x0"])} to {fr16(BUS_R["x1"])} and the black one at {fr16(BUS_K["x0"])} to {fr16(BUS_K["x1"])} beside it; the DC-DC charger at {fr16(DC["x0"])} to {fr16(DC["x1"])} in, {fr16(DC["y0"])} to {fr16(DC["y1"])} out, the 100 A breaker at the east end ({fr16(BRKR["x0"])} to {fr16(BRKR["x1"])}); the shore charger at {fr16(CHG["x0"])} to {fr16(CHG["x1"])} in, {fr16(CHG["y0"])} to {fr16(CHG["y1"])} out (from your photo, good to about 2 in: re-measure the real board before you drill). Hold each unit down through its mounting ears (the 4 1/2 in DC-DC leaves {fr8(AIR)} in under the deck). Keep the inverter\'s fan side facing the front, where the leaf hangs: the leaf has a vent grille in front of the gear (4 x 12 in, 54 to 66 along, diagram C3).',
 f'<b>Put the TS-30, the AC panel and the fuse block on the west side\'s outer face</b>, 3 1/2 to 11 1/4 in up (the part of the face above the wheel well\'s notch is the back {fr8(SIDE_NOTCH[0])} in): they stick out about {fr8(LEFT_PARTS)} in, so keep {fr8(LEFT_CLEAR)} in west of that face ({fr16(BOX_X0-LEFT_CLEAR)} to {fr16(BOX_X0)} in along the wall) clear of everything, including the couch frame\'s posts. Screw each through the plywood with short screws (#8 x 5/8) so they do not come out on the inside.',
 'Wire it as fixed runs: the box does not move, so every cable from the battery and the starter battery, the chargers\' AC inputs and the inverter\'s AC output can be a fixed run (2/0 and 2 AWG cable bends about 4 in tight, so leave the bends room), tied down along the plate and the sides with clamps. Fuses stay fixed on the battery side: the Class T within 7 in of the post.',
 f'<b>Cut the lid\'s opening</b> in the deck ({fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)} in, see C5) and make the lid with 1/8 in clearance all round and the finger slot ({fr8(FSLOT_W)} x {fr8(FSLOT_L)} in, centered, {fr8(FSLOT_BACK)} in behind its front edge). Test it: lift the seat cushion off, hook your fingers in the slot and lift the lid straight up and out (no prying), reach every unit and every terminal from above, put the lid back; it should not rock or catch.']
def _c4_html():
    pt='<table><tr><th>#</th><th>Part</th><th>Material</th><th>Cut size (in)</th><th>Qty</th><th>Notes</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a,b,c,d,e,f in _PARTS)+'</table>'
    st='<ol>'+''.join(f'<li>{x}</li>' for x in _STEPS)+'</ol>'
    return ('<h3>Driver side: the gear box, how to make it</h3>\n<div class="wide">'+_c4_svg()+'</div>\n'
     f'<p>The inverter, the DC-DC charger and the shore charger sit on top of a plywood box, with the battery under it (user, 2026-11-30: "The box with the gear has a top and two sides only that go under the top. Then the parts are on top and on the left side of it with the battery under. The dimensions are 25 wide x 20 deep x 17 high", the height including the gear). The box is a {fr8(BOX_X1-BOX_X0)} x {fr8(BOX_D)} in top plate of 3/4 in plywood on two 3/4 in sides, {fr8(BOX_ZT)} in up to the top of the plate, so the tallest unit (the DC-DC, 4 1/2 in) reaches {fr8(BOX_H)}. It has no back and no front. Its east side is against the closet\'s outside wall ({fr8(BOX_X1)} in from the back) and the wheel well is under its back, so the sides are notched there. The TS-30, the AC panel and the fuse block are on the box\'s west (left) face and stick out about {fr8(LEFT_PARTS)} in, so {fr8(LEFT_CLEAR)} in west of that face is kept clear. The battery stays on the floor under the plate. The box carries the gear and nothing else: the couch base does not rest on it (the deck is {fr8(DECK_U)} up, {fr8(AIR)} in over the tallest unit). The loose lid in the deck is the box\'s top: lift the seat cushion off, then the lid, and every unit and terminal is open from above.</p>\n'
     '<p><b>Parts and cut list</b> (all sizes in inches; the same numbers as the interactive page, with the interactive page\'s 1/16 in rounding):</p>\n'+pt+
     '\n<p><b>How to build it, in order:</b></p>\n'+st+
     f'\n<p><b>Not settled:</b> the battery\'s real terminal height (the {fr8(BOX_ZB-9.5)} in gap over it assumes right-angle lugs), the real weights of the two chargers (28 lb is a guess apart from the inverter\'s 7.7 lb), where the cables enter the box, where the floor\'s ribs are under the box\'s floor cleat (it is screwed to the ribs, user 2026-11-30: find them first), the corner strips and the floor cleat, which are my suggestion, and the real depth of the TS-30 on the left face (about {fr8(LEFT_PARTS)} in is an estimate from the photo; the AC panel and the fuse block are accepted at the sizes drawn, user 2026-11-30: "no need to measure"). The vent in the leaf for the gear is the 4 x 12 in grille of diagram C3. A seated 6 ft head is 3 in under the wall cabinets (66 in up).</p>\n')
_h=open((ROOT+'/sides.html')).read()
assert '<h2>2. Passenger side</h2>' in _h
_h=_h.replace('<h2>2. Passenger side</h2>',_c4_html()+'<h2>2. Passenger side</h2>',1)
open((ROOT+'/sides.html'),'w').write(_h)
