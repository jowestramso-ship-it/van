# The charging gear on ONE pull-out shelf over the battery, and the raised couch. The same numbers as layout() in ia_core.js (sizes: inverter 14.8 x 7.7 x 3.9, DC-DC 16 x 9 x 4.5, VEVOR 9.5 x 7 x 4).
# Shared by gen2.py (diagram B), plan.py (F), couch.py (C), leaf.py (C2, C3) and shelf.py (C4) through exec, so the static drawings cannot drift from each other.
PLAT = 21                        # the seat base = the TOP OF THE DECK (user, 2026-11-29: the hanging leaf is the design): the seat cushion sits straight on the deck and the leaf hangs from the underside of its front edge, so the deck underside is 3/4 in lower and 20 in off the floor for a 20 in leaf (it was 18 1/2: deck top 17 3/4 with the leaf folded back on it, then 14, 17 1/2)
DECK_T = PLAT                    # deck top 21
DECK_U = PLAT - .75              # deck underside 20 1/4: the hinge of the leaf is here, so the leaf can hang 20 in and stop 1/4 in off the floor
CUSH = 5                         # seat and back cushion thickness (was 6; 5 keeps a seated head under the wall cabinets)
SEAT_T = PLAT + CUSH             # seat cushion top 26
BACK_T = SEAT_T + 20             # back cushion top 46
BAT = (52, 73); C0 = 74
# the nook behind the couch (user: 'I'm gonna put in a nook behind the couch and the couch will become 69in long. so the back will tilt into the nook' ... 'it will go from 31 to 57'):
# the couch is 69 long, 5 to 74 (the front end stays at the gear cabinet and the closet, the rear end moved forward 5 in); the nook behind it is an opening in the wall covering from the top edge of
# furring rail S4 (32) to the bottom edge of S6 (55 1/2), over the pan band of the steel (31 to 56 1/2 up, 0 to 1/8 in off the body); the back cushion tilts back into it
COUCH_X0 = 5; COUCH_LEN = C0 - COUCH_X0          # 69
CN_X0, CN_X1 = 5, 74                                # the opening along the wall (the same span as the couch); its frames V5 (3 1/2 to 5) and V6 (74 to 75 1/2) are outside it
CN_Z0, CN_Z1 = 31, 57                               # the recess in the steel: the pans (31 to 56 1/2) and the strips of S4 and S6 beside them
CN_OZ0, CN_OZ1 = 32.0, 55.5                         # the opening in the covering: S4's top edge to S6's bottom edge (the rails stay where they are)
CN_LINE = .25                                       # the nook is lined with 1/4 in plywood (user: 'add plywood lined in the back of the nook behind couch, and show how to do the sides'): the back on the ribs, a floor on S4, a ceiling under S6 and two sides
CN_FACE = 3.75 + .75 + .375                         # the face of the wall covering: a furring rail's back 3 3/4 off the body + the rail 3/4 + the 3/8 in plywood = 4 7/8
CN_RIB = .125                                       # the ribs between the pans stand 1/8 in off the body; the lining is glued to them
CN_D = CN_FACE - CN_RIB - CN_LINE                   # 4 1/2: from the face of the walls to the face of the lining
CN_NOTCH = (6, 4.75)                                # the steel angle at the lower rear corner (x 3 to 11, up to 36 3/4) stands 1 1/2 in off the body: the lining has a 6 in x 4 3/4 in notch there
CN_TILT = 12                                        # degrees the back cushion leans back
import math as _m
CN_SETOUT = (CN_OZ0 - SEAT_T) * _m.tan(_m.radians(CN_TILT))      # the cushion's base stands this far out from the wall face, so that at the bottom of the opening its rear edge is just at the face (1 3/4 in)
CN_TOPIN = (BACK_T - CN_OZ0) * _m.tan(_m.radians(CN_TILT))       # how far the cushion's top rear edge goes into the nook (2 1/2 in)
CN_MAXTILT = _m.degrees(_m.atan(CN_D / (BACK_T - CN_OZ0)))        # the tilt that would fill the nook's depth (21 degrees: the seat would lose 3 1/2 in)
SEAT_DEPTH = 26 - CN_SETOUT - CUSH / _m.cos(_m.radians(CN_TILT))   # the seat cushion's clear depth in front of the back (about 19 in)
# the shower stall (user: 'the nook is offcenter to the right' ... 'Valve under the nook's rear end (recommended)' ... 'The back wall will be lined with pvc paneling, including the nook. Then the other 3 sides will have shower curtains that cover sides and meet in the front center. They will be hung up from a rail on the ceiling'):
# the same numbers as the sizes and layout() in ia_core.js (panW, panD, snookLen, snookTop, snookH, headX, headZ, valveX, valveZ, linerT, pvcW, curIn), so change both
PAN_W, PAN_D = 36, 24                                # the bought pan; the stall runs 0 to 36 along the wall; the cab end is the wall W5 (36 to 36 3/4, 24 out; user 2026-11-14), which replaced the curtain there (W3 was the end wall before)
SN_LEN, SN_Z0, SN_Z1 = 12, 38, 54                         # the nook is 12 wide (user: 'the nook will be not as wide'; it was 17 1/4): two toilet paper rolls under the shelf need 9 1/2
SN_X0, SN_X1 = (PAN_W - SN_LEN) / 2, (PAN_W + SN_LEN) / 2   # the shower nook, centered on the pan (12 to 24); its frames V1 (10 1/2 to 12) and V2 (24 to 25 1/2) stand outside it, on the full-depth steel past 6 in
HEAD_X, HEAD_Z = 29, 70                              # the shower plumbing is to the left of the nook in the passenger-wall view (user: 'to the left of the nook', then 'around 30 in' for the head and the valve), so on the cab side of it, over the toilet end; 29 so that the wall run passes between the blocks of S4 to S7 (at 17 3/4 and 31 1/4); the feed rises straight up from the valve
VALVE_X, VALVE_Z = 29, 36                            # under the head, between furring rails S4 and S5; its 4 1/2 in plate (26 3/4 to 31 1/4) clears the joint at 26 1/4 and V2 (24 to 25 1/2)
LINER_T, PVC_W = .3125, 9.75                         # the back wall is lined with PVC paneling 8 mm (5/16 in) thick, stood on end, 8 ft long. PVC_W is a tongue and groove plank's cover on the wall; it is used only when PVC_SHEET is off
PVC_SHEET = True                                     # user, 2026-11-02: 'I haven't bought the planks yet, I was gonna get a solid piece 4 x 8 of PVC paneling' -> ONE solid 4 x 8 ft sheet (48 wide, 96 long), stood on end: it covers the whole 36 in back wall with no joints (12 in of its width is left over, the nook's floor, ceiling and sides come out of it); the same as pvcSheet in ia_core.js
PVC_SHEET_W, PVC_SHEET_L = 48, 96
PVC_JOINTS = [] if PVC_SHEET else sorted(PAN_W - k * PVC_W for k in range(1, 5) if .5 < PAN_W - k * PVC_W < PAN_W - .5)   # planks only: they start at the cab end, so the joints are at 6 3/4, 16 1/2 and 26 1/4; a solid sheet has none
# the valve door (user, 2026-11-02: 'the back of the shower wall one piece with a small door that opens and exposes behind the valve', then 'go ahead, screws and cab-side hinge'): the shower valve is mounted on a small hinged door in the sheet, so the back of the valve, its two swivel elbows and the PEX lines can be reached without taking the wall apart; the same as vdoorW etc. in ia_core.js
VD_X0 = SN_X1 + 1.5                                  # the opening starts 1 1/2 in past the nook's cab-end edge, so the nook frame V2 (24 to 25 1/2) is the rear jamb: 25 1/2
VD_W = 8                                             # opening width: the valve's 4 1/2 in plate and its two inlets 4 in apart (27 and 31) sit well inside it
VD_X1 = VD_X0 + VD_W                                 # 33 1/2: the cab-side edge of the opening
VD_Z0, VD_Z1 = 32, 41.75                             # the opening runs from the top of furring rail S4 (30 1/4 + 1 3/4) to the bottom of S5 (43 1/2 - 1 3/4), so both rails back the sheet's edges; 9 3/4 tall
VD_OV = .5                                           # the door overlaps the opening by 1/2 in all round, on a closed-cell foam gasket: it is 9 x 10 3/4 in
VD_JAMB = (VD_X1, VD_X1 + 1.5)                       # the cab-side wood jamb (3/4 x 1 1/2 in, screwed to S4 and S5) 33 1/2 to 35: the hinge leaf on the wall is screwed through the sheet into it
VD_SCREWS = 4                                        # four stainless pan-head screws at the door's corners hold it shut (not latches: user, 'go ahead, screws')
CUR_IN = 1.5                                         # the curtain rail runs this far inside the pan's edge at the rear end and along the front (the cab end is the wall W5; the rail ends 1/2 in short of it)
TOILET_X = (PAN_W - CUR_IN - .5 - 14.5, PAN_W - CUR_IN - .5)    # the toilet's back half an inch short of the cab-end curtain
SH_G, SH_T = 1.0, .5             # gap over the battery (9 1/2) and the tray's plywood
SH_Z0 = 9.5 + SH_G; SH_Z1 = SH_Z0 + SH_T
HATCH_Y = 26 - .75               # the tray's face, flush with the couch front (the removable louvered panel was here)
SH_X1 = C0 - .65                 # outer face of the end rail, 1/2 in slide + 1/8 in clearance off the closet's end panel (74)
BOARD = {'inv': (47.5, 55.5, 9.75, 23.55, 3.9), 'dc': (59.1, 70.3, 8.55, 15.15, 4.5), 'ch': (61.4, 71.7, 17.45, 25.05, 4), 'rb': (56.2, 58.4, 9.85, 14.65, 1.6), 'bb': (56.3, 58.1, 20.65, 24.95, 1.6), 'br': (70.3, 72.5, 7.75, 10.25, 3)}   # YOUR REAL BOARD (below)
PAN_X0 = SH_X1 - (16 + 14.8 + 2.5)   # where the tray used to start (two 3/4 in rails + 1/4 in each side + 1/2 between the DC-DC charger and the inverter): the cabinet's west panel (the divider) stays 1.4 in west of it
SH_X0 = BOARD['inv'][0] - .5 - .75    # the tray is only as wide as your board needs (user, 2026-11-29: 'Make the tray narrower to fit my board'): its west rail 3/4 in + 1/2 in west of the inverter, 46 1/4
DD = max(9, 7.7)
SH_Y0 = HATCH_Y - (.75 + DD + .5 + 7 + .25)   # the tray's rear edge, 7 3/4 in out (the tray is as deep as the first plan's two rows: 17 1/2 in)
SH_Y1 = HATCH_Y
# YOUR REAL BOARD on the tray (user, 2026-11-29: 'redraw them to match my real board'; photo IMG_0143 scaled with the inverter and the shore charger as rulers, good to about 2 in): x0, x1 along the wall, y0, y1 out from the wall, h the height; the same numbers as B in ia_core.js and TRAY_PARTS in elhub.js, so change all three
def _bu(k): x0, x1, y0, y1, h = BOARD[k]; return dict(x0=x0, x1=x1, y0=y0, y1=y1, h=h)
DC, INV, CHG, BUS_R, BUS_K, BRKR = (_bu(k) for k in ('dc', 'inv', 'ch', 'rb', 'bb', 'br'))
SH_DIV = PAN_X0 - .65 - .75       # the cabinet's west panel (the divider), its west face: it stays at 38 5/8 (the TS-30, the AC panel and the fuse block are on its outer face)
ARM_L = SH_X0 - SH_DIV            # the tray's west rail rests on two arms (3/4 x 2 1/2 on edge) screwed to the inside of that panel: from its inner face to under the rail, 7 5/8
# the loose lid in the deck over the tray (user, 2026-11-29: the shelf no longer pulls out; 'it can just be sitting on the base and can be lifted up and off'): the same numbers as L.gear.lid in ia_core.js
LID_X0, LID_X1 = SH_X0 + 1, SH_X1 - 1                  # 1 in smaller than the tray at each end
LID_Y0, LID_Y1 = max(1.5, SH_Y0 - 1), min(26 - 1.5, SH_Y1 + .75)      # from 1 in behind the tray's rear edge to 3/4 in past its front
LEDGE_Z = 1.0                                            # the tray rests on a 3/4 x 1 in ledger on the inner face of each panel, under the end rails
# the shelf's plain face: 1/4 in under the deck's rails is no longer needed (the lift-out rail is dropped), but it stays 1 3/4 in under the deck so air reaches the units
FACE_Z0, FACE_Z1 = 10.25, 14.25
# the gear cabinet (user: 'I will need to build a cabinet for 7, 8, 10, 11. It will attach to the floor of the van. The top part will slide out'): two 3/4 in plywood side panels standing on the floor,
# as deep as the couch, floor to the deck's underside; the west one is the slide divider, the east one the couch's end panel next to the closet. No front, back or top of its own.
CB_X0, CB_X1, CB_T = SH_DIV, C0, .75
CB_Y1 = HATCH_Y + .75            # 26: the couch front
CB_H = DECK_U                    # 17
# the removable couch frame (user: 'the couch/bed item to fit on top and will be removable ... blocks along the back wall by 3in and 41in, maybe even 20in'):
# a full-length back rail hung on three wall blocks, a front rail, an end rail and a cross rail west of the cabinet on three posts, and a separate deck lid on top
BR_H = 3.5                       # the rails are 3/4 x 3 1/2 on edge
BR_Z0 = DECK_U - BR_H            # 13 1/2
BLK_X = (8, 20, 41)              # centers along the wall; the middle one 'if needed'; the rear one is 3 in in from the rear end of the couch (5)
BLK_W, BLK_D = 1.5, 1.5          # a 2x2 (1 1/2 x 1 1/2 actual), standing on the floor against the wall (so they carry the back of the couch to the floor), tops at the rail's underside
BLK_Z0, BLK_Z1 = 0, BR_Z0; BLK_H = BLK_Z1 - BLK_Z0   # 0 to 13 1/2: screwed through the planks into the furring rails S1 (3 up) and S2 (12 up)
BEAM_T = 1.5                     # over the cabinet the back rail is doubled (two 3/4 x 3 1/2 on edge = 1 1/2 thick) and rests on a ledger on each panel
LEDGE_L, LEDGE_H = 3, 1.5        # 3/4 x 1 1/2 x 3 in, top at the rail's underside
POST = 1.5
# the front rail across the cabinet (user: 'Can't we have that extend over the cabinet? I can make the couch higher if needed'): 3/4 x 1 hardwood on edge, glued AND screwed to the deck's underside along the front edge between the cabinet panels,
# so rail and plywood work as one stiff T-beam; its bottom stays 1/2 in over the tallest unit (15 1/2). Without it the deck's free front edge (34 5/8 in) would sag 1/4 to 1 in under a person.
# the hinge strip (user, 2026-11-30: 'Add a blocking strip under the deck edge for the hinges'; asked whether it goes under the deck, which lowers the hinge line and shortens the leaf, or into the deck edge: 'strip let into the deck edge'):
# the front 1 1/2 in of the deck is a 3/4 x 1 1/2 in hardwood strip, glued edge to edge to the plywood, flush with it top and bottom, the whole 69 in; the hinge halves (about 1 1/2 in wide) screw up into it from below, so the hinge
# line stays where it was (the deck's underside) and the leaf stays 20 in. Its back edge is the lid opening's front edge (24 1/2). The rails and posts under the deck stop behind it (their front face is FR_Y), so the hinge halves lie clear.
HS_W, HS_T = 1.5, .75
HS_Y0 = CB_Y1 - HS_W             # 24 1/2: the strip's back edge
FR_Y = HS_Y0                     # the front face of the rails and posts under the deck
# where the leaf and its five 3 1/2 in hinges are along the wall (leaf.py, C3): the leaf is 68 3/4 long from 5 1/8, the hinge centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from its rear end; a hinge half is about 1 1/2 in wide (HINGE_W), so it lies on the strip's underside
LEAF_X0, LEAF_W = COUCH_X0 + .125, 68.75
HINGE_C = tuple(LEAF_X0 + v for v in (5, 19.75, 34.5, 49.25, 63.75)); HINGE_L, HINGE_W = 3.5, 1.5
# the strip over the gear lid's opening (25 in, from 47 1/4 to 72 3/8) is joined to the plywood only at its ends, so two tie blocks, 3/4 x 1 1/2 x 3 in, are glued under it between the hinges and against the rail's front face
# (the rail behind it, 23 3/4 to 24 1/2, is what carries the front edge): at 50 and 61 5/8, clear of hinges 4 and 5 (52 5/8 to 56 1/8 and 67 1/8 to 70 5/8)
TB_C = (50.0, 61.625); TB_L, TB_T = 3.0, .75
RL_T, RL_H = .75, 1.0
RL_Z0, RL_Z1 = DECK_U - RL_H, DECK_U          # 16 to 17
RL_X0, RL_X1 = CB_X0 + CB_T, CB_X1          # between the panels
RL_Y0, RL_Y1 = FR_Y - RL_T, FR_Y            # 23 3/4 to 24 1/2, just behind the hinge strip
POST_X = (COUCH_X0, SH_DIV - POST)      # two posts (the rear one at the rear end of the couch, 5): they are 30 5/8 in apart clear, less than the 34 1/2 in lawn chairs, which go in from the rear doors along the wall (they sit behind the posts, under the rear rail)
assert LID_Y1 <= HS_Y0 + 1e-9, 'the lid opening must stop at the hinge strip'
# the wall cabinets: the bottom was 61, raised 2 in to 63 (user: 'make the wall cabinets be 2 in higher'); the top stays at the finished ceiling at the wall
CAB_BOT = 63; CAB_TOP = 74.0625; DOOR_H = 10; DOOR_Z0 = CAB_BOT + .5; DOOR_Z1 = DOOR_Z0 + DOOR_H   # the dinette side cabinet (89 to 154)
# the cabinet over the couch (0 to 74) is 2 in higher again (user, 2026-11-14: 'Raise the wall cabinets over the couch to 65'), so a seated head clears the taller couch (then 'Move the cabinet to 66 in', 2026-11-27): 8 1/16 tall, doors 8 in
# the wall cabinets go all the way up to the plywood ceiling (user, 2026-11-28), hung before the slats: the top follows the curve of the roof; heights of the plywood underside 0, 2, 4 ... 14 in out from the wall (the plan's ia_core.js: the roof arc minus the 1/2 in strips and the 3/16 plywood; recompute if the roof numbers change)
CAB_TOP_PROFILE = [(0, 74.8125), (2, 74.8125), (4, 75.0995), (6, 75.6525), (8, 76.1635), (10, 76.6355), (12, 77.0675), (14, 77.4605)]
CAB_TOP_W = CAB_TOP_PROFILE[0][1]; CAB_TOP_F = CAB_TOP_PROFILE[-1][1]      # at the wall 74 13/16, at the front 77 7/16
# the closet goes up to the plywood too (user, 2026-11-29): 25 deep, so its front is 78.94 up (the plywood underside at 25 in out), and its door goes up to 78.69
CLO_TOP_F = 78.94; CLO_DOOR_TOP = 78.69
CAB_BOT_C = 66; DOOR_H_C = 7; DOOR_Z0_C = CAB_BOT_C + .5; DOOR_Z1_C = DOOR_Z0_C + DOOR_H_C
# the side window over the dinette: Van Windows Direct TL201-SE, driver side forward slider (the numbers of window.py and wtemplate.py)
WIN_CX0, WIN_CZ0 = 101.75, 39.0       # the cutout's left edge from the back, and its bottom edge up from the floor (centered on the table, sill 1 in over the backrests)
WIN_CW, WIN_CH = 39.6875, 22.625      # the cutout (the slider frame's outline)
WIN_GW, WIN_GH = 54.35, 29.12         # the glass, overall
WIN_OL, WIN_OB = 9.6875, 2.75         # the glass's left edge is this far left of the cutout, its bottom edge this far below it
WIN_GX0 = WIN_CX0 - WIN_OL; WIN_GX1 = WIN_GX0 + WIN_GW; WIN_GZ0 = WIN_CZ0 - WIN_OB; WIN_GZ1 = WIN_GZ0 + WIN_GH
WIN_CX1 = WIN_CX0 + WIN_CW; WIN_CZ1 = WIN_CZ0 + WIN_CH
AIR = DECK_U - (SH_Z1 + max(DC['h'], INV['h'], CHG['h']))   # air above the tallest unit
def fr8(v):
    """inches as a whole number and eighths: 41.6 -> '41 5/8'"""
    n = round(v * 8); w, e = divmod(n, 8)
    if e == 0: return str(w)
    from math import gcd
    g = gcd(e, 8); return (f'{w} ' if w else '') + f'{e // g}/{8 // g}'
def fr16(v):
    """inches as a whole number and sixteenths, the way the interactive page prints them: 41.05 -> '41 1/16'"""
    n = round(v * 16); w, e = divmod(n, 16)
    if e == 0: return str(w)
    from math import gcd
    g = gcd(e, 16); return (f'{w} ' if w else '') + f'{e // g}/{16 // g}'
