# C4: the gear cabinet (two floor-mounted side panels) with the gear shelf fixed in it, reached from the top through a loose lid in the deck (user, 2026-11-29), how to make it.
# Three drawings in one: from the aisle with the leaf off (parts and the height stack), from above, and a side section with the lid in place and with it lifted off. All numbers come from shelfdata.py (the same formulas as layout() in ia_core.js).
INK='#2C2C2A'; AMB='#B45309'; BRN='#8A6B4D'; PLY='#E3C48F'; RED='#A32D2D'; BLU='#185FA5'; GRY='#9A9DA3'; PUR='#534AB7'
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
    X=lambda x: OX+S*(x-36); Z=lambda z: FLY-S*z
    o=[]; a=o.append
    a(_t(OX,26,'Seen from the aisle with the leaf off (the front of the cabinet under the deck)',13,INK,'start',700))
    a(_l(X(36),Z(0),X(77),Z(0),INK,2.5))
    # wheel well behind, battery
    pts=[(42,0),(76,0),(76,2),(66.75,7.5),(51.25,7.5),(42,2)]
    a('<polygon points="'+' '.join(f'{X(x):.1f},{Z(z):.1f}' for x,z in pts)+f'" fill="#D8B79A" fill-opacity=".6" stroke="{BRN}" stroke-width="1.2"/>')
    a(_r(X(BAT[0]),Z(9.5),S*(BAT[1]-BAT[0]),S*9.5,'#F2B84B',AMB,1.4,'4 3',.35)); a(_t(X(62.5),Z(4.4),'battery 21 x 10 x 9 1/2 (on the floor)',10,'#5A3A00'))
    # closet end panel and the divider
    a(_r(X(74),Z(19.5),S*2.4,S*19.5,GRY,INK,1.2,'',.55)); a(_t(X(75.2),Z(14.5),'closet',9.5,INK,'middle',400,f'transform="rotate(-90 {X(75.2):.1f} {Z(14.5):.1f})"'))
    a(_r(X(C0),Z(DECK_U),S*CB_T,S*DECK_U,PLY,INK,1.2,'',.95)); a(_t(X(C0)+S*CB_T+3,Z(5),'east panel',9.5,INK,'start'))
    a(_r(X(SH_DIV),Z(DECK_U),S*.75,S*DECK_U,PLY,INK,1.2,'',.9)); a(_t(X(SH_DIV)-3,Z(6),'west panel, 3/4 ply',9.5,INK,'end'))
    a(_r(X(SH_DIV)-S*1.5,Z(.75),S*1.5,S*.75,'#C9A263',INK,1.1,'',.95)); a(_t(X(SH_DIV)-S*1.5-3,Z(.4),'floor cleat',9,INK,'end'))
    a(_r(X(C0+CB_T),Z(.75),S*1.5,S*.75,'#C9A263',INK,1.1,'',.95))
    # deck: in pieces around the lid's opening (the lid just sits in it)
    a(_r(X(36),Z(DECK_T),S*(LID_X0-36),S*.75,BRN,'#3E230B',1,'',.9)); a(_r(X(LID_X1),Z(DECK_T),S*(74-LID_X1),S*.75,BRN,'#3E230B',1,'',.9))
    a(_r(X(LID_X0),Z(DECK_T),S*(LID_X1-LID_X0),S*.75,'#C9A263','#3E230B',1.4,'',.95)); a(_t(X((LID_X0+LID_X1)/2),Z(DECK_T)-6,'loose lid (lifts straight up and off)',9.5,INK,'middle',700))
    a(_t(X(36.3),Z(DECK_T)-24,f'deck {fr8(DECK_U)} to {fr8(DECK_T)} up',9.5,INK,'start'))
    # the east rail rests on a 3/4 x 1 in ledger on the closet panel; the west rail on two arms screwed to the west panel (the tray is narrower than the cabinet)
    a(_r(X(SH_DIV+.75),Z(SH_Z0),S*ARM_L,S*2.5,'#C9A263',INK,1.1,'',.95)); a(_t(X(SH_DIV+.75+ARM_L/2),Z(SH_Z0-2.5)+11,'arm',8.5,INK,'middle')); a(_r(X(SH_X1-.75),Z(SH_Z0),S*1.4,S*LEDGE_Z,'#C9A263',INK,1.1,'',.95))
    # tray: rails, plywood, gear
    a(_r(X(SH_X0),Z(SH_Z0+2.5),S*.75,S*2.5,PLY,INK,1.3,'',1)); a(_r(X(SH_X1-.75),Z(SH_Z0+2.5),S*.75,S*2.5,PLY,INK,1.3,'',1))
    a(_r(X(SH_X0+.75),Z(SH_Z1),S*(SH_X1-SH_X0-1.5),S*SH_T,PLY,INK,1.3,'',1))
    for u,nm,dm in (( INV,'Inverter','3 7/8 tall'),(DC,'DC-DC','4 1/2 tall')):
        a(_r(X(u['x0']),Z(SH_Z1+u['h']),S*(u['x1']-u['x0']),S*u['h'],'#F6C28B',AMB,1.6,'',.7)); a(_t(X((u['x0']+u['x1'])/2),Z(SH_Z1+u['h'])-4 if u is DC else Z(SH_Z1+u['h']/2)+3,f'{nm}, {dm}',9.5,'#5A2A00','middle',700))
    for u,nm in ((BUS_R,'+ bus'),(BUS_K,'- bus')):
        a(_r(X(u['x0']),Z(SH_Z1+u['h']),S*(u['x1']-u['x0']),S*u['h'],'#D93025' if u is BUS_R else '#555',INK,1.2,'',.9)); a(_t(X((u['x0']+u['x1'])/2),Z(SH_Z1+u['h'])-3,nm,8.5,INK,'middle',700))
    a(_r(X(BRKR['x0']),Z(SH_Z1+BRKR['h']),S*(BRKR['x1']-BRKR['x0']),S*BRKR['h'],'#9C4FD0',INK,1.2,'',.85)); a(_t(X((BRKR['x0']+BRKR['x1'])/2),Z(SH_Z1+BRKR['h'])-3,'100 A breaker',8.5,INK,'middle',700))
    a(_r(X(CHG['x0']),Z(SH_Z1+CHG['h']),S*(CHG['x1']-CHG['x0']),S*CHG['h'],'#F6C28B',AMB,1.8,'',.9)); a(_t(X((CHG['x0']+CHG['x1'])/2),Z(SH_Z1+CHG['h']/2)+3,'Shore 4 tall',9,'#5A2A00','middle',700))
    # the only thing across the opening under the deck: the 3/4 x 1 hardwood rail glued under it, 1 1/2 in behind the front edge (the hinge strip, the deck's front rim, carries the leaf's hinges)
    a(_r(X(RL_X0),Z(RL_Z1),S*(RL_X1-RL_X0),S*RL_H,'#C9A263',INK,1.5,'',1))
    a(_t(X(SH_X0-4),Z(DECK_T)+28,f'front rail 3/4 x {fr8(RL_H)}, glued under the deck 1 1/2 in behind the hinge strip, {fr8(RL_Z0-SH_Z1-DC["h"])} in over the tallest unit',9.5,INK,'start',700)); a(_l(X(SH_X0+4),Z(DECK_T)+18,X(SH_X0+4),Z(RL_Z0+.5),INK,1,'3 2'))
    a(_t(X(SH_X0-.3),Z(SH_Z0)+14,'rail 3/4 x 2 1/2',9.5,INK,'start'))
    a(_t(X(55),Z(SH_Z1)+S*SH_T+13,'tray: 1/2 in ply',9.5,INK,'middle'))
    # the height stack, right of the closet
    sx=X(79); st=[(0,9.5,'battery 9 1/2'),(9.5,SH_Z0,f'gap {fr8(SH_G)}'),(SH_Z0,SH_Z1,'ply 1/2'),(SH_Z1,SH_Z1+4.5,'tallest unit 4 1/2'),(SH_Z1+4.5,DECK_U,f'air {fr8(AIR)} (rail 1/2 over the unit)')]
    for (z0,z1,lab),dy in zip(st,(0,7,-3,0,0)):
        a(_l(sx,Z(z0),sx,Z(z1),RED,1.6)); a(_l(sx-4,Z(z1),sx+4,Z(z1),RED,1.2)); a(_t(sx+7,Z((z0+z1)/2)+3+dy,lab,9.5,RED,'start',700))
    a(_l(sx-4,Z(0),sx+4,Z(0),RED,1.2))
    a(_l(sx-14,Z(0),sx-14,Z(DECK_U),INK,1.6,'',_MK)); a(_t(sx-18,Z(DECK_U/2)+3,f'{fr8(DECK_U)} under the deck',10,INK,'end',700,f'transform="rotate(-90 {sx-18:.1f} {Z(DECK_U/2)+3:.1f})"'))
    return '\n'.join(o)

def _plan():
    S=8.0; OX=730; OY=60
    X=lambda x: OX+S*(x-36); Y=lambda y: OY+S*y
    o=[]; a=o.append
    a(_t(OX-4,26,'From above, driver wall at the top (deck and lid off)',13,INK,'start',700))
    a(_l(X(36),Y(0),X(77),Y(0),INK,4)); a(_t(X(37),Y(0)-6,'driver wall',9.5,INK,'start'))
    a(_r(X(42),Y(0),S*34,S*7,'#D8B79A',BRN,1.2,'',.7)); a(_t(X(59),Y(3.7),'wheel well',9.5,'#5A3A00'))
    a(_r(X(BAT[0]),Y(7),S*21,S*10,'#F2B84B',AMB,1.4,'4 3',.45)); a(_t(X(62.5),Y(15.6),'battery',9.5,'#5A3A00'))
    a(_r(X(74),Y(0),S*3,S*25,GRY,INK,1.2,'',.55)); a(_t(X(75.5),Y(12),'closet',9.5,INK,'middle',400,f'transform="rotate(-90 {X(75.5):.1f} {Y(12):.1f})"'))
    a(_r(X(SH_DIV),Y(0),S*.75,S*(HATCH_Y+.75),PLY,INK,1.2,'',.9)); a(_t(X(SH_DIV)-2,Y(4),'west panel',9.5,INK,'end'))
    a(_r(X(C0),Y(0),S*CB_T,S*(HATCH_Y+.75),PLY,INK,1.2,'',.95))
    for _ay in (SH_Y0+.5,SH_Y1-1.25): a(_r(X(SH_DIV+.75),Y(_ay),S*ARM_L,S*.75,'#C9A263',INK,1,'',.9))
    a(_l(X(36),Y(HATCH_Y+.75),X(74),Y(HATCH_Y+.75),PUR,1.4,'6 3')); a(_t(X(36.5),Y(HATCH_Y+.75)+11,'couch front (the leaf hangs here)',9.5,PUR,'start'))
    a(_r(X(36),Y(47),S*22,S*5,'#9FC5C0',INK,1.2,'',.6)); a(_t(X(47),Y(50),'fridge, 21 deep (47 out)',9.5,INK))
    a(_r(X(SH_X0),Y(SH_Y0),S*(SH_X1-SH_X0),S*(SH_Y1-SH_Y0),PLY,INK,1.4,'',.9))
    a(_r(X(SH_X0),Y(SH_Y0),S*.75,S*(SH_Y1-SH_Y0),'#C9A263',INK,1,'',.9)); a(_r(X(SH_X1-.75),Y(SH_Y0),S*.75,S*(SH_Y1-SH_Y0),'#C9A263',INK,1,'',.9))
    for u,nm in ((DC,'DC-DC'),(INV,'Inverter'),(CHG,'Charger')):
        a(_r(X(u['x0']),Y(u['y0']),S*(u['x1']-u['x0']),S*(u['y1']-u['y0']),'#F6C28B',AMB,1.5,'',.75)); a(_t(X((u['x0']+u['x1'])/2),Y((u['y0']+u['y1'])/2)+3,nm,9.5,'#5A2A00','middle',700))
    for u,nm,col in ((BUS_R,'+','#D93025'),(BUS_K,'-','#555'),(BRKR,'100 A','#9C4FD0')):
        a(_r(X(u['x0']),Y(u['y0']),S*(u['x1']-u['x0']),S*(u['y1']-u['y0']),col,INK,1.2,'',.85)); a(_t(X((u['x0']+u['x1'])/2),Y((u['y0']+u['y1'])/2)+3,nm,8,'#fff' if u is not BRKR else INK,'middle',700))
    a(_r(X(LID_X0),Y(LID_Y0),S*(LID_X1-LID_X0),S*(LID_Y1-LID_Y0),'none',RED,1.8,'6 3',1)); a(_t(X((LID_X0+LID_X1)/2),Y(LID_Y1)+13,f'loose lid in the deck: {fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)}',10,RED,'middle',700))
    return '\n'.join(o)

def _section(OX,label,ymax,lifted):
    S=9.0; FLY=800
    Y=lambda y: OX+S*y; Z=lambda z: FLY-S*z
    o=[]; a=o.append
    a(_t(OX,478,label,13,INK,'start',700))
    a(_l(Y(0),Z(0),Y(ymax),Z(0),INK,2.5)); a(_l(Y(0),Z(0),Y(0),Z(26),INK,4)); a(_t(Y(0)+4,Z(25.4),'wall',9.5,INK,'start'))
    a(_r(Y(0),Z(7.5),S*7,S*7.5,'#D8B79A',BRN,1.2,'',.7)); a(_t(Y(3.5),Z(3.2),'well',9.5,'#5A3A00'))
    a(_r(Y(7),Z(9.5),S*10,S*9.5,'#F2B84B',AMB,1.4,'4 3',.45)); a(_t(Y(12),Z(4.4),'battery',10,'#5A3A00'))
    # the west panel behind (dashed), the deck in pieces around the lid's opening
    a(_r(Y(0),Z(DECK_U),S*HATCH_Y,S*DECK_U,'none',BRN,1,'3 3',1))
    a(_r(Y(0),Z(DECK_T),S*LID_Y0,S*.75,BRN,'#3E230B',1,'',.9)); a(_r(Y(LID_Y1),Z(DECK_T),S*(26-LID_Y1),S*.75,BRN,'#3E230B',1,'',.9))
    lift=0 if not lifted else 6.0
    a(_r(Y(LID_Y0),Z(DECK_T+lift),S*(LID_Y1-LID_Y0),S*.75,'#C9A263','#3E230B',1.4,'',.95)); a(_t(Y((LID_Y0+LID_Y1)/2),Z(DECK_T+lift)-6,'lid',9.5,INK,'middle',700))
    # the hanging leaf and its hinge under the deck's front edge
    a(_r(Y(26),Z(DECK_U),S*.75,S*(DECK_U-.25),'#B07A2A','#5A3A00',1,'',.85)); a(f'<circle cx="{Y(26):.1f}" cy="{Z(DECK_U):.1f}" r="3.2" fill="{INK}"/>'); a(_t(Y(26.9),Z(DECK_U/2),'leaf',9.5,'#5A3A00','start'))
    # seat cushion: on the deck, or lifted off
    if not lifted:
        a(_r(Y(0),Z(DECK_T+CUSH),S*26,S*CUSH,PUR,PUR,1,'',.18)); a(_t(Y(13),Z(DECK_T+2.5),'seat cushion',9.5,PUR))
    else:
        a(_r(Y(0),Z(DECK_T+CUSH+8),S*26,S*CUSH,PUR,PUR,1,'3 3',.18)); a(_t(Y(13),Z(DECK_T+CUSH+8-2.5),'seat cushion (lifted off)',9.5,PUR))
    # tray on a ledger on the panel (edge-on, the ledger is behind), gear
    a(_r(Y(SH_Y0),Z(SH_Z1),S*(SH_Y1-SH_Y0),S*SH_T,PLY,INK,1.3,'',1)); a(_r(Y(SH_Y0),Z(SH_Z1+.75),S*.75,S*.75,PLY,INK,1.1,'',1))
    a(_r(Y(SH_Y0),Z(SH_Z0+2.5),S*(SH_Y1-SH_Y0),S*2.5,'none',BRN,1,'3 3',1))
    for u,nm,dy in ((INV,'inv.',0),(DC,'DC-DC',-9),(CHG,'chg.',0)):
        a(_r(Y(u['y0']),Z(SH_Z1+u['h']),S*(u['y1']-u['y0']),S*u['h'],'#F6C28B',AMB,1.5,'',.6))
        a(_t(Y((u['y0']+u['y1'])/2),Z(SH_Z1+u['h']/2)+3+dy,nm,8,'#5A2A00','middle',700))
    return '\n'.join(o)

def _c4_svg():
    W=1160; H=815
    o=[f'<svg viewBox="0 0 {W} {H}" role="img"><title>The gear cabinet and its fixed shelf: parts, height stack and the lid in the deck</title>']
    o.append('<defs><marker id="c4a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>')
    o.append(_front()); o.append(_plan())
    o.append(_section(50,'Side section: lid in the deck, leaf hanging (wall left)',31,False))
    o.append(_section(450,'Side section: cushion and lid lifted off, gear open',31,True))
    o.append('</svg>')
    return '\n'.join(o)

_PARTS=[
 ('1','Tray','1/2 in birch plywood',f'{fr16(SH_X1-SH_X0-1.5)} x {fr16(SH_Y1-SH_Y0)}','1','the floor of the shelf; the long way runs along the wall; saw it square (check the diagonals)'),
 ('2','End rails','3/4 x 2 1/2 in hardwood (a 1x3 on edge)',f'{fr16(SH_Y1-SH_Y0)} long','2','glue and screw to the tray ends (#8 x 1 1/4 every 3 in), bottoms flush with the tray; they rest on the ledgers (part 4)'),
 ('3','Rear lip','3/4 x 3/4 in hardwood',f'{fr16(SH_X1-SH_X0-1.5)}','1','glued on top of the tray\'s rear edge between the rails; stops the units sliding back and stiffens the edge'),
 ('4','Ledger and arms','3/4 x 1 in hardwood (the ledger); 3/4 x 2 1/2 in hardwood on edge (the arms)',f'ledger {fr16(SH_Y1-SH_Y0)} long; 2 arms {fr16(ARM_L+.5)} long','1 + 2','the ledger on the inner face of the closet end panel, its top '+fr8(SH_Z0)+' in up (1 in over the battery top), glued and screwed (#8 x 1 1/4 every 4 in); the tray is narrower than the cabinet, so its west rail rests on two arms screwed to the inner face of the west panel (3 #8 x 1 1/4 screws each, one near the tray\'s rear edge and one near its front), their tops at the same height and their ends under the rail; the rails are screwed down into the ledger and the arms'),
 ('5','Gear lid','3/4 in plywood, with the deck\'s finish',f'{fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)}','1',f'sits in an opening of that size in the deck ({fr16(LID_X0)} to {fr16(LID_X1)} in along the wall, {fr16(LID_Y0)} to {fr16(LID_Y1)} out), 1/8 in clearance all round; a finger slot at its front edge; it just sits there: lift the seat cushion off, then the lid straight up and off. The deck around it is four pieces (the west part, the east part and a strip behind and in front of the lid), see C5'),
 ('6','West side panel','3/4 in plywood',f'{fr8(CB_H)} x {fr8(CB_Y1)}','1',f'stands on the floor from the wall to the cabinet front (26 deep) at {fr16(SH_DIV)} to {fr16(SH_DIV+.75)} in; west of the wheel well (42 in) and 4 in past the lawn chairs; two 3/8 in dowels in its top edge locate the couch deck'),
 ('7','East side panel','3/4 in plywood',f'{fr8(CB_H)} x {fr8(CB_Y1)}','1','the couch\'s end panel next to the closet at 74 in (the closet is 25 deep, so a 1 in strip on its front makes the panel 26); the closet\'s own side; two 3/8 in dowels in its top edge'),
 ('8','Floor cleats','3/4 x 1 1/2 in hardwood',f'{fr8(CB_Y1)} long','2','one on the outer side of each panel (west of the west panel, on the closet side of the east one), glued and screwed to the panel (#8 x 1 1/4 every 6 in) and screwed to the floor (#10 x 2 in, about 5 each, into the subfloor; use bolts into the van\'s floor anchors or crossmembers where you can find them, because the cabinet carries a 60 lb battery and 28 lb of gear)'),
 ('9','Hardware','','','','all the sizes and counts are in the hardware table of diagram C6 (HW1 to HW20): #8 x 1 1/4 for the rails, the ledgers and the cleats, #10 x 2 for the floor, #10 pan head screws and washers through the units\' mounting ears, the 3/8 x 1 in dowels, wood glue, cable clamps, adhesive-lined heat shrink'),
]
_STEPS=[
 f'<b>Mark the cabinet on the floor</b> after the subfloor is down and the battery is placed (the battery stays on the floor between the panels, 52 to 73 in from the back, 1 in from the east panel): the west panel at {fr16(SH_DIV)} to {fr16(SH_DIV+.75)} in from the back, the east panel at 74 in, both 26 in out from the wall. Check the panels will be parallel within 1/16 in over their length, because the tray sits across them.',
 f'<b>Cut the panels and the cleats.</b> Two panels 3/4 x {fr8(CB_H)} x {fr8(CB_Y1)}, two cleats 3/4 x 1 1/2 x {fr8(CB_Y1)}, and drill two 3/8 in dowel holes 1/2 in deep in the top edge of each panel (4 in from each end, so the couch frame locates on them). Glue and screw each cleat to its panel, flush with the bottom, on the outer side.',
 f'<b>Stand the panels.</b> Set each on its marks, plumb, with the cleat screwed to the floor (#10 x 2 in about every 5 in, or bolted to a floor anchor); then check parallel and square again. Do not fix anything to the wall: the cabinet stands on the floor, and the couch frame (diagram C5) rests on its tops and ties them together.',
 f'<b>Fix the ledger and the arms.</b> The ledger (3/4 x 1 in) is glued and screwed to the inner face of the closet end panel with its top {fr8(SH_Z0)} in up (1 in over the battery top, for the terminals and lugs), its front end flush with the front of the cabinet. The two arms (3/4 x 2 1/2 in on edge, {fr16(ARM_L+.5)} long) are screwed to the inner face of the west panel, {fr16(SH_Y0+.5)} and {fr16(SH_Y1-1.25)} in out from the wall, with their tops at the same height as the ledger and their ends under where the tray\'s west rail will be ({fr16(SH_X0)} to {fr16(SH_X0+.75)} in): use a story stick, and check across with a straightedge and a level. The tray is only as wide as your board needs, so the cabinet\'s west panel (where the TS-30, the AC panel and the fuse block are) stays {fr8(SH_X0-SH_DIV-.75)} in west of it.',
 f'<b>Build the tray.</b> Cut the plywood and the two rails, glue and screw the rails to the ends of the tray with the bottoms flush, glue on the rear lip, and check the diagonals match to 1/16 in. The tray with its rails is {fr16(SH_X1-SH_X0)} wide ({fr16(SH_X0)} to {fr16(SH_X1)} in along the wall): it leaves {fr16(74-SH_X1)} in beside the closet panel and {fr8(SH_X0-SH_DIV-.75)} in beside the west panel; set it on the ledger and the arms and screw each rail down into them (#8 x 1 1/4).',
 f'<b>Set the gear on the tray as on your real board.</b> The inverter lengthwise across the tray at {fr16(INV["x0"])} to {fr16(INV["x1"])} in along the wall and {fr16(INV["y0"])} to {fr16(INV["y1"])} out; the red bus bar at {fr16(BUS_R["x0"])} to {fr16(BUS_R["x1"])} and the black one at {fr16(BUS_K["x0"])} to {fr16(BUS_K["x1"])} beside it; the DC-DC charger at {fr16(DC["x0"])} to {fr16(DC["x1"])} in, {fr16(DC["y0"])} to {fr16(DC["y1"])} out, with the 100 A breaker at its end ({fr16(BRKR["x0"])} to {fr16(BRKR["x1"])}); the shore charger at {fr16(CHG["x0"])} to {fr16(CHG["x1"])} in, {fr16(CHG["y0"])} to {fr16(CHG["y1"])} out (from your photo, good to about 2 in: re-measure the real board before you cut anything). The board is about {fr8(INV["x0"]-SH_X0-.75)} in narrower than the tray at its west end. Hold each unit down through its mounting ears (the 4 1/2 in DC-DC leaves {fr8(AIR)} in under the deck). Keep the inverter\'s fan side facing the front, where the leaf hangs: the leaf needs a vent in front of the fans (see the plan\'s amber check).',
 'Wire it as fixed runs: the shelf does not move, so every cable from the battery and the starter battery, the chargers\' AC inputs and the inverter\'s AC output can be a fixed run (2/0 and 2 AWG cable bends about 4 in tight, so leave the bends room), tied down along the east panel and the tray rail with clamps. Leave a loop of about 6 in at each unit so that the tray can be lifted out for service. Fuses stay fixed on the battery side: the Class T within 7 in of the post.',
 f'<b>Cut the lid\'s opening</b> in the deck ({fr16(LID_X1-LID_X0)} x {fr16(LID_Y1-LID_Y0)} in, see C5) and make the lid with 1/8 in clearance all round and a finger slot at its front edge. Test it: lift the seat cushion off, lift the lid out, reach every unit and every terminal from above, put the lid back; it should not rock or catch.']
def _c4_html():
    pt='<table><tr><th>#</th><th>Part</th><th>Material</th><th>Cut size (in)</th><th>Qty</th><th>Notes</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a,b,c,d,e,f in _PARTS)+'</table>'
    st='<ol>'+''.join(f'<li>{x}</li>' for x in _STEPS)+'</ol>'
    return ('<h3>Driver side: the gear cabinet and its fixed shelf, how to make it</h3>\n<div class="wide">'+_c4_svg()+'</div>\n'
     f'<p>The inverter, the DC-DC charger and the shore charger all sit on one tray over the battery (user, 2026-11-29: the shelf no longer pulls out; it is reached from the top). The cabinet is two 3/4 in plywood side panels standing on the floor, screwed down through floor cleats, as deep as the couch ({fr8(CB_Y1)} in) and as tall as the space under the deck ({fr8(CB_H)} in). It has no front, back or top of its own: the tray (only as wide as your board needs, {fr16(SH_X1-SH_X0)} in) rests on a ledger on the closet panel and on two arms from the west panel, the leaf hangs over the front, and the loose lid in the deck is its top (it just sits in its opening: lift the seat cushion off, then the lid, and every unit and terminal is open from above). The battery stays on the floor between the panels. The tray is 1/2 in plywood between two 3/4 x 2 1/2 in end rails. The battery has a 1 in gap over it for its terminals and lugs. The stack, from the floor: battery 9 1/2, gap 1, tray 1/2, the tallest unit (the DC-DC) 4 1/2, air {fr8(AIR)}, which is the {fr8(DECK_U)} in under the deck (the couch is now {fr8(DECK_T)} up so that the 20 in leaf can hang under it); a 3/4 x 1 hardwood rail runs across the front under the deck edge (bottom at {fr8(RL_Z0)} up, 1/2 in over the DC-DC): the rail is glued to the deck, not to the cabinet, and it carries the leaf\'s hinge; the couch frame (diagram C5) rests on the panels and holds their tops together.</p>\n'
     '<p><b>Parts and cut list</b> (all sizes in inches; the same numbers as the interactive page, with the interactive page\'s 1/16 in rounding):</p>\n'+pt+
     '\n<p><b>How to build it, in order:</b></p>\n'+st+
     '\n<p><b>Not settled:</b> the battery\'s real terminal height (1 in of gap assumes right-angle lugs), the real weights of the two chargers (28 lb is a guess apart from the inverter\'s 7.7 lb), where the cables enter the east panel, how the cleats are fixed to the floor (find the floor\'s anchors or crossmembers first), the vent in the leaf for the gear (the leaf closes the front), and the deck\'s front edge: across the 34 5/8 in between the panels nothing is under it but the glued rail, so load it with a person before the cushions go on. A seated 6 ft head is 3 in under the wall cabinets (66 in up).</p>\n')
_h=open((ROOT+'/sides.html')).read()
assert '<h2>2. Passenger side</h2>' in _h
_h=_h.replace('<h2>2. Passenger side</h2>',_c4_html()+'<h2>2. Passenger side</h2>',1)
open((ROOT+'/sides.html'),'w').write(_h)
