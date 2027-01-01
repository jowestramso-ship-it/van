# The charging gear on ONE pull-out shelf over the battery, and the raised couch. The same numbers as layout() in ia_core.js (sizes: inverter 14.8 x 7.7 x 3.9, DC-DC 16 x 9 x 4.5, VEVOR 9.5 x 7 x 4).
# Shared by gen2.py (diagram B), plan.py (F), couch.py (C), leaf.py (C2, C3) and shelf.py (C4) through exec, so the static drawings cannot drift from each other.
PLAT = 20.5                      # AS BUILT (user, 2026-12-11: 'the couch is 20 1/2 tall without the cushion', 'the cushin is 5 in thinck'): the deck top is 20 1/2, so the deck underside is 19 3/4, the leaf hangs 19 1/2 (1/4 in off the floor) and the seat cushion top is 25 1/2; it was planned at 21 (underside 20 1/4, leaf 20, seat top 26). Same as `platform` in ia_core.js, so change both. The seat base = the TOP OF THE DECK (user, 2026-11-29: the hanging leaf is the design): the seat cushion sits straight on the deck and the leaf hangs from the underside of its front edge, so the deck underside is 3/4 in lower and 19 3/4 in off the floor for a 19 1/2 in leaf (it was 18 1/2: deck top 17 3/4 with the leaf folded back on it, then 14, 17 1/2)
DECK_T = PLAT                    # deck top 20 1/2
DECK_U = PLAT - .75              # deck underside 19 3/4: the hinge of the leaf is here, so the leaf can hang 19 1/2 in and stop 1/4 in off the floor
CUSH = 5                         # seat and back cushion thickness (was 6; 5 keeps a seated head under the wall cabinets)
SEAT_T = PLAT + CUSH             # seat cushion top 25 1/2
LEAF_D = DECK_U - .25            # the hanging leaf is as wide as its hinge is high, less 1/4 in off the floor: 19 1/2 (it was 20 when the deck was planned at 21; user, 2026-12-11, deck 20 1/2); it is also the back cushion's length, so the bed made up is the seat's 26 + this
BED_W = 26 + LEAF_D              # the bed made up, across the van: 45 1/2 (was 46)
BACK_T = SEAT_T + LEAF_D         # back cushion top 45 (the cushion is as long as the leaf: it lies down on it for the bed)
BAT = (52, 73); C0 = 74
# the nook behind the couch (user: 'I'm gonna put in a nook behind the couch and the couch will become 69in long. so the back will tilt into the nook' ... 'it will go from 31 to 57'):
# the couch is 69 long, 5 to 74 (the front end stays at the gear cabinet and the closet, the rear end moved forward 5 in); the nook behind it is an opening in the wall covering from the top edge of
# furring rail S4 (32) to the bottom edge of S6 (55 1/2), over the pan band of the steel (31 to 56 1/2 up, 0 to 1/8 in off the body); the back cushion tilts back into it
COUCH_X0 = 5; COUCH_LEN = C0 - COUCH_X0          # 69
CN_X0, CN_X1 = 5, 74                                # the opening along the wall (the same span as the couch); its frames V5 (3 1/2 to 5) and V6 (74 to 75 1/2) are outside it
CN_Z0, CN_Z1 = 31, 57                               # the recess in the steel: the pans (31 to 56 1/2) and the strips of S4 and S6 beside them
# THE LOWER WALL BAND BEHIND THE COUCH (user, 2026-12-10: 'I'm putting up the plywood on the wall behind the couch now. the height is 29 1/2', then 'yes make the plan follow 29 1/2, the nook opening starts 1/8 up from there'): the first course of the 3/8 in covering behind the couch is a band floor to 29 1/2,
# rear-door edge (wall mark -6) to mark 88, 1 in inside the closet's east face at 89 (94 long: user, 2026-12-10, 'I want the sections to meet up behind the closet. So make ws1 an inch less shorter', then 'let's make it 2 in shorter' (I read that as 2 in off the 96, not 2 more); the driver side's sheet joints are 42, 88 and 136 now; the passenger side's were 42, 90 and 138 until 2026-12-29, see PASS_X0 below), cut away over the wheel well (WELL_PROF below); the sheets above it start 1/8 in higher, at 29 5/8, and the nook is cut out of them. The same numbers as `bandH`, `bandEnd` and `L.cnook.oz0` in ia_core.js, so change both
BAND_H, BAND_GAP, BAND_X0, BAND_X1 = 29.5, .125, -6, 88
WELL_PROF = ((42, 0), (42, 2), (51.25, 7.5), (66.75, 7.5), (76, 2), (76, 0))     # the wheel well's outline along the wall, from inside the van (the same as WW in gen2.py and wellH in ia_core.js): vertical for the bottom 2 in, then sloping up to a flat top 15.5 in long at 7 1/2 up (the base and the height are measured; the 2 in and the centering of the flat top are assumptions, so scribe the real edge)
# THE PASSENGER SIDE'S SHEETS START AT THE 0 MARK (user, 2026-12-29: 'ws6 is wrong. it starts past where theres a wall in the back of the van. 48 goes from the 0 point to 6 1/2 past the wheel well. the height of the wheel well where the plywood ends is 7 inches. that would clean the wheel well'): there is a wall at the back of the van, so WS6 is 0 to 48 (not -6 to 42), and the joints are 48, 96 and 144; the wheel well starts 6 1/2 in before WS6's end (41 1/2) and is 7 in tall where WS6 ends, so WS6 has a plain 6 1/2 x 7 in notch in its bottom corner and WS7 starts 7 in up. The same as `wallP0` in ia_core.js (the plan's seams), so change both; the driver side still starts at the rear-door edge, -6
PASS_X0 = 0
PASS_J = (PASS_X0 + 48, PASS_X0 + 96, PASS_X0 + 144)             # the passenger side's sheet joints: 48, 96, 144
PWELL_X0, PWELL_NOTCH_H = 41.5, 7                                   # WS6's notch: from 41 1/2 (6 1/2 in before its end at 48) to 48, 7 in tall (user); the rest of the passenger well is taken as the driver side's (WELL_PROF), joined to it at 7 in up at 48
PWELL_PROF = ((41.5, 0), (41.5, 2), (48, 7), (51.25, 7.5), (66.75, 7.5), (76, 2), (76, 0))     # the passenger wheel well along the wall: the 41 1/2 start and the 7 in at 48 are the user's, the rest is the driver side's guess; scribe the real edge
CN_OZ0, CN_OZ1 = BAND_H + BAND_GAP, 55.5            # the opening in the covering: 1/8 in over the lower band (29 5/8) to S6's bottom edge (55 1/2); S4 (28 1/2 to 32 up) is behind the covering below 29 1/2 and its face shows in the opening up to its top edge
CN_FLOOR = 32.0                                     # S4's top edge: the lining's floor sits on it, so the cushion's set-out is figured from here (the lining and the cushion start at 32 whatever the opening below it does); S4's face shows from the opening's bottom to here
CN_LINE = .25                                       # the nook is lined with 1/4 in plywood (user: 'add plywood lined in the back of the nook behind couch, and show how to do the sides'): the back on the ribs, a floor on S4, a ceiling under S6 and two sides
CN_FACE = 3.75 + .75 + .375                         # the face of the wall covering: a furring rail's back 3 3/4 off the body + the rail 3/4 + the 3/8 in plywood = 4 7/8
CN_RIB = .125                                       # the ribs between the pans stand 1/8 in off the body; the lining is glued to them
CN_D = CN_FACE - CN_RIB - CN_LINE                   # 4 1/2: from the face of the walls to the face of the lining
CN_NOTCH = (6, 4.75)                                # the steel angle at the lower rear corner (x 3 to 11, up to 36 3/4) stands 1 1/2 in off the body: the lining has a 6 in x 4 3/4 in notch there
CN_TILT = 12                                        # degrees the back cushion leans back
import math as _m
CN_SETOUT = (CN_FLOOR - SEAT_T) * _m.tan(_m.radians(CN_TILT))      # the cushion's base stands this far out from the wall face, so that at the lining's floor (S4's top, CN_FLOOR) its rear edge is just at the face (1 1/4 in)
CN_TOPIN = (BACK_T - CN_FLOOR) * _m.tan(_m.radians(CN_TILT))       # how far the cushion's top rear edge goes into the nook (2 1/2 in)
CN_MAXTILT = _m.degrees(_m.atan(CN_D / (BACK_T - CN_FLOOR)))        # the tilt that would fill the nook's depth (21 degrees: the seat would lose 3 1/2 in)
SEAT_DEPTH = 26 - CN_SETOUT - CUSH / _m.cos(_m.radians(CN_TILT))   # the seat cushion's clear depth in front of the back (about 19 in)
# the shower stall (user: 'the nook is offcenter to the right' ... 'Valve under the nook's rear end (recommended)' ... 'The back wall will be lined with pvc paneling, including the nook. Then the other 3 sides will have shower curtains that cover sides and meet in the front center. They will be hung up from a rail on the ceiling'):
# the same numbers as the sizes and layout() in ia_core.js (panW, panD, snookLen, snookTop, snookH, headX, headZ, valveX, valveZ, linerT, pvcW, curIn), so change both
PAN_W, PAN_D = 36, 24                                # the bought pan; the stall runs 0 to 36 along the wall; the cab end is the wall W5 (36 to 36 3/4, 24 out; user 2026-11-14), which replaced the curtain there (W3 was the end wall before)
SN_X0, SN_X1, SN_Z0, SN_Z1 = 8.875, 24.5, 41, 55.25          # the shower nook is 41 to 55 1/4 up (user, 2026-12-29: 'the height of the nook is 41 from bottom to 55 1/4'; it was 38 to 54, 16 tall, level with the jar nook; snookTop and snookH in ia_core.js, so change both) and runs 8 7/8 to 24 1/2 from the back (user, 2026-12-29: 'the show nook starts a 8 7/8 from the back until 24 1/2'; it was 12 to 24, 12 wide and centered on the pan, 'the nook will be not as wide', and 17 1/4 before that), so it is no longer centered on the pan; the same as snookX0 and snookLen in ia_core.js, so change both; its frames V1 (7 3/8 to 8 7/8) and V2 (24 1/2 to 26) stand outside it, on pans P1 (6 to 16) and P2 (19 1/2 to 29 3/4)
SN_LEN = SN_X1 - SN_X0                                       # 15 5/8
SN_H = SN_Z1 - SN_Z0                                          # 14 1/4 tall (the nook frames V1 and V2 are as long; S6's bottom edge, 55 1/2, is 1/4 in over the nook's top, so S6 is its ceiling and there is no top cross piece)
SN_SHELF = SN_Z0 + 5.75                                       # 46 3/4: the top of the shelf board, 4 1/2 in roll + 1/2 in spare + the 3/4 in board over the floor (it was 43 3/4 over the 38 in floor; snShelf in ia_core.js)
# THE COUNTER (JAR) NOOK IN WS7 (user, 2027-01-01: 'ws7 cutouts are nook 24in from edge of ws6 to 42 in, from floor 40in to 55in'; my reading: measured from the joint of WS6 and WS7 at the 48 mark, so 72 to 90 along, 18 wide, and 40 to 55 up, 15 tall; it was 76 to 93 1/4 and 38 to 54 with its floor on the countertop): the same numbers as NK (nook end 90), nookLen, nookRise and nookH in ia_core.js, so change both. Its floor is 2 in over the countertop (38), so the jars stand on a floor piece (the cross piece X4, top edge at 40; my addition) and not on the counter; its top is 1/2 in under S6's bottom edge (55 1/2), so S6 is its ceiling and the top cross piece X3 is RETIRED (the tag is not reused); its frames V3 (70 1/2 to 72) and V4 (90 to 91 1/2) run from the top of S4 to the bottom of S6 as before: V3 now stands on the rib between P5 and P6 (69 5/8 to 73, no spacer), V4 on pan P7 (84 5/8 to 93 1/4, with spacers)
JNK_X0, JNK_X1, JNK_Z0, JNK_Z1 = 72, 90, 40, 55
# THE THREE ELECTRIC CUT-OUTS IN WS7 (user, 2027-01-01: 'other cut outs for electric is: 16 3/4 from ws6 edge to 20 3/4, from floor 47 to 50 3/4', 'next from floor 56 1/4 to 58 1/2, from ws6 edge 26 5/8 to 30 1/2', 'last one from ws6 42 5/8 to 46 7/8, from floor 45 1/8 to 49 1/4'); 'ws6 edge' = the WS6/WS7 joint at the 48 mark, so add 48 to each along number. Which box each one is is MY reading, from the sizes: the 4 x 3 3/4 is a two gang box (BX6, the selector and counter outlet), the 3 7/8 x 2 1/4 a single gang box on its side (BX8, the TV outlet) and the 4 1/4 x 4 1/8 nearly square, so the control panel. The same numbers are typed in `electric.js` (`BOXES` BX6 and BX8 `r`, the panel item).
BX6_X0, BX6_X1, BX6_Z0, BX6_Z1 = 64.75, 68.75, 47, 50.75        # 48 + 16 3/4 to 48 + 20 3/4
BX8_X0, BX8_X1, BX8_Z0, BX8_Z1 = 74.625, 78.5, 56.25, 58.5       # 48 + 26 5/8 to 48 + 30 1/2
CP_X0, CP_X1, CP_Z0, CP_Z1 = 90.625, 94.875, 45.125, 49.25       # 48 + 42 5/8 to 48 + 46 7/8
JNK_LEN = JNK_X1 - JNK_X0                                    # 18
JNK_H = JNK_Z1 - JNK_Z0                                      # 15 tall
JNK_SHELF = JNK_Z0 + 7.25                                    # 47 1/4: the bottom of the jar shelf (3/4 board, top 48): 1/4 in over the 7 in jars of the lower row and 7 in of jars above it reach 55, the nook's top (it was 45 1/2 over the 38 in floor: 1/2 in over the lower row and 3/4 in to spare at the top; ia_core.js nookZ)
TV_X0, TV_X1, TV_H = 76.5, 103.5, 15.4
TV_Z0 = JNK_Z1                                               # the TV's bottom is level with the nook's top (as before: 54 = the nook's top; 55 now, so the TV is 1 in higher; ia_core.js TVZ = counterH + 17)
HEAD_X, HEAD_Z = 29, 70                              # the shower plumbing is to the left of the nook in the passenger-wall view (user: 'to the left of the nook', then 'around 30 in' for the head and the valve), so on the cab side of it, over the toilet end; 29 so that the wall run passes between the blocks of S4 to S7 (at 17 3/4 and 31 1/4); the feed rises straight up from the valve
VALVE_X, VALVE_Z = 29, 36                            # under the head, between furring rails S4 and S5; its 4 1/2 in plate (26 3/4 to 31 1/4) clears V2 (24 1/2 to 26) by 3/4 in
LINER_T, PVC_W = .3125, 9.75                         # the back wall is lined with PVC paneling 8 mm (5/16 in) thick, stood on end, 8 ft long. PVC_W is a tongue and groove plank's cover on the wall; it is used only when PVC_SHEET is off
PVC_SHEET = True                                     # user, 2026-11-02: 'I haven't bought the planks yet, I was gonna get a solid piece 4 x 8 of PVC paneling' -> ONE solid 4 x 8 ft sheet (48 wide, 96 long), stood on end: it covers the whole 36 in back wall with no joints (12 in of its width is left over, the nook's floor, ceiling and sides come out of it); the same as pvcSheet in ia_core.js
PVC_SHEET_W, PVC_SHEET_L = 48, 96
PVC_JOINTS = [] if PVC_SHEET else sorted(PAN_W - k * PVC_W for k in range(1, 5) if .5 < PAN_W - k * PVC_W < PAN_W - .5)   # planks only: they start at the cab end, so the joints are at 6 3/4, 16 1/2 and 26 1/4; a solid sheet has none
# the valve door (user, 2026-11-02: 'the back of the shower wall one piece with a small door that opens and exposes behind the valve', then 'go ahead, screws and cab-side hinge'): the shower valve is mounted on a small hinged door in the sheet, so the back of the valve, its two swivel elbows and the PEX lines can be reached without taking the wall apart; the same as vdoorW etc. in ia_core.js
VD_X0 = SN_X1 + 1.5                                  # the opening starts 1 1/2 in past the nook's cab-end edge, so the nook frame V2 (24 1/2 to 26) is the rear jamb: 26
VD_W = 8                                             # opening width: the valve's 4 1/2 in plate and its two inlets 4 in apart (27 and 31) sit well inside it
VD_X1 = VD_X0 + VD_W                                 # 34: the cab-side edge of the opening
VD_Z0, VD_Z1 = 32, 41.75                             # the opening runs from the top of furring rail S4 (30 1/4 + 1 3/4) to the bottom of S5 (43 1/2 - 1 3/4), so both rails back the sheet's edges; 9 3/4 tall
VD_OV = .5                                           # the door overlaps the opening by 1/2 in all round, on a closed-cell foam gasket: it is 9 x 10 3/4 in
VD_JAMB = (VD_X1, VD_X1 + 1.5)                       # the cab-side wood jamb (3/4 x 1 1/2 in, screwed to S4 and S5) 34 to 35 1/2: the hinge leaf on the wall is screwed through the sheet into it
VD_SCREWS = 4                                        # four stainless pan-head screws at the door's corners hold it shut (not latches: user, 'go ahead, screws')
CUR_IN = 1.5                                         # the curtain rail runs this far inside the pan's edge at the rear end and along the front (the cab end is the wall W5; the rail ends 1/2 in short of it)
TOILET_X = (PAN_W - CUR_IN - .5 - 14.5, PAN_W - CUR_IN - .5)    # the toilet's back half an inch short of the cab-end curtain
# THE GEAR BOX (user, 2026-11-30: 'The box with the gear has a top and two sides only that go under the top. Then the parts are on top and on the left side of it with the battery under. The dimentions are 25 wide x 20 deep x 17 heigh',
# 'sorry the height includes the gear', '25in is only the box', 'the right side can fit against the outside wall of the closet', 'wheel well is under the back of the box'; this REPLACES the gear cabinet of the earlier plan (two 26 deep panels
# carrying the deck, a tray on ledgers, a lid): the box is a free-standing plywood piece, 25 wide x 20 deep, 17 in up with the gear on it, its right side against the closet's outside wall (74 in), the wheel well under its back; the couch
# base no longer rests on it (the deck is 19 3/4 up, 2 3/4 in above the gear), it has its own posts, wall blocks and a cleat on the closet's side panel
BOX_X0, BOX_X1, BOX_D, BOX_T, BOX_H = C0 - 25, C0, 20, .75, 17        # 49 to 74 along the wall, 20 out from it; the 17 includes the gear on the top plate
GEAR_H = 4.5                                                          # the tallest unit (the DC-DC charger)
BOX_ZT = BOX_H - GEAR_H                                               # the top of the top plate, 12 1/2 up (the tallest unit then reaches 17)
BOX_ZB = BOX_ZT - BOX_T                                               # the plate's underside and the sides' height, 11 3/4
WELL = (42, 76, 7, 7.5)                                               # the wheel well: from 42 to 76 along, sticks out 7, 7 1/2 up; it is under the back of the box, so the sides are notched there
SIDE_NOTCH = (7.25, 7.75)                                             # out 7 1/4 and up 7 3/4 from the back bottom corner of each side
LEFT_PARTS = 4.75                                                     # the parts on the box's left (west) face stick out about this far (the AC panel: from the photo, an estimate)
LEFT_Z = (3.5, BOX_ZB - .5); LEFT_Y = (3.5, BOX_D - 1.5)           # the parts on the west face lie between 3 1/2 and 11 1/4 up and 3 1/2 and 18 1/2 out (an estimate from the photo)
BAT_Y = (7, 17)                                                       # the battery's place out from the wall
LEFT_CLEAR = 6                                                        # keep this much clear west of the left face: nothing of the couch base stands in it (43 to 49)
SH_X0, SH_X1, SH_Y0, SH_Y1 = BOX_X0, BOX_X1, 0, BOX_D                 # the top plate, where the board sits (the names of the old tray, kept so the drawings keep working)
SH_Z0, SH_Z1, SH_T = BOX_ZB, BOX_ZT, BOX_T
HATCH_Y = 26 - .75               # (old: the tray's face) kept for the drawings that still mention it
# YOUR REAL BOARD (user, 2026-11-29, from the photo IMG_0143 scaled with the inverter and the shore charger as rulers, good to about 2 in), now on the box's top plate: the old numbers shifted 1 1/2 in along and 6 1/4 in toward the wall,
# so the 25 x 17 1/4 in board sits on the 25 x 20 in plate. x0, x1 along the wall, y0, y1 out from the wall, h the height; the same numbers as B in ia_core.js and TRAY_PARTS in elhub.js, so change all three
_BD = {'inv': (47.5, 55.5, 9.75, 23.55, 3.9), 'dc': (59.1, 70.3, 8.55, 15.15, 4.5), 'ch': (61.4, 71.7, 17.45, 25.05, 4), 'rb': (56.2, 58.4, 9.85, 14.65, 1.6), 'bb': (56.3, 58.1, 20.65, 24.95, 1.6), 'br': (70.3, 72.5, 7.75, 10.25, 3)}
BOARD = {k: (round(v[0] + 1.5, 3), round(v[1] + 1.5, 3), round(v[2] - 6.25, 3), round(v[3] - 6.25, 3), v[4]) for k, v in _BD.items()}
def _bu(k): x0, x1, y0, y1, h = BOARD[k]; return dict(x0=x0, x1=x1, y0=y0, y1=y1, h=h)
DC, INV, CHG, BUS_R, BUS_K, BRKR = (_bu(k) for k in ('dc', 'inv', 'ch', 'rb', 'bb', 'br'))
SH_DIV = BOX_X0                   # the box's west (left) side, its outer face: the TS-30, the AC panel and the fuse block are on it
# the loose lid in the deck over the box (the gear is under it, 2 3/4 in below the deck): a hole in the middle of the deck plywood, 1 in bigger than the plate on every side but the back; the plywood is left in front of it
LID_X0, LID_X1 = BOX_X0 + 1, C0 - 1.5                  # 50 to 72 1/2 along (the east edge is the east end rail's west face since the rails are 2x4)
LID_Y0, LID_Y1 = 1.5, BOX_D + 1.5                      # 1 1/2 to 21 1/2 out (the back edge is the back rail's front face since the rails are 2x4)
LEDGE_T, LEDGE_W = .75, 1.5                            # the lid rests on four ledges of 3/4 x 1 1/2 in hardwood glued flat under the deck, centered on the opening's edges (3/4 under the deck, 3/4 into the opening)
# the gear box's sides (the plan's old name 'panels': CB_*): 3/4 in plywood, 20 deep, 11 3/4 tall, one at each end of the plate
CB_X0, CB_X1, CB_T = BOX_X0, BOX_X1, BOX_T
CB_Y1 = 26                       # the couch front (the deck's front edge)
CB_H = BOX_ZB                    # the sides' height, 11 3/4 (it was the deck's underside when the deck rested on them)
BAT = (52, 73)
# the removable couch frame (user: 'the couch/bed item to fit on top and will be removable ... blocks along the back wall by 3in and 41in, maybe even 20in'), now a whole ladder that stands on its own (user, 2026-11-30: the gear box is too low to carry it):
# a back rail and a front rail the whole 69 in, an end rail at each end and two cross rails between them (all 2x4 on edge since 2026-12-02, 1 1/2 x 3 1/2, tops flush with the deck's underside), on three wall blocks and two posts at the front,
# its east end resting on a cleat on the closet's side panel; the deck is glued and screwed on top
BR_H = 3.5                       # the rails are 2x4 on edge: 1 1/2 thick x 3 1/2 tall (actual sizes)
# THE RAILS ARE 2x4 (user, 2026-12-02: 'for the front and back rail and sides I'll use 2x4'; they had been 3/4 x 3 1/2 in hardwood): pine studs, 1 1/2 in thick instead of 3/4, the same 3 1/2 in tall, so the rail tops and bottoms do not move.
# I took 'sides' to mean the end rails, and used the same 2x4 for the two cross rails (they are the same part, RB4); the back and front rails are RB1 and RB3. What moves because they are twice as thick: the back rail is 0 to 1 1/2 out, the front rail
# 23 to 24 1/2 (its face stays at FR_Y), the end rails 5 to 6 1/2 and 72 1/2 to 74, the cross rails 26 to 27 1/2 and 46 to 47 1/2, and the four short rails are 21 1/2 in long between the back and front rails (24 1/2 - 3). The lid ledges
# on the back and east sides no longer fit under the deck (the rails now run to the opening's edge), so they are screwed to the rails' faces on edge (see LEDGES). Same numbers as railT in ia_core.js (L.cmod), so change both.
RAIL_T = 1.5
RAIL_SHORT = 24.5 - 2 * RAIL_T       # 21 1/2: the end and cross rails (FR_Y is 24 1/2; asserted below)
BR_Z0 = DECK_U - BR_H            # 16 1/4
# THE FOLDING LEGS OF THE BED LEAF (user, 2026-12-01: 'I don't want to use metal legs', 'wood legs and Im using pine'; then 'how can we have the foots for the bed portion to open and close on its own', 'the problem is theres no room on the end of the bed
# where the shower and fridge is to close them by hand', 'I only have the area in the hallway in front of the bed next to the closet and fridge', and after the 3D proposal 'go ahead and change the plan to this'): the four pine legs no longer fold into
# slots in the leaf (there are NO slots now). They LIE FLAT on the back of the leaf (the face toward the couch while it hangs), along the free edge, each on a locking bracket whose pin points up the width of the leaf. While the leaf hangs the pins stand
# upright, so gravity cannot drop a leg; with the leaf level they lie flat and gravity swings a folded leg down to upright, where a stop pin holds it at 90 degrees. One cord per leg runs from the foot, through eyes along a corridor on the back of the leaf, to a
# turn-around eye at the east end and back to one knob; a cam cleat holds the knob when you pull it. Everything is done from the hallway at the east end, reaching under the free edge. The pine bar is a 1x2, 3/4 x 1 1/2 in (user, 2026-12-03; it was 11/16 x 1 1/4 in), cut 18 5/8 in long with the
# pin hole 3/8 in from the rounded top end, so 18 1/4 in of wood below the pin, plus a leveling foot that sticks out about 1 in (set once). The pin is 0.5 in below the leaf's back face (the ears of the bracket; it was .45 with the thinner leg), so it is 19.75 in from pin to floor with the leaf
# level (the same as the leg in the 3D proposal). Same numbers as legBar, legIn, legIn2 in ia_core.js (and typed in leaf3d.js, legfold3d.js), so change all of them.
LEG_T, LEG_W = .75, 1.5                              # a 1x2 pine board as sold (user, 2026-12-03: 'yes change the plan to 1x2 legs, i'll buy 1x2 pine'; I had advised against a 2x2, 1 1/2 in thick, which would not fit the 1 1/8 in behind the hanging leaf with the posts 1/2 in proud as they were then; since 2026-12-04 the posts are flush under the rail and 1 5/8 in is free): 3/4 x 1 1/2 in actual; it was 11/16 x 1 1/4 ripped from a board. If the real board is thinner, the gap to the plate and the posts only grows
LEG_BAR = 18.25                                      # from the pin to the end of the wood (18 3/4 until the deck was measured at 20 1/2 on 2026-12-11: the pin is 19 1/4 up now, so the wood is 1/2 in shorter and the 1 in foot stays)
LEG_PIN_END = .4                                     # the pin hole is 3/8 in from the rounded top end, so the end clears the leaf's back face (the pin is .45 under it); the load pushes the pin toward the foot, not toward this end
LEG_CUT = LEG_BAR + LEG_PIN_END                      # 18.65: the pine bar, cut length (18 5/8 in)
LEG_PIN_DROP = .5                                    # the pin is this far below the leaf's back face (the bracket's ears); it was .45 with the 11/16 in leg: a 3/4 in leg lying under a 1/16 in plate leaves .0625 in above it and .25 in to the posts (1 1/8 in behind the hanging leaf) with the pin at .5; at .45 it would have been only 1/80 in under the plate
LEG_PIN_Z = DECK_U - LEG_PIN_DROP                    # 19.25 up with the leaf level: pin to floor
LEG_FOOT = round(LEG_PIN_Z - LEG_BAR, 3)             # 1.0: the leveling foot sticks out about 1 in (adjust it once with the leaf level; it was 1.05 with the pin .45 under the leaf)
LEG_PAD_R = .375                                     # the foot's pad is 3/4 in across (user, 2026-12-01, 'show me the foot and screw eye in 3D': a 1 1/2 in pad would poke .3 in into the leaf when the leg folds, because the leg lies only .45 in under it)
LEG_PAD_T = .25                                      # the pad nut's pad is 1/4 in thick
LEG_PAD_H, FOOT_NUT_CAV, FOOT_TRAVEL = .45, .4, .2   # the pad nut is .45 tall (a .35 steel nut with a .1 rubber disc under it) with a .4 deep blind thread, so the rod ends inside it; the foot is set at its SHORTEST at 1.05 out and the nut turns out about .2 in more (the rod must keep .2 in in the thread)
FOOT_SCREW_D, FOOT_SCREW_L, FOOT_HOLE, FOOT_HOLE_DEEP = .25, 1.0, 3 / 16, 1.0    # THE FOOT SINCE 2026-12-03 (user: 'Im not using the t-nut anymore', 'The leaf legs, I'll use feet that screw into wood'): a READY-MADE leveling foot with a WOOD-SCREW stem (coarse thread about 1/4 in across and 1 in long) screwed into a 3/16 in pilot hole 1 in deep in the leg's end grain (leaves about 1/4 in of pine each side of the 11/16 in leg), a drop of epoxy on the thread; the base 3/4 in across or smaller; it was a 1/4-20 leveling foot in a T-nut, before that a rod and a pad nut, before that a rod epoxied in a 17/64 in hole. The stem size is my guess: match the pilot hole to the foot bought
LEG_EYE_UP, EYE_OUT, EYE_PILOT, EYE_SHANK = 1.5, .25, 1 / 16, .625   # THE SCREW EYE FOR THE CORD IS IN THE SIDE OF THE LEG (user, 2026-12-06: 'Can I put the screw eyes on the side? The foot levelers arent tall enough for the eye. the eye would hit the floor before the bottom of the leveler'; it was in the end grain .42 in beside the foot, where it stuck out 1/4 to 3/8 in below the wood and the floor could reach it): in the narrow face (3/4 in wide) of the leg that looks toward the cord corridor, 1 1/2 in up from the end of the wood, centered on the face, in a 1/16 in pilot hole 5/8 in deep (a screw in the side grain holds much better than one in the end grain; it stays 3/4 in short of the foot's pilot hole), a dab of epoxy; its ring is about 1/4 in outside the face (EYE_OUT, the cord's end point)
# THE BACK LEGS (user, 2026-12-01: 'the three wall blocks are what I mean, instead of wall blocks, they'll be legs that I will screw into the furring strip on the wall. I'll unscrew it if the couch needs to be removed'): the three wall blocks are now LEGS OF THE COUCH BASE (RB20),
# glued to the back rail's bottom edge and pocket-screwed like the front posts, with the same T-nut and screw-out foot, and they lift out with the base; the base is attached to the van by screwing each leg through the planks into the furring rails S1 (3 up) and S2 (12 up)
# (4 #8 x 3 in screws a leg), which the user unscrews to take the couch out. The old names BLK_* stay (they were the wall blocks, GB10, now retired).
BLK_X = (8, 20, 41)              # centers along the wall; the middle one 'if needed'; the rear one is 3 in in from the rear end of the couch (5)
BLK_W, BLK_D = 1.5, 1.5          # a 2x2 (1 1/2 x 1 1/2 actual), standing on the floor against the wall (so they carry the back of the couch to the floor), tops at the rail's underside
BLK_Z0, BLK_Z1 = 0, BR_Z0; BLK_H = BLK_Z1 - BLK_Z0   # 0 to 16 1/4 with the foot: a leg is 15 1/4 long plus the screw-out foot (about 1 in), screwed through the planks into the furring rails S1 (3 up) and S2 (12 up)
BLK_SCREW_Z = (3.0, 12.0)        # the two screw rows, up from the floor: the centers of S1 and S2 (each rail is 3 1/2 wide, so a leg screw has 1 3/4 in either way)
BLK_SCREWS_PER_LEG = 4           # two in each row, 1/2 in either side of the leg's middle
POST = 1.5
# the hinge strip (user, 2026-11-30: 'Add a blocking strip under the deck edge for the hinges'; asked whether it goes under the deck, which lowers the hinge line and shortens the leaf, or into the deck edge: 'strip let into the deck edge'):
# the front 1 1/2 in of the deck is a 3/4 x 1 1/2 in hardwood strip, glued edge to edge to the plywood, flush with it top and bottom, the whole 69 in; the hinge halves (about 1 1/2 in wide) screw up into it from below, so the hinge
# line stays where it was (the deck's underside) and the leaf stays 19 1/2 in. The rails and posts under the deck stop behind it (their front face is FR_Y), so the hinge halves lie clear.
HS_W, HS_T = 1.5, .75
HS_Y0 = CB_Y1 - HS_W             # 24 1/2: the strip's back edge
FR_Y = HS_Y0                     # the front face of the rails and posts under the deck
# where the leaf and its five 3 1/2 in hinges are along the wall (leaf.py, C3): the leaf is 68 3/4 long from 5 1/8, the hinge centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from its rear end; a hinge half is about 1 1/2 in wide (HINGE_W), so it lies on the strip's underside
LEAF_X0, LEAF_W = COUCH_X0 + .125, 68.75
HINGE_C = tuple(LEAF_X0 + v for v in (5, 19.75, 34.5, 49.25, 63.75)); HINGE_L, HINGE_W = 3.5, 1.5
# how the hinge strip is fixed to the deck plywood (user, 2026-12-02: 'I don't have a biscuit thing'; the #20 biscuits were my suggestion, HW20, now retired; the screws are my suggestion, HW33):
# waterproof glue on the joint, and #8 x 2 1/2 in screws driven straight back from the strip's front (aisle) face, through its 1 1/2 in and 1 in into the plywood's front edge, centered in the 3/4 in thickness (HS_SCREW_Z up),
# countersunk in pilot holes (1/8 in in the plywood, 5/32 in clearance through the strip so it draws up tight) and filled or plugged. They sit in the gaps between the five hinge halves (never in line with a hinge
# screw coming up from below): two in each long gap, 3 in in from the hinge halves, one in the middle of each short end gap, 10 in all.
HS_SCREW_L = 2.5
# THE HINGE RODS (user, 2026-12-02: 'can I just get a couple long rods that go through more than one hinge to save money and to help with not backing out', then 'yes change the plan to two rods, but one can pull out one way and the other the other way'):
# two 1/4 in stainless rods (the size must match the pin hole of the hinges bought: measure their pin) go through the five hinges' knuckles IN PLACE OF the hinges' own loose pins (the ball-lock quick-release pins of the same day, HW13, are dropped). The LONG rod
# goes through hinges 1 to 3 and pulls out toward the rear doors; the SHORT rod goes through hinges 4 and 5 and pulls out toward the closet, along the front of the closet (the hinge axis is 1 1/8 in in front of its face), so they never meet. Each has a 90 degree
# handle bend, 1 1/2 in long, at its pulling end (it stops the rod going further in) and a set-screw shaft collar on its inner end, 1/2 in past the last knuckle (it stops the rod sliding out; unscrew it to pull the rod): my suggestions.
_HX = [(c - HINGE_L / 2, c + HINGE_L / 2) for c in HINGE_C]          # the hinge halves' ends along the wall
ROD_HANDLE = 1.5
ROD_W_X0, ROD_W_X1 = COUCH_X0 + .4, _HX[2][1] + .5                    # the long rod: 5 2/5 to 41 7/8 in along (hinges 1 to 3)
ROD_E_X0, ROD_E_X1 = _HX[3][0] - .5, C0 - .6                          # the short rod: 52 1/8 to 73 2/5 in along (hinges 4 and 5)
ROD_W_L, ROD_E_L = ROD_W_X1 - ROD_W_X0 + ROD_HANDLE, ROD_E_X1 - ROD_E_X0 + ROD_HANDLE       # about 38 and 22 3/4 in with the handle bends
ROD_W_PULL, ROD_E_PULL = ROD_W_X1 - _HX[0][0], _HX[4][1] - ROD_E_X0   # how far each must slide out to clear its hinges: 33 1/2 and 18 1/2 in
assert ROD_W_X1 + 5 <= ROD_E_X0, 'the two rods would meet'
assert ROD_W_X0 - _HX[0][0] < -2 and ROD_E_X1 - _HX[4][1] > 2, 'a rod must stick out far enough past its end hinge to get hold of'
HS_SCREW_Z = DECK_U + HS_T / 2
_hh = [(c - HINGE_L / 2, c + HINGE_L / 2) for c in HINGE_C]
_hg = [(COUCH_X0, _hh[0][0])] + [(_hh[i][1], _hh[i + 1][0]) for i in range(len(_hh) - 1)] + [(_hh[-1][1], COUCH_X0 + COUCH_LEN)]
HS_SCREW_X = []
for _a, _b in _hg:
    HS_SCREW_X += [(_a + _b) / 2] if _b - _a < 6 else [_a + 3, _b - 3]
HS_SCREW_X = tuple(HS_SCREW_X)
assert len(HS_SCREW_X) == 10
assert all(x - COUCH_X0 >= 1.5 and COUCH_X0 + COUCH_LEN - x >= 1.5 for x in HS_SCREW_X)                      # not nearer the strip's ends than 1 1/2 in
assert all(abs(x - (a + b) / 2) >= HINGE_L / 2 + 1.25 for x in HS_SCREW_X for a, b in [(h[0], h[1]) for h in _hh]) # 1 1/4 in clear of every hinge half
assert max(b - a for a, b in zip(HS_SCREW_X, HS_SCREW_X[1:])) < 10                                            # never more than 10 in apart
# the vent in the hanging leaf (user, 2026-11-30: 'The vent in the leaf.'): the leaf closes the front of the couch 6 in in front of the gear box, so the gear needs air. One 4 x 12 in louvered grille (the register the user bought, 2026-12-05, with no screw holes, so it is glued in; it was a standard 4 x 14 held by four screws; a standard
# 4 x 14 register, opening 4 x 14) in the leaf high up in front of the gear, as an exhaust (the hot air collects under the deck above the gear), with the 1/4 in gap along the bottom of the leaf as the intake.
# It sits clear of the legs and the cord corridor on the back of the leaf (user, 2026-12-01: there are no leg slots now), 54 to 66 along (centered 60, in front of the DC-DC charger and the east end of the inverter), its top 3 in under the hinge line (so 3 in of solid plywood is left at the hinges),
# 12 3/4 to 16 3/4 up when the leaf hangs (13 1/4 to 17 1/4 before the deck was measured at 20 1/2, 2026-12-11). The same numbers as ventW, ventH, ventX, ventDrop in ia_core.js (L.vent), so change both.
VENT_W, VENT_H, VENT_CX, VENT_DROP = 12, 4, 60, 3      # 4 x 12 (user, 2026-12-05: 'the register is 4 x12 and doesn't have wholes for screwing'; it was a 4 x 14 held by four screws, now glued)
VENT_X0, VENT_X1 = VENT_CX - VENT_W / 2, VENT_CX + VENT_W / 2
VENT_Z1 = DECK_U - VENT_DROP; VENT_Z0 = VENT_Z1 - VENT_H
VENT_OPEN = .6                     # about 60 percent of a louvered grille's opening is open (my estimate)
# the four legs' places along the leaf (the pins; the old slot places, so the legs still stand 21 3/4 in apart), their distance in from the free edge (legs 2 and 4 sit 8 in in so that no two folded legs meet) and the way each folds along the wall
LEAF_X1 = LEAF_X0 + LEAF_W                                  # 73 7/8: the east end of the leaf
LEG_X = tuple(LEAF_X0 + v for v in (1.75, 23.5, 45.25, 67))
LEG_U = (3.5, 8.0, 3.5, 8.0)                                # the pins' distance in from the free edge: legs 1 and 3 land 42 in out (1 5/8 in short of the shower pan's front edge at 44 with the 3/4 in pad; 42 1/2 and 1 1/8 before the deck was measured at 20 1/2, 2026-12-11), legs 2 and 4 land 37 1/2 in out
LEG_DIR = (1, 1, 1, -1)                                     # +1: the leg lies toward the east (the closet), -1 toward the rear doors: legs 1, 2 and 3 fold east, leg 4 (at the closet end) folds west because there is no room east of it
LEG_BAND = {3.5: 'A', 8.0: 'B'}
LEG_L = LEG_BAR + LEG_FOOT                                  # 19.75: from the pin to the pad, which is how far a folded leg reaches along the leaf (plus the pad's radius)
def _legspan(i): a, b = LEG_X[i], LEG_X[i] + LEG_DIR[i] * (LEG_L + LEG_PAD_R); return (min(a, b) - LEG_T / 2, max(a, b) + LEG_T / 2)
LEG_SPAN = tuple(_legspan(i) for i in range(4))             # the x range each folded leg lies over
for _i in range(4):
    for _k in range(_i + 1, 4):
        if LEG_U[_i] == LEG_U[_k]: assert LEG_SPAN[_i][1] + 1 <= LEG_SPAN[_k][0] or LEG_SPAN[_k][1] + 1 <= LEG_SPAN[_i][0], 'two folded legs in one band would meet'
assert all(LEAF_X0 + .5 <= a and b <= LEAF_X1 - .5 for a, b in LEG_SPAN), 'a folded leg would stick out past the end of the leaf'
# the locking leg bracket RB21 is TWO PIECES OF ANGLE (user, 2026-12-04: 'Cant i just do two l brackets into the plywood then one bolt that goes in the middle where it would bend? How would the stop portion work?', then 'which should i do?' and 'go ahead with B but add more instruction images'; it was
# a 1/16 in stainless base plate with two 1/8 in ears, which nobody sells ready-made, and ordinary corner braces are only about 5/8 in wide, too narrow for the stop bolt, and 1 1/2 in tall, too tall beside the posts). Each bracket is two pieces of 1 x 1 x 1/8 in angle (aluminum from a hardware store, or stainless), cut 1 1/2 in long, the upright trimmed from 1 in to 3/4 in,
# screwed to the back of the leaf with the feet pointing OUTWARD, the uprights 1 9/16 in apart inside with the leg between them. A 1/4-20 x 2 1/4 in bolt through both uprights and the leg is the pin, a second bolt 1/2 in beside it, on the side away from the fold, is the stop (the leg lands against it at exactly 90 degrees). My suggestion, nothing tested.
BRK_EAR_T, BRK_EAR_W, BRK_EAR_H = .125, 1.5, .75           # an upright: thick, long along the wall (1/2 in on the fold side of the pin and 1 in on the stop side: both bolt holes are 1/2 in from an end), tall (trimmed from the angle's 1 in so it clears the posts)
BRK_LEGL = 1.0                                              # the angle stock is 1 x 1 x 1/8 in: each leg is 1 in measured on the outside, so the foot reaches 1 in from the upright's inner face (the heel), pointing away from the leg
BRK_FOOT = BRK_LEGL - BRK_EAR_T                             # the foot beyond the upright's outer face: 7/8 in
BRK_STOP_OFF = .5                                           # the stop bolt is this far from the pin, on the side away from the fold
BRK_GAP = LEG_W + .0625                                     # the uprights are 1 9/16 in apart inside (1/32 in each side of the leg)
BRK_SPAN_U = BRK_GAP + 2 * BRK_LEGL                         # 3 9/16 in across the leaf, foot tip to foot tip
BRK_SCREW_N = 2                                             # pan head #6 x 1/2 in screws in each foot (HW28; pan head, so nothing to countersink), centered on the exposed foot (7/16 in out from the upright's outer face), 3/8 and 1 1/8 in from the fold-side end
BRK_SCREW_OUT = BRK_FOOT / 2
BRK_SCREW_X = (.375, 1.125)                                 # along the piece, from its fold-side end
BRK_FOOT_HOLE = '5/32'                                      # the clearance hole in the foot for the #6 screw
BRK_SCREW_PILOT = '1/16'                                    # the pilot hole in the plywood
BRK_STOCK_FT = 2                                            # buy 2 ft of angle (the eight pieces need a foot with the saw cuts)
BRK_PIN_END = .5                                            # the pin hole is 1/2 in from the fold-side end of a piece, the stop hole 1/2 in on and 1/2 in from the other end: the two holes are symmetric, so all eight pieces are drilled the same and a piece can go on either side
# the cord (my sketch): one cord per leg from the foot, through a ring eye in the corridor between the two rows of legs (5 3/4 in from the free edge), east to the turn-around eye at the east end and back to the knob; a cam cleat holds the knob when it is pulled
CORR_U = 5.75                                               # the corridor's center line, in from the free edge (the rows of legs are 3 1/2 and 8 in in, so it has about 15/16 in clear between the feet of the two rows of brackets, 5/8 in or more is needed)
CORD_EOFF = 11                                              # each leg's eye is this far along the wall from its pin, toward the way the leg folds
CORD_X = LEAF_X1 - .6                                       # the turn-around eye at the east end
CORD_PULL = 14                                              # pull the knob this far (west) to fold the legs
CORD_J0 = CORD_X - 1.4                                      # the knob at rest (legs down)
CORD_J1 = CORD_J0 - CORD_PULL                               # the knob pulled (legs folded)
CCL_X = CORD_J1 - 2.5                                       # the cam cleat, 2 1/2 in west of the pulled knob
EYES_X = (LEG_X[0] + CORD_EOFF, (LEG_X[0] + CORD_EOFF + LEG_X[1] + CORD_EOFF) / 2, LEG_X[1] + CORD_EOFF, (LEG_X[1] + CORD_EOFF + (LEG_X[2] + CORD_EOFF + LEG_X[3] - CORD_EOFF) / 2) / 2, (LEG_X[2] + CORD_EOFF + LEG_X[3] - CORD_EOFF) / 2, CORD_X)   # the six ring eyes in the corridor: legs 3 and 4 share the one at 61 1/4
assert CORD_J1 > CCL_X + 1 and all(abs(e - CCL_X) > 3 for e in EYES_X), 'the cam cleat would sit on a cord eye'
CORD_TAIL_X = EYES_X[3] - .15                                # the pull cord's tail guide eye (user, 2026-12-06: the rigging guide; my suggestion, the Cord 3D page has it at the same place): a small ring eye next to the fourth ring eye, in line with the cleat, so the tail and its stopper knot hang from the leaf instead of dangling; the stopper knot sits just west of it and travels CORD_PULL west when the knob is pulled
assert CORD_TAIL_X < CCL_X - 2 and CORD_J0 > CCL_X, 'the pull cord must run knob, cleat, tail eye going west'
CORD_EYE_OF = (0, 2, 4, 4)                                  # the ring eye each leg's cord goes through: the 1st, 3rd, 5th, 5th (L.cord.eyeOf in ia_core.js)
def cord_stand(i):
    """leg i's cord from its screw eye to its ring eye, with the leg standing and folded flat, in inches (a straight line in space)"""
    px, pu, d = LEG_X[i], LEG_U[i], LEG_DIR[i]; toward = 1 if pu < CORR_U else -1
    lat = CORR_U - (pu + toward * (LEG_W / 2 + EYE_OUT)); ex = EYES_X[CORD_EYE_OF[i]]     # the screw eye is in the corridor side of the leg, LEG_EYE_UP above the end of the wood
    st = _m.sqrt((ex - px) ** 2 + lat ** 2 + (LEG_PIN_DROP + LEG_BAR - LEG_EYE_UP) ** 2)
    fo = _m.sqrt((ex - (px + d * (LEG_BAR - LEG_EYE_UP))) ** 2 + lat ** 2 + LEG_PIN_DROP ** 2)
    return st, fo
def cord_len(i):
    """leg i's cord from its screw eye (leg standing) to the knob at rest, in inches"""
    return cord_stand(i)[0] + (CORD_X - EYES_X[CORD_EYE_OF[i]]) + (CORD_X - CORD_J0)
CORD_CUT = tuple(cord_len(i) + 12 for i in range(4))         # cut lengths (user, 2026-12-06: the rigging guide; my estimate): the path and 12 in for the two knots and the adjustment: 7 ft 7 in, 5 ft 9 in, 4 ft, 4 ft
CORD_PULL_CUT = (CORD_J0 - CORD_TAIL_X) + CORD_PULL + 8      # the pull cord: knob to the tail eye, the 14 in the stopper knot travels past it, and 8 in of knots: 3 ft 8 in
def ftin(v):
    """inches as feet and inches: 91.0 -> '7 ft 7 in'"""
    n = round(v); f, i = divmod(n, 12); return f'{f} ft {i} in' if f else f'{i} in'
assert LEG_PIN_DROP - LEG_T / 2 >= .0625, 'a folded leg would lie on the leaf'
assert BRK_EAR_H - LEG_PIN_DROP >= BRK_EAR_T * 2 - 1e-9, 'the pin hole would be too close to the top of the upright'
assert BRK_EAR_W - BRK_PIN_END - BRK_STOP_OFF >= .375 - 1e-9 and BRK_PIN_END >= .375 - 1e-9 and abs(BRK_PIN_END - (BRK_EAR_W - BRK_PIN_END - BRK_STOP_OFF)) < 1e-9, 'a bolt hole would be too close to the end of an upright'
assert LEG_U[1] - LEG_U[0] - BRK_SPAN_U >= .6, 'the feet of the two rows of brackets would leave too little room for the cord between them'
assert LEG_U[0] - BRK_SPAN_U / 2 >= 1.5, 'a foot would reach too near the free edge'
BRK_SPAN_X = tuple((LEG_X[i] - (BRK_EAR_W - BRK_PIN_END if LEG_DIR[i] > 0 else BRK_PIN_END), LEG_X[i] + (BRK_PIN_END if LEG_DIR[i] > 0 else BRK_EAR_W - BRK_PIN_END)) for i in range(4))   # the x range of each bracket (1.5 long: the stop side is the longer, 1.0)
assert all(LEAF_X0 + .5 <= a and b <= LEAF_X1 - .5 for a, b in BRK_SPAN_X), 'a bracket would stick out past the end of the leaf'
assert BRK_STOP_OFF >= LEG_T / 2 + .125 - 1e-9, 'the stop bolt would be inside the leg'
BRK_BOLT_L = 2.25                                           # the pin and stop bolts are 1/4-20 x 2 1/4 in (with the 1x2 leg the ears are 1.81 in apart outside; a 2 in bolt would not get through the ears and a nyloc nut)
assert LEG_W + 2 * (.03 + BRK_EAR_T) + .3125 + .1 <= BRK_BOLT_L, 'the bolt is too short for the ears and the nyloc nut'
# (the T-nut checks are gone, 2026-12-03)
# 
# 
assert FOOT_SCREW_L <= FOOT_HOLE_DEEP, 'the foot stem would bottom out in its hole'
assert LEG_PIN_DROP - LEG_PAD_R >= .05, 'the foot base would touch the leaf when the leg is folded (it must be 3/4 in across or smaller)'
assert LEG_EYE_UP - EYE_PILOT / 2 >= FOOT_HOLE_DEEP + .25 and LEG_EYE_UP <= 3 and EYE_SHANK < LEG_W - .5, 'the screw eye would be too close to the foot\'s pilot hole (or too far from the foot end), or its thread too long for the leg'
assert VENT_Z0 - .25 >= LEG_U[1] + LEG_W / 2 + 1, 'the vent would be too close to the legs and cords'
assert all(h - HINGE_L / 2 >= VENT_X1 or h + HINGE_L / 2 <= VENT_X0 or VENT_DROP >= HINGE_W + 1 for h in HINGE_C), 'the vent would hit a hinge half'
END_X = (COUCH_X0, C0 - RAIL_T)                 # the two end rails (2x4, 1 1/2 thick): 5 to 6 1/2 and 72 1/2 to 74 (the east one rests on the closet cleat, which is 3/4 wide, under its east half)
assert FR_Y == 24.5 and RAIL_SHORT == FR_Y - 2 * RAIL_T
CROSS_X = (26.0, 46.0)                          # the two cross rails (left edges, 1 1/2 thick): 26 to 27 1/2 and 46 to 47 1/2, so the spans are about 20 in and the lid's hole (50 to 72 1/2) lies between the second one and the east end rail
POST_Y = (FR_Y - 1.5, FR_Y)                     # a post is 1 1/2 square and stands directly under the front rail, flush with its faces (23 to 24 1/2 out) (user, 2026-12-04: 'don't extend them out for chairs under'; it was 1/2 in proud of the rail's face, 23 1/2 to 25 out, lawn chair storage left the plan 2026-12-07)
POST_LEAF_GAP = HS_Y0 + HS_W + .12 - POST_Y[1]  # from the posts' front face to the back of the hanging leaf: 1 5/8 in (it was 1 1/8 with the posts 1/2 in proud); a folded leg and its bracket take 7/8 in of it
assert POST_LEAF_GAP - (LEG_PIN_DROP + LEG_T / 2) >= .5, 'a folded leg and its bracket would come too near the front posts'
# THE THIRD POST (user, 2026-12-01: 'Put another leg in front corner of the couch where the gear box is'): a third post under the front rail at its east end, 71 3/4 to 73 1/4 in along (just west of the cleat, which is 73 1/4 to 74),
# 23 to 24 1/2 out like the other two (flush under the front rail since 2026-12-04), so it stands in front of the gear box (the box is 20 deep, its front edge 3 1/2 in behind the post) and clear of the wheel well, the battery and the cleat; same 1 1/2 in square leg with T-nut and screw-out foot, glued and pocket-screwed.
POST_X = (COUCH_X0, 41.5, C0 - .75 - POST)       # three posts under the front rail: at the west end (5 to 6 1/2), just west of the left-face parts (41 1/2 to 43) and at the east end (71 3/4 to 73 1/4); the first two are 35 in apart clear
POST_FOOT, POST_FOOT_BASE, POST_TNUT_HOLE = '3/8-16', 1.375, 7 / 16     # the feet of the three posts and the three back legs (user, 2026-12-03: a heavy-duty 3/8-16 leveling foot kit with T-nuts and a large base; was 1/4-20): the base is about 1 3/8 in across (from the listings), so it sits inside the 1 1/2 in post; the T-nut hole is about 7/16 in (match the kit's barrel)
assert POST_FOOT_BASE <= POST, 'the foot base would stick out beside the post'
# THE CLOSET CLEAT IS GONE (user, 2026-12-12: 'instead of the cleat, let's put a way to contain the front leg next to the cabinet to the ground instead, then the back legs will get attached as well to the back wall to prevent shifting'): the 3/4 x 1 hardwood cleat that was glued and screwed
# to the closet's side panel (GB18, with its two dowels GB11 and HW9, and 8 of the #8 x 1 in screws HW25; it was notched over the breaker the same day, 1 to 4 1/2 in out and 1/2 in deep, see git history) is RETIRED; the numbers are not reused. The east end of the couch base now stands on the
# east front post (71 3/4 to 73 1/4 along), which is held to the floor by a FLOOR SOCKET (GB21, my design; the user said 'a way to contain the front leg to the ground'): a 3/4 in block, 3 x 3 in, with a 1 1/2 in round hole through it for the post's foot (its base is 1 3/8 in across), centered under the post
# and screwed down to the floor with four #10 x 2 in screws (HW2, the same screw as the box's floor cleat: into the floor's ribs where you can find them). The foot stands on the floor inside the hole, so the post cannot slide in any direction but lifts straight out. The back legs stay screwed to the wall (S1 and S2), so the two together stop the couch base shifting.
CLOSET_GAP = .75                                              # the east post stands 3/4 in west of the closet's west face (where the cleat was); the base does not touch the closet
SOCK_W, SOCK_T, SOCK_HOLE = 3.0, .75, 1.5                     # the floor socket block: 3 x 3 in, 3/4 thick, with a 1 1/2 in round hole (the foot base is POST_FOOT_BASE, 1 3/8)
SOCK_CX = POST_X[2] + POST / 2; SOCK_CY = (POST_Y[0] + POST_Y[1]) / 2          # the post's center: 72 1/2 along, 23 3/4 out
SOCK_X0, SOCK_X1, SOCK_Y0, SOCK_Y1 = SOCK_CX - SOCK_W / 2, SOCK_CX + SOCK_W / 2, SOCK_CY - SOCK_W / 2, SOCK_CY + SOCK_W / 2
SOCK_SCREW_OFF = (SOCK_W - SOCK_HOLE) / 4 + SOCK_HOLE / 2      # the four screws are in the middle of the 3/4 in wall beside the hole: 1 1/8 in from the center each way
SOCK_SCREWS = 4
assert SOCK_HOLE >= POST_FOOT_BASE + 1 / 16 - 1e-9, 'the socket hole is too tight for the foot base'
assert (SOCK_W - SOCK_HOLE) / 2 >= .75 - 1e-9, 'the socket walls are thinner than 3/4 in'
assert SOCK_X1 <= C0 + 1e-9, 'the floor socket would be inside the closet'
assert SOCK_Y0 >= BOX_D + .5, 'the floor socket would touch the gear box'
assert POST_X[2] + POST <= C0 - CLOSET_GAP + 1e-9, 'the east post would touch the closet'
assert POST_Y[0] > BOX_D + 1, 'the east post would be too close to the gear box'
assert POST_X[2] >= BOX_X0 and POST_X[2] + POST <= BOX_X1, 'the east post is in front of the gear box'
CLOSET_PANEL_T = .5                                           # the closet's side panel is 1/2 in plywood (user, 2026-11-30): the gear box's east side is screwed to it (HW25)
assert LID_Y1 <= HS_Y0 - 3 + 1e-9, 'there must be plywood in front of the lid hole'
# the lid ledges (my addition, 2026-11-30: with the rail across the old cabinet and the tray lip gone, nothing under the deck carried the lid), 3/4 x 1 1/2 in hardwood. Since the rails are 2x4 (2026-12-02) the opening's back edge (1 1/2 out) is exactly the back
# rail's front face and its east edge (72 1/2) the east end rail's west face, so there is no room for a ledge under the plywood on those two sides: the back ledge and the east ledge are stood ON EDGE against the rails' faces (3/4 proud of the face into the opening,
# 1 1/2 tall, top at the plywood's underside, screwed through into the rail), and only the front ledge and the west ledge are still flat under the plywood, 3/4 under it and 3/4 into the opening. Order: back, front, west, east.
LEDGES = [(LID_X0 - LEDGE_T, LID_X1, LID_Y0, LID_Y0 + LEDGE_T), (LID_X0 - LEDGE_T, LID_X1, LID_Y1 - LEDGE_T, LID_Y1 + LEDGE_T),
          (LID_X0 - LEDGE_T, LID_X0 + LEDGE_T, LID_Y0 + LEDGE_T, LID_Y1 - LEDGE_T), (LID_X1 - LEDGE_T, LID_X1, LID_Y0 + LEDGE_T, LID_Y1 - LEDGE_T)]      # (x0, x1, y0, y1)
LEDGE_H = (LEDGE_W, LEDGE_T, LEDGE_T, LEDGE_W)          # their heights: the back and east ledges stand on edge (1 1/2 tall, 3/4 proud), the front and west ones lie flat (3/4); every top is at DECK_U, the plywood's underside
LEDGE_ON_RAIL = (True, False, False, True)              # the back and east ledges are screwed to a rail's face
# the finger slot in the gear lid (user, 2026-11-30: 'add the finger slot to the diagrams'; the size and the place are mine): a through-slot 1 1/2 x 5 in with rounded ends (the same as the hand slot in the deck), centered across the lid, its
# front edge 1 5/8 in behind the lid's front edge. It is set back so the fingertips can hook under the lid's underside in front of it: the front ledge is only under the last 5/8 in of the lid (its back edge is 3/4 in inside the opening), leaving 1 in free.
FSLOT_L, FSLOT_W, FSLOT_BACK = 5, 1.5, 1.625
FSLOT_X0 = (LID_X0 + LID_X1) / 2 - FSLOT_L / 2; FSLOT_X1 = FSLOT_X0 + FSLOT_L
FSLOT_Y1 = LID_Y1 - .125 - FSLOT_BACK; FSLOT_Y0 = FSLOT_Y1 - FSLOT_W
FSLOT_HOOK = (LID_Y1 - LEDGE_T) - FSLOT_Y1       # lid underside in front of the slot that is not over the ledge: 1 in
assert FSLOT_HOOK >= .75 - 1e-9, 'the fingertips would have no room under the lid in front of the slot'
assert abs(LID_Y0 - RAIL_T) < 1e-9, 'the back ledge stands on the back rail\'s front face, so the opening starts there'
assert abs(LID_X1 - END_X[1]) < 1e-9, 'the east ledge stands on the east end rail\'s west face, so the opening ends there'
assert LID_X0 - LEDGE_T >= CROSS_X[1] + RAIL_T - 1e-9, 'the west ledge would hit the cross rail'
assert LID_Y1 + LEDGE_T <= FR_Y - RAIL_T + 1e-9, 'the front ledge would hit the front rail'
assert all(abs(l[1] - l[0]) > 0 and abs(l[3] - l[2]) > 0 for l in LEDGES)
# the backboard (user, 2026-11-30: 'I will have a piece of plywood at the end by the back door that will be like a backboard for the couch', then 'the backboard is half moon and prevents a pillow from falling between the couch and back door';
# the size, the place and the fixing are mine, none was given): a half disc of 3/4 in plywood, its flat edge down on the deck at the rear end of the couch (5 to 5 3/4 in along, over the west end rail), as wide as the deck (the wall to the front edge, 26 in),
# so its radius is 13 in and its top is 13 in above the deck (33 1/2 in up, 8 in over the seat cushion), where the pillow stops. It is glued to the deck and held by two flat steel mending plates on its rear (door side) face, each straddling the joint with the end rail
# (screws into the plywood above and into the rail below), so nothing shows on the cushion side. The seat and back cushions end against its face. The handholds the user will cut 'under' it are not drawn (where and how big is not given).
# The same numbers as L.cmod.bb in ia_core.js, so change both.
BB_T = .75
BB_X0, BB_X1 = COUCH_X0, COUCH_X0 + BB_T
BB_Y0, BB_Y1 = 0, CB_Y1
BB_R = (BB_Y1 - BB_Y0) / 2; BB_CY = (BB_Y0 + BB_Y1) / 2
BB_Z0 = PLAT; BB_Z1 = PLAT + BB_R                # 20 1/2 to 33 1/2
BB_ABOVE = BB_Z1 - SEAT_T                        # 8 in over the seat cushion at the middle
BB_PLATE_Y = (5.0, 21.0)                         # the two mending plates' centers, out from the wall
BB_PLATE_W, BB_PLATE_L = 1.5, 6                  # 1 1/2 x 6 in, 2 in up the board and 4 in down over the rail's face (18 to 24 up); the screws are #8 x 5/8
BB_PLATE_Z0 = PLAT - 3; BB_PLATE_Z1 = BB_PLATE_Z0 + BB_PLATE_L
assert BB_X1 <= END_X[0] + .75 + 1e-9, 'the backboard must stand over the west end rail'
assert BB_PLATE_Z0 + .75 >= BR_Z0 + .5 and BB_PLATE_Z0 + 1.75 <= DECK_U - .25 + 1e-9, 'the two lower screws of a plate must land on the end rail\'s face (16 1/4 to 19 3/4 up)'
# the wall cabinets: the bottom was 61, raised 2 in to 63 (user: 'make the wall cabinets be 2 in higher'); the top stays at the finished ceiling at the wall
CAB_BOT = 63; CAB_TOP = 74.0625; DOOR_H = 10; DOOR_Z0 = CAB_BOT + .5; DOOR_Z1 = DOOR_Z0 + DOOR_H   # the dinette side cabinet (89 to 154)
# the cabinet over the couch (0 to 74) is 2 in higher again (user, 2026-11-14: 'Raise the wall cabinets over the couch to 65'), so a seated head clears the taller couch (then 'Move the cabinet to 66 in', 2026-11-27; and on 2026-12-10 it became 14 in tall from the ceiling down, see CAB_BOT_C below): was 8 1/16 tall, doors 8 in
# the wall cabinets go all the way up to the plywood ceiling (user, 2026-11-28), hung before the slats: the top follows the curve of the roof; heights of the plywood underside 0, 2, 4 ... 14 in out from the wall (the plan's ia_core.js: the roof arc minus the 1/2 in strips and the 3/16 plywood; recompute if the roof numbers change)
CAB_TOP_PROFILE = [(0, 74.8125), (2, 74.8125), (4, 75.0995), (6, 75.6525), (8, 76.1635), (10, 76.6355), (12, 77.0675), (14, 77.4605)]
CAB_TOP_W = CAB_TOP_PROFILE[0][1]; CAB_TOP_F = CAB_TOP_PROFILE[-1][1]      # at the wall 74 13/16, at the front 77 7/16
# the closet goes up to the plywood too (user, 2026-11-29): 25 deep, so its front is 78.94 up (the plywood underside at 25 in out), and its door goes up to 78.69
CLO_TOP_F = 78.94; CLO_DOOR_TOP = 78.69
# THE CABINET OVER THE COUCH IS 14 IN TALL AT THE WALL, measured down from the plywood ceiling (user, 2026-12-10: 'I'm ready to do the cabinets above the couch. against the back wall, they will be 14in tall', then 'tall from the ceiling down 14 in'; I took the 14 at the wall, so 16 5/8 at the front where the roof arcs up): the bottom is 60 13/16, 5 3/16 in lower than the 66 of 2026-11-27, and the plan's seated headroom check goes red (a 6 ft head, 63 up, is 2 3/16 in into it); the doors keep their tops at 73 1/2 like the dinette side, so they were 12 3/16 tall; since 2026-12-12 see the next lines.
# The same numbers as `cabBotC` and `doorHC` in ia_core.js (change both).
# THE BOTTOM IS NOW 61 1/2 (user, 2026-12-12: 'make it 61 1/2 then theres enough head room if we not make it so deep'): 13 5/16 tall at the wall and about 16 at the front, doors 62 to 73 1/2 (11 1/2 tall); the seated head, 62 1/2 up, is still 1 in into it by the plan's height check (the check ignores how far the head is from the wall); the depth stays 14 (`cabDepth` in ia_core.js) until the user says otherwise
CAB_BOT_C = 61.5; CAB_H_C = CAB_TOP_W - CAB_BOT_C; DOOR_Z0_C = CAB_BOT_C + .5; DOOR_Z1_C = 73.5; DOOR_H_C = DOOR_Z1_C - DOOR_Z0_C
assert BB_Z1 + .5 <= CAB_BOT_C, 'the backboard must clear the wall cabinet'
# the side window over the dinette: Van Windows Direct TL201-SE, driver side forward slider (the numbers of window.py and wtemplate.py)
WIN_CX0, WIN_CZ0 = 101.75, 39.0       # the cutout's left edge from the back, and its bottom edge up from the floor (centered on the table, sill 1 in over the backrests)
WIN_CW, WIN_CH = 39.6875, 22.625      # the cutout (the slider frame's outline)
WIN_GW, WIN_GH = 54.35, 29.12         # the glass, overall
WIN_OL, WIN_OB = 9.6875, 2.75         # the glass's left edge is this far left of the cutout, its bottom edge this far below it
WIN_GX0 = WIN_CX0 - WIN_OL; WIN_GX1 = WIN_GX0 + WIN_GW; WIN_GZ0 = WIN_CZ0 - WIN_OB; WIN_GZ1 = WIN_GZ0 + WIN_GH
WIN_CX1 = WIN_CX0 + WIN_CW; WIN_CZ1 = WIN_CZ0 + WIN_CH
AIR = DECK_U - (SH_Z1 + max(DC['h'], INV['h'], CHG['h']))   # air above the tallest unit
def fr8(v):
    """inches as a whole number and eighths: 41.6 -> '41 5/8' (negative: -0.25 -> '-1/4', not '-1 3/4')"""
    if v < 0 and round(-v * 8) > 0: return '-' + fr8(-v)
    n = round(v * 8); w, e = divmod(n, 8)
    if e == 0: return str(w)
    from math import gcd
    g = gcd(e, 8); return (f'{w} ' if w else '') + f'{e // g}/{8 // g}'
def fr16(v):
    """inches as a whole number and sixteenths, the way the interactive page prints them: 41.05 -> '41 1/16' (negative: -0.25 -> '-1/4')"""
    if v < 0 and round(-v * 16) > 0: return '-' + fr16(-v)
    n = round(v * 16); w, e = divmod(n, 16)
    if e == 0: return str(w)
    from math import gcd
    g = gcd(e, 16); return (f'{w} ' if w else '') + f'{e // g}/{16 // g}'

# ---- the back of the leaf from underneath (diagram C3 in leaf.py and the cord figure of the Couch base steps): the leaf level, looking up at the face that was toward the couch; the free edge at the bottom, the hinge line at the top, the rear doors on the left and the closet on the right
# ---- C3, the back of the leaf from underneath (the leaf level, looking up at the face that was toward the couch; the free edge at the bottom, the hinge line at the top, the rear doors on the left and the closet on the right)
def leaf_back(oy, folded, S=8.4, OX=56):
    X=lambda x: OX+S*(x-LEAF_X0)
    U=lambda u: oy+S*(20-u)
    ink='#2C2C2A'; red='#D93025'
    o=[]
    o.append(f'<g class="c-amber"><rect x="{X(LEAF_X0):g}" y="{U(20):g}" width="{S*LEAF_W:g}" height="{S*20:g}" stroke-width="1"/></g>')
    o.append(''.join(f'<rect x="{X(h-HINGE_L/2):g}" y="{U(20):g}" width="{S*HINGE_L:g}" height="{S*HINGE_W:g}" fill="#9AA1A8" stroke="#555" stroke-width="0.6"/>' for h in HINGE_C))
    o.append(f'<rect x="{X(VENT_X0):g}" y="{U(VENT_Z1-.25):g}" width="{S*VENT_W:g}" height="{S*VENT_H:g}" fill="#2B2D31" fill-opacity="0.75" stroke="#2B2D31" stroke-width="0.8"/><text class="ts" x="{X(VENT_CX):g}" y="{U(VENT_Z1-.25)+S*VENT_H/2+3:g}" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff">vent grille</text>')
    o.append(f'<rect x="{X(LEAF_X0+1):g}" y="{U(CORR_U+1.3):g}" width="{S*(CORD_X+.7-LEAF_X0-1):g}" height="{S*2.6:g}" fill="{red}" fill-opacity="0.07" stroke="{red}" stroke-width="0.8" stroke-dasharray="4 3"/>')
    for i in range(4):
        px, pu, d = LEG_X[i], LEG_U[i], LEG_DIR[i]
        for _sg in (-1,1):                                             # the bracket: two pieces of angle, the foot pointing away from the leg, the upright (dark strip) beside it
            _u0=pu+_sg*BRK_GAP/2; _u1=_u0+_sg*BRK_LEGL
            o.append(f'<rect x="{X(BRK_SPAN_X[i][0]):g}" y="{U(max(_u0,_u1)):g}" width="{S*BRK_EAR_W:g}" height="{S*BRK_LEGL:g}" fill="#B9C0C7" stroke="#555" stroke-width="0.6"/><rect x="{X(BRK_SPAN_X[i][0]):g}" y="{U(max(_u0,_u0+_sg*BRK_EAR_T)):g}" width="{S*BRK_EAR_W:g}" height="{S*BRK_EAR_T:g}" fill="#555"/>')
        toward=1 if pu<CORR_U else -1                                  # the cord leaves the pad on the side of the corridor
        if folded:
            ex=px+d*LEG_L
            o.append(f'<rect x="{X(min(px,ex)):g}" y="{U(pu+LEG_W/2):g}" width="{S*LEG_L:g}" height="{S*LEG_W:g}" fill="#D6B56F" stroke="{ink}" stroke-width="0.8"/>')
            o.append(f'<circle cx="{X(ex):g}" cy="{U(pu):g}" r="{S*LEG_PAD_R:g}" fill="#151618"/>')
            ax,au=px+d*(LEG_BAR-LEG_EYE_UP),pu+toward*(LEG_W/2+EYE_OUT)
        else:
            o.append(f'<circle cx="{X(px):g}" cy="{U(pu):g}" r="{S*LEG_PAD_R:g}" fill="#151618" fill-opacity="0.85"/><rect x="{X(px-LEG_T/2):g}" y="{U(pu+LEG_W/2):g}" width="{S*LEG_T:g}" height="{S*LEG_W:g}" fill="#D6B56F" stroke="{ink}" stroke-width="0.8"/>')
            ax,au=px,pu+toward*(LEG_W/2+EYE_OUT)
        o.append(f'<text class="th" x="{X(px):g}" y="{U(pu)+4:g}" text-anchor="middle" style="font-size:11px;fill:#fff;{"" if folded else "display:none"}">{i+1}</text>' if folded else f'<text class="th" x="{X(px):g}" y="{U(pu)-S*LEG_PAD_R-3:g}" text-anchor="middle" style="font-size:11px">{i+1}</text>')
        # the cord: foot, its ring eye, along the corridor to the turn-around eye, back to the knob
        ei=(0,2,4,4)[i]; ex_=EYES_X[ei]; ju=CORR_U+(i-1.5)*.25
        jx=CORD_J1 if folded else CORD_J0
        o.append(f'<polyline points="{X(ax):g},{U(au):g} {X(ex_):g},{U(ju):g} {X(CORD_X):g},{U(ju):g} {X(jx):g},{U(CORR_U):g}" fill="none" stroke="{red}" stroke-width="1.1"/>')
    o.append(''.join(f'<circle cx="{X(e):g}" cy="{U(CORR_U):g}" r="{S*.38:g}" fill="#fff" stroke="{red}" stroke-width="1.4"/>' for e in EYES_X))
    jx=CORD_J1 if folded else CORD_J0
    o.append(f'<line x1="{X(jx):g}" y1="{U(CORR_U):g}" x2="{X(CCL_X):g}" y2="{U(CORR_U):g}" stroke="{red}" stroke-width="1.6"/><line x1="{X(CCL_X):g}" y1="{U(CORR_U):g}" x2="{X(CCL_X-CORD_PULL*.6):g}" y2="{U(CORR_U):g}" stroke="{red}" stroke-width="1.6" stroke-dasharray="2 2"/>')
    o.append(f'<rect x="{X(CCL_X-1.2):g}" y="{U(CORR_U+.5):g}" width="{S*2.4:g}" height="{S:g}" fill="{"#2F7D4F" if folded else "#9AA1A8"}" stroke="#333" stroke-width="0.8"/>')
    o.append(f'<circle cx="{X(CORD_TAIL_X):g}" cy="{U(CORR_U+.5):g}" r="{S*.3:g}" fill="#fff" stroke="{red}" stroke-width="1.2"/><circle cx="{X(CORD_TAIL_X-.55-(CORD_PULL if folded else 0)):g}" cy="{U(CORR_U+.5):g}" r="{max(2,S*.3):g}" fill="#333"/>')   # the tail eye and the stopper knot (it travels CORD_PULL west when the knob is pulled)
    o.append(f'<circle cx="{X(jx):g}" cy="{U(CORR_U):g}" r="{S*.75:g}" fill="#A8794A" stroke="#5A3A00" stroke-width="1"/>')
    return '\n'.join(o)
def leaf_back_panel(oy, folded, S=8.4, OX=56):
    t=('Legs folded flat, knob pulled and held in the cleat (day)' if folded else 'Legs down (pads on the floor), knob at rest (bed)')
    L=[f'<text class="th" x="{OX:g}" y="{oy-12:g}" style="font-size:13px">{t}</text>',leaf_back(oy,folded,S,OX)]
    L.append(f'<text class="ts" x="{OX+S*(LEAF_W)/2:g}" y="{oy+S*20+16:g}" text-anchor="middle" style="font-size:10.5px">free edge (the front of the bed)</text><text class="ts" x="{OX+S*(LEAF_W)/2:g}" y="{oy-1:g}" text-anchor="middle" style="font-size:10px;display:none">hinge line</text>')
    return '\n'.join(L)
