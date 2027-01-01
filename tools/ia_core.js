'use strict';
/* ================= sizes ================= */
// k = key, g = group, l = label, d = default, s = step, a/b = min/max, t = type (n number, c checkbox, s select)
const PD = [
  { k: 'cab', g: 'Van', l: 'Cab wall, from the back', d: 154, s: .5, a: 100, b: 200 },
  { k: 'vanW', g: 'Van', l: 'Inside width', d: 68, s: .5, a: 50, b: 90 },
  { k: 'ceil', g: 'Van', l: 'Ceiling height at the wall (bare, to the rib)', d: 75.5, s: .5, a: 60, b: 90 },
  { k: 'numLbl', g: 'Take items out', l: 'Number the items in the side views and list their names and sizes under the drawing (untick to write them on the drawing)', d: true, t: 'c' },
  { k: 'showerOn', g: 'Take items out', l: 'Shower head and valve in the wet bath', d: true, t: 'c' },
  { k: 'linerOn', g: 'Take items out', l: 'Waterproof liner (PVC paneling over the plywood) on the back wall of the shower and inside the shower nook; the cab end is the wall W5 and the other two sides are curtains', d: true, t: 'c' },
  { k: 'microOn', g: 'Take items out', l: 'Microwave and its shelf (untick to take it out of the diagram and the checks)', d: true, t: 'c' },
  { k: 'tvOn', g: 'Take items out', l: 'TV over the nook', d: true, t: 'c' },
  { k: 'towelOn', g: 'Take items out', l: 'Paper towel roll in its recess in the angled front', d: true, t: 'c' },
  { k: 'fridgeOn', g: 'Take items out', l: 'Fridge and its platform (the space it leaves stays empty; the cabinet still starts where the fridge ends)', d: true, t: 'c' },
  { k: 'nookOn', g: 'Take items out', l: 'Jar shelf and the quart jars in the nook (the nook recess itself stays)', d: true, t: 'c' },
  { k: 'drawersOn', g: 'Take items out', l: 'Drawers and shelves under the counter (all of them, with the rail)', d: true, t: 'c' },
  { k: 'battOn', g: 'Take items out', l: 'Battery under the couch', d: true, t: 'c' },
  { k: 'closetOn', g: 'Take items out', l: 'Closet and its doors (the space it leaves stays empty; the dinette still starts where the closet ends)', d: true, t: 'c' },
  { k: 'toiletOn', g: 'Take items out', l: 'Toilet in the wet bath: the Reliance Fold-To-Go, left set up in the stall (at the cab end, sideways, its back against the wall to the fridge)', d: true, t: 'c' },
  { k: 'snItemsOn', g: 'Take items out', l: 'Toilet paper and bottles (and the towel bar, if it is ticked below) in the shower nook', d: true, t: 'c' },
  { k: 'tbarOn', g: 'Take items out', l: 'Towel bar in the rear 6 in of the shower nook (user: remove the 5 in towel bar, so it is off; tick it to put it back)', d: false, t: 'c' },
  { k: 'winOn', g: 'Take items out', l: 'Side window over the dinette (Van Windows Direct TL201-SE, driver side forward slider)', d: true, t: 'c' },
  { k: 'gearOn', g: 'Take items out', l: 'Charging gear on the top plate of the gear box over the battery under the couch (reached from the top, through a loose lid in the deck): the BELTTT inverter, the LiTime DC-DC charger and the VEVOR shore charger', d: true, t: 'c' },
  { k: 'cnOn', g: 'Take items out', l: 'Nook in the wall behind the couch, where the back cushion tilts into the pans (31 to 57 in up) with furring rail S5 cut away there', d: true, t: 'c' },
  { k: 'gcabOn', g: 'Take items out', l: 'Gear box under the east end of the couch (a top plate on two sides, 25 x 20 x 17 with the gear, the battery under it, a loose lid in the deck over it) and the removable couch frame with its three back legs', d: true, t: 'c' },
  { k: 'ventOn', g: 'Take items out', l: 'The vent in the hanging leaf in front of the gear (user, 2026-11-30: a 4 x 12 in louvered grille, high up, between the third and fourth leg slots; user, 2026-12-05: 4 x 12, no screw holes, glued in)', d: true, t: 'c' },
  { k: 'blkBOn', g: 'Take items out', l: 'The middle back leg for the couch frame (20 in; you said "maybe, if needed")', d: true, t: 'c' },
  { k: 'wallsOn', g: 'Take items out', l: 'Floor-to-ceiling walls: behind the dinette backs (at the closet end and behind the driver seat) and one on each side of the fridge', d: true, t: 'c' },
  { k: 'bedX0', g: 'Bed / couch', l: 'Rear end of the couch, along the wall from the back mark (5 since the nook behind the couch: the couch went from 74 to 69 in long, the front end stays at 74, at the gear cabinet and the closet)', d: 5, s: .5, a: 0, b: 30 },
  { k: 'bedLen', g: 'Bed / couch', l: 'Length (69: it was 74, the rear end moved forward 5 in)', d: 69, s: .5, a: 40, b: 120 },
  { k: 'bedD', g: 'Bed / couch', l: 'Depth, closed (the couch on its base, the leaf hanging on the front)', d: 26, s: .5, a: 15, b: 40 },
  { k: 'hsW', g: 'Bed / couch', l: 'Hinge strip width: the front rim of the deck is a 3/4 x this hardwood strip, glued edge to edge to the plywood, that the leaf\'s five hinge halves (about 1 1/2 in wide) screw up into (user, 2026-11-30); the rails and posts under the deck stand behind it and the gear lid\'s opening stops at it', d: 1.5, s: .25, a: 1.5, b: 3 },
  { k: 'ventW', g: 'Bed / couch', l: 'Vent in the leaf: grille width along the wall (the 4 x 12 in register you bought)', d: 12, s: .5, a: 6, b: 18 },
  { k: 'ventH', g: 'Bed / couch', l: 'Vent in the leaf: grille height', d: 4, s: .5, a: 2, b: 6 },
  { k: 'ventX', g: 'Bed / couch', l: 'Vent in the leaf: its center along the wall from the back mark (60 is in front of the DC-DC charger and the east end of the inverter)', d: 60, s: .5, a: 8, b: 72 },
  { k: 'ventDrop', g: 'Bed / couch', l: 'Vent in the leaf: how far its top is under the hinge line (3 leaves 3 in of solid plywood at the hinges)', d: 3, s: .25, a: 1, b: 10 },
  { k: 'bedBack', g: 'Bed / couch', l: 'Leaf width (it hangs down over the front of the couch from a hinge under the deck edge and swings up for the bed; = back cushion length; the hinge is as high as the leaf is long, so the deck underside is this + 1/4 in up: 19 1/2 for the deck at 20 1/2, user, 2026-12-11; it was 20 for a deck at 21)', d: 19.5, s: .5, a: 0, b: 40 },
  { k: 'platform', g: 'Bed / couch', l: 'Seat base: the top of the deck (the seat cushion sits straight on it; the leaf hangs from the underside of its front edge, so the deck underside is 3/4 in lower and 19 3/4 in off the floor for a 19 1/2 in leaf: user, 2026-11-29: the hanging leaf is the design; the deck is 20 1/2 as built, user, 2026-12-11, it was planned at 21). It was 18 1/2 (deck top 17 3/4) with the leaf folded back on the deck', d: 20.5, s: .5, a: 6, b: 30 },
  { k: 'headSit', g: 'Bed / couch', l: 'Seated height of the tallest person, seat top to the top of the head (36 1/2 for 5 ft 11 in, 37 for 6 ft; 5 ft 11 in since 2026-12-12: the user said the clearance is fine for their husband)', d: 36.5, s: .5, a: 30, b: 42 },
  { k: 'mattress', g: 'Bed / couch', l: 'Seat and back cushion thickness (5 since the couch was raised 3 1/2 in, to keep a seated head under the wall cabinets)', d: 5, s: .5, a: 2, b: 12 },
  { k: 'legIn', g: 'Bed / couch', l: 'Legs 1 and 3: how far their pins are in from the leaf free edge (user, 2026-12-01: the legs lie flat on the back of the leaf, along the free edge, and fold down by gravity)', d: 3.5, s: .5, a: 1, b: 8 },
  { k: 'legIn2', g: 'Bed / couch', l: 'Legs 2 and 4: how far their pins are in from the free edge (further in than 1 and 3, so no two folded legs meet; the feet of the two rows of brackets (each 3 9/16 in across) leave about 15/16 in clear between them, and 5/8 in is needed for the cord corridor)', d: 8, s: .5, a: 2, b: 10 },
  { k: 'legBar', g: 'Bed / couch', l: 'Folding leg (pine 1x2, 3/4 x 1 1/2 in; user 2026-12-03, it was 11/16 x 1 1/4 ripped): from its pin to the end of the wood (18 5/8 in cut, the pin hole 3/8 in from the top end; 19 1/8 before the deck was measured at 20 1/2); the rest to the floor is the leveling foot, about 1 in', d: 18.25, s: .125, a: 12, b: 19.75 },
  { k: 'closetW', g: 'Closet', l: 'Width', d: 15, s: .25, a: 8, b: 40 },
  { k: 'closetD', g: 'Closet', l: 'Depth', d: 25, s: .5, a: 10, b: 40 },
  { k: 'rodHi', g: 'Closet', l: 'Rod for the hanging clothes, up from floor', d: 71, s: .5, a: 40, b: 85 },
  { k: 'cloLen', g: 'Closet', l: 'Hanging clothes: length of the longest garment (the drawers are under them)', d: 36, s: .5, a: 20, b: 60 },
  { k: 'hangDrop', g: 'Closet', l: 'Hanger: from the rod down to the shoulder of the garment', d: 3.5, s: .25, a: 1, b: 6 },
  { k: 'cloClear', g: 'Closet', l: 'Clear space between the bottom of the longest garment and the top of the drawers', d: 1, s: .25, a: 0, b: 6 },
  { k: 'cloDrawN', g: 'Closet', l: 'Drawers under the hanging clothes: how many', d: 4, s: 1, a: 1, b: 8 },
  { k: 'cloDrawD', g: 'Closet', l: 'Drawers: depth (the slide length; they pull out about 1 in less than this)', d: 22, s: 2, a: 10, b: 24 },
  { k: 'hinge', g: 'Closet', l: 'Door hinges on the', d: 'rear', t: 's', o: [['rear', 'bed side'], ['cab', 'dinette side']] },
  { k: 'openAng', g: 'Closet', l: 'Doors open to (degrees)', d: 90, s: 5, a: 30, b: 180 },
  { k: 'invL', g: 'Charging gear', l: 'Inverter (BELTTT 2000 W): length, along the wall (14.8 x 7.7 x 3.9 from its listing; measure yours)', d: 14.8, s: .1, a: 6, b: 24 },
  { k: 'invW', g: 'Charging gear', l: 'Inverter: width, out from the wall', d: 7.7, s: .1, a: 4, b: 16 },
  { k: 'invH', g: 'Charging gear', l: 'Inverter: height off the floor', d: 3.9, s: .1, a: 2, b: 10 },
  { k: 'dcL', g: 'Charging gear', l: 'DC-DC charger (LiTime 60 A): length, along the wall (you measured 16 x 9 x 4.5)', d: 16, s: .1, a: 6, b: 20 },
  { k: 'dcW', g: 'Charging gear', l: 'DC-DC charger: width, out from the wall', d: 9, s: .1, a: 4, b: 14 },
  { k: 'dcH', g: 'Charging gear', l: 'DC-DC charger: height off the floor', d: 4.5, s: .1, a: 2, b: 10 },
  { k: 'chL', g: 'Charging gear', l: 'Shore charger (VEVOR 80 A): length, along the wall (you measured 9.5 x 4 x 7: 9.5 long, 7 wide, 4 thick)', d: 9.5, s: .1, a: 4, b: 20 },
  { k: 'chW', g: 'Charging gear', l: 'Shore charger: width, out from the wall', d: 7, s: .1, a: 3, b: 14 },
  { k: 'chH', g: 'Charging gear', l: 'Shore charger: height off the floor (its thickness)', d: 4, s: .1, a: 2, b: 10 },
  { k: 'winX', g: 'Side window', l: 'Window cutout (the slider frame): left edge, from the back (centered over the table at 101 3/4)', d: 101.75, s: .25, a: 60, b: 150 },
  { k: 'winZ', g: 'Side window', l: 'Window cutout: bottom edge (the sill), up from the floor', d: 39, s: .25, a: 25, b: 70 },
  { k: 'winCW', g: 'Side window', l: 'Window cutout: width (from your tape readings: 39 11/16)', d: 39.6875, s: .0625, a: 30, b: 50 },
  { k: 'winCH', g: 'Side window', l: 'Window cutout: height (22 5/8)', d: 22.625, s: .0625, a: 15, b: 30 },
  { k: 'winGW', g: 'Side window', l: 'Window glass, overall: width (54.35 on the listing; it is glued on the outside, over the stamping)', d: 54.35, s: .05, a: 40, b: 70 },
  { k: 'winGH', g: 'Side window', l: 'Window glass, overall: height (29.12)', d: 29.12, s: .05, a: 20, b: 40 },
  { k: 'winOL', g: 'Side window', l: 'Glass edge to cutout: the glass starts this far left of the cutout (9 11/16)', d: 9.6875, s: .0625, a: 0, b: 20 },
  { k: 'winOB', g: 'Side window', l: 'Glass edge to cutout: the glass starts this far below the cutout (2 3/4)', d: 2.75, s: .125, a: 0, b: 8 },
  { k: 'blkA', g: 'Couch frame back legs', l: 'Back leg at the back end: its center, along the wall from the back mark (you said 3 in from the end of the couch: 8 now that the couch starts at 5)', d: 8, s: .25, a: 1.5, b: 70 },
  { k: 'blkB', g: 'Couch frame back legs', l: 'Back leg in the middle (you said 20, if needed)', d: 20, s: .25, a: 1.5, b: 70 },
  { k: 'blkC', g: 'Couch frame back legs', l: 'Back leg at the cabinet end (you said 41)', d: 41, s: .25, a: 1.5, b: 70 },
  { k: 'cnX0', g: 'Couch nook', l: 'Nook behind the couch: starts, along the wall from the back mark (the opening; its rear frame V5 is 1 1/2 in before this)', d: 5, s: .5, a: 0, b: 60 },
  { k: 'cnX1', g: 'Couch nook', l: 'Nook behind the couch: ends (its front frame V6 is 1 1/2 in after this)', d: 74, s: .5, a: 20, b: 98 },
  { k: 'cnZ0', g: 'Couch nook', l: 'Nook: the recess in the steel starts this far up (the pans start at 31, over the 1/8 in strip of S4 at 29 1/2 to 31)', d: 31, s: .5, a: 20, b: 50 },
  { k: 'cnZ1', g: 'Couch nook', l: 'Nook: the recess in the steel ends this far up (the pans end at 56 1/2, the strip of S6 is 56 1/2 to 58)', d: 57, s: .5, a: 40, b: 70 },
  { k: 'cnLine', g: 'Couch nook', l: 'Nook lining: 1/4 in plywood on the 1/8 in ribs for the back, with a floor on S4, a ceiling under S6 and two sides (0 = bare steel). The depth from the face of the walls to the back is then 3 3/4 + 3/4 + the wall covering - 1/8 - this: 4 1/2', d: .25, s: .125, a: 0, b: .75 },
  { k: 'cnTilt', g: 'Couch nook', l: 'Back cushion tilt, degrees back from upright (12 is what the side view C draws)', d: 12, s: .5, a: 0, b: 25 },
  { k: 'fwT', g: 'Floor-to-ceiling walls', l: 'Wall thickness (the walls are inside the closet and the counter cabinet, so nothing else moves)', d: .75, s: .125, a: .25, b: 3 },
  { k: 'benchLen', g: 'Dinette', l: 'Bench length', d: 19.5, s: .5, a: 10, b: 40 },
  { k: 'benchD', g: 'Dinette', l: 'Bench depth', d: 28, s: .5, a: 15, b: 45 },
  { k: 'seatH', g: 'Dinette', l: 'Seat height', d: 17.5, s: .5, a: 10, b: 26 },
  { k: 'backH', g: 'Dinette', l: 'Backrest top', d: 38, s: .5, a: 20, b: 50 },
  { k: 'pillowT', g: 'Dinette', l: 'Backrest cushion thickness (lies on the lowered table)', d: 2.9, s: .1, a: 1, b: 8 },
  { k: 'tableAuto', g: 'Dinette', l: 'Table fills the space between the benches', d: true, t: 'c', f: 'tableLen' },
  { k: 'tableLen', g: 'Dinette', l: 'Table length', d: 26, s: .5, a: 10, b: 70 },
  { k: 'tableD', g: 'Dinette', l: 'Table depth', d: 28, s: .5, a: 10, b: 45 },
  { k: 'tableH', g: 'Dinette', l: 'Table height', d: 29, s: .5, a: 20, b: 40 },
  { k: 'cabBot', g: 'Wall cabinets', l: 'Bottom of the dinette side cabinet, up from floor (63 since they were raised 2 in; the top stays at the finished ceiling, so they are 2 in shorter)', d: 63, s: .5, a: 40, b: 80 },
  { k: 'cabBotC', g: 'Wall cabinets', l: 'Bottom of the cabinet over the couch, up from floor (61 1/2 since 2026-12-12, user: make it 61 1/2; 13 5/16 tall at the wall, measured down from the plywood ceiling at 74 13/16, and about 16 at the front; it was 60 13/16 (14 in tall at the wall) on 2026-12-10 and 66 before, raised on 2026-11-14 and 2026-11-27 so a seated head clears it; the headroom check is red below 63 1/2)', d: 61.5, s: .0625, a: 40, b: 80 },
  { k: 'cabBackIn', g: 'Wall cabinets', l: 'Set a solid back of the cabinets in from the wall (0 = open backs: the sides are cut to follow the leaning wall)', d: 0, s: .5, a: 0, b: 8 },
  { k: 'cabDepth', g: 'Wall cabinets', l: 'Depth', d: 14, s: .5, a: 6, b: 24 },
  { k: 'doorH', g: 'Wall cabinets', l: 'Door height on the dinette side (3 doors a side, widths follow the cabinet; 10 now the cabinets are 2 in shorter)', d: 10, s: .5, a: 6, b: 24 },
  { k: 'cabToCeil', g: 'Wall cabinets', l: 'The wall cabinets go all the way up to the plywood ceiling, hung before the slats (user, 2026-11-28): their tops and sides are cut to the curve of the roof, so the front is taller than the back, and the slats stop at their fronts (untick for flat tops at the finished ceiling height at the wall)', d: true, t: 'c' },
  { k: 'closetToCeil', g: 'Closet', l: 'The closet (its door and drawers) goes up to the plywood ceiling too, like the wall cabinets (user, 2026-11-29): its top and sides are cut to the curve of the roof and its door is taller (needs the wall cabinets to ceiling ticked)', d: true, t: 'c' },
  { k: 'doorHC', g: 'Wall cabinets', l: 'Door height on the couch side (11 1/2: its top is at 73 1/2 like the dinette doors, so it follows the cabinet bottom; it was 12 3/16 at 60 13/16 and 7 when the cabinet was 8 13/16 tall at the wall)', d: 11.5, s: .0625, a: 6, b: 24 },
  { k: 'panW', g: 'Passenger side', l: 'Shower pan length', d: 36, s: .5, a: 20, b: 50 },
  { k: 'panD', g: 'Passenger side', l: 'Shower pan depth', d: 24, s: .5, a: 16, b: 36 },
  { k: 'snookX0', g: 'Passenger side', l: 'Shower nook: where it starts along the wall, from the back (user, 2026-12-29: 8 7/8, running to 24 1/2, so it is not centered on the pan any more; it was 12; 7 1/2 is the least that keeps its rear frame on the full-depth steel, past 6 in)', d: 8.875, s: .125, a: 7.5, b: 20 },
  { k: 'snookLen', g: 'Passenger side', l: 'Shower nook length along the wall (user, 2026-12-29: 15 5/8, 8 7/8 to 24 1/2; it was 12, \'the nook will be not as wide\', and 17 1/4 before that; it grows toward the cab end from where it starts; two toilet paper rolls under the shelf need 9 1/2)', d: 15.625, s: .125, a: 6, b: 21 },
  { k: 'snookH', g: 'Passenger side', l: 'Shower nook height (user, 2026-12-29: 14 1/4, 41 to 55 1/4; it was 16, 38 to 54)', d: 14.25, s: .25, a: 6, b: 40 },
  { k: 'snookTop', g: 'Passenger side', l: 'Shower nook top, up from the floor (user, 2026-12-29: 55 1/4, 1/4 in under the bottom of furring rail S6, so S6 is its ceiling; it was 54, level with the jar nook)', d: 55.25, s: .25, a: 20, b: 70 },
  { k: 'nookLen', g: 'Passenger side', l: 'Jar nook length along the wall (user, 2027-01-01: 18, 72 to 90; it was 17 1/4, 76 to 93 1/4; the nook ends at 90 on the cab side; a shorter nook comes off the rear end)', d: 18, s: .25, a: 6, b: 35.25 },
  { k: 'jarW', g: 'Passenger side', l: 'Jar width, center to center along the shelf (quart jars 3 3/4)', d: 3.75, s: .25, a: 2, b: 6 },
  { k: 'nookRise', g: 'Passenger side', l: 'Jar nook floor: how far it is over the countertop (user, 2027-01-01: 2, so the floor is 40 up; it was 0, the jars stood on the counter)', d: 2, s: .25, a: 0, b: 8 },
  { k: 'nookH', g: 'Passenger side', l: 'Jar nook height, floor to top (user, 2027-01-01: 15, 40 to 55; it was 16 over the countertop, 38 to 54; 15 puts its top level with the bottom of the TV, which is 17 over the countertop)', d: 15, s: .25, a: 8, b: 24 },
  { k: 'headX', g: 'Passenger side', l: 'Shower head: along the wall, from the back (the stall is 0 to the shower pan length; you asked for the plumbing to the left of the nook in the passenger-wall view and around 30 in along, so it is on the cab side of the nook, over the toilet end; 29 keeps its wall run between the blocks of S4 to S7)', d: 29, s: .5, a: 1, b: 35 },
  { k: 'headZ', g: 'Passenger side', l: 'Shower head: height up from the floor (the finished ceiling at the wall is about 74 1/2)', d: 70, s: .5, a: 50, b: 74 },
  { k: 'headOut', g: 'Passenger side', l: 'Shower head: how far it sticks out from the wall on its arm', d: 6, s: .5, a: 2, b: 14 },
  { k: 'valveX', g: 'Passenger side', l: 'Shower valve (mixer handle): along the wall, from the back (around 30, as you said: 29, under the head, on the cab side of the nook; the hot and cold lines rise beside it, between the blocks of S4 at 17 3/4 and 31 1/4)', d: 29, s: .5, a: 1, b: 35 },
  { k: 'valveZ', g: 'Passenger side', l: 'Shower valve: height up from the floor (36: you chose it; it sits between furring rails S4 and S5, and now that the nook is not above it you could raise it to 44)', d: 36, s: .5, a: 26, b: 60 },
  { k: 'toiletW', g: 'Toilet', l: 'Toilet: width, side to side (Reliance Fold-To-Go 14 1/2)', d: 14.5, s: .5, a: 10, b: 24 },
  { k: 'toiletD', g: 'Toilet', l: 'Toilet: depth, front to back (it sits sideways, so this runs along the wall; Fold-To-Go 14 1/2)', d: 14.5, s: .5, a: 10, b: 26 },
  { k: 'toiletH', g: 'Toilet', l: 'Toilet: height of the top of the seat (Fold-To-Go about 14 1/2, low)', d: 14.5, s: .25, a: 10, b: 24 },
  { k: 'tbarBay', g: 'Shower nook contents', l: 'Towel bar bay: width from the rear end of the nook (the rest of the nook holds the toilet paper and the bottles)', d: 6, s: .25, a: 3, b: 12 },
  { k: 'tbarDrop', g: 'Shower nook contents', l: 'Towel bar: how far below the top of the nook', d: 3.5, s: .25, a: 1, b: 8 },
  { k: 'snCord', g: 'Shower nook contents', l: 'Bungee cord across the nook front: height above the shelf board (0 for none; it keeps the bottles from falling out)', d: 5.5, s: .25, a: 0, b: 9 },
  { k: 'snShelf', g: 'Shower nook contents', l: 'Shelf board: its top, up from the floor (toilet paper under it, bottles on it; 46 3/4 is 5 3/4 over the nook floor, as it was at 43 3/4 over 38)', d: 46.75, s: .25, a: 41, b: 55 },
  { k: 'linerT', g: 'Shower liner and drain', l: 'Liner thickness (PVC paneling planks are 8 mm, which is 5/16 in: a placeholder, measure yours)', d: .3125, s: .005, a: .05, b: .5 },
  { k: 'pvcSheet', g: 'Shower liner and drain', l: 'The back wall is ONE solid 4 x 8 ft PVC paneling sheet stood on end (you chose it: no joints; untick for tongue and groove planks)', d: true, t: 'c' },
  { k: 'vdoorOn', g: 'Shower liner and drain', l: 'Small hinged door in the paneling that carries the shower valve, so the back of the valve and its two elbows and lines can be reached (4 stainless screws, hinge on the cab side)', d: true, t: 'c' },
  { k: 'vdoorW', g: 'Shower liner and drain', l: 'Valve door opening: width (starts 1 1/2 in past the nook so that the nook frame V2, with a short piece under it, is its rear jamb; the door is 1 in bigger each way and overlaps the opening 1/2 in all round)', d: 8, s: .25, a: 6, b: 12 },
  { k: 'pvcW', g: 'Shower liner and drain', l: 'PVC plank width, as it covers on the wall (planks only: a 10 in plank with its tongue covers about 9 3/4: measure yours)', d: 9.75, s: .25, a: 4, b: 16 },
  { k: 'curIn', g: 'Shower liner and drain', l: 'Shower curtain rail: how far it runs inside the pan\'s edge (the curtains hang inside the 3 in curb, 6 in overlap in the middle of the front)', d: 1.5, s: .25, a: .5, b: 6 },
  { k: 'linerTop', g: 'Shower liner and drain', l: 'Liner top, up from the floor (the finished ceiling at the wall is about 74 1/2; the head is at 70)', d: 74, s: .5, a: 40, b: 75 },
  { k: 'linerGap', g: 'Shower liner and drain', l: 'Liner: the gap it leaves above the pan edge against the wall, filled with flexible sealant (the pan top is 3.8 up with the 3 in curb; a stiff panel cannot lap over the pan lip)', d: .25, s: .0625, a: 0, b: 1 },
  { k: 'pdrX', g: 'Shower liner and drain', l: 'Shower drain hole: along the wall from the back (5 in from the rear end of the pan, as you said)', d: 5, s: .25, a: 2, b: 34 },
  { k: 'headHole', g: 'Shower liner and drain', l: 'Hole in the liner for the shower arm (the pipe + 1/4 in; a 1/2 in arm is 7/8 across: measure yours)', d: 1.125, s: .125, a: .5, b: 3 },
  { k: 'valveHole', g: 'Shower liner and drain', l: 'Hole in the liner for the shower valve (the part that goes through + 1/4 in; a single-handle cartridge is about 2 in: measure yours)', d: 2.25, s: .125, a: 1, b: 4 },
  { k: 'pdrY', g: 'Shower liner and drain', l: 'Shower drain hole: out from the passenger wall (12 is the middle of the 24 in depth: assumed, check it on the pan)', d: 12, s: .25, a: 2, b: 22 },
  { k: 'snookLip', g: 'Passenger side', l: 'Shower nook front lip (0 for none: a bungee cord across the front keeps things in instead)', d: 0, s: .25, a: 0, b: 4 },
  { k: 'fridgeW', g: 'Passenger side', l: 'Fridge width', d: 22, s: .5, a: 14, b: 30 },
  { k: 'fridgeD', g: 'Passenger side', l: 'Fridge depth', d: 19, s: .5, a: 12, b: 26 },
  { k: 'fridgeH', g: 'Passenger side', l: 'Fridge height', d: 48, s: .5, a: 20, b: 66 },
  { k: 'counterH', g: 'Passenger side', l: 'Counter height', d: 38, s: .5, a: 30, b: 44 },
  { k: 'cabD', g: 'Passenger side', l: 'Cabinet depth', d: 21, s: .5, a: 12, b: 30 },
  { k: 'flatLen', g: 'Passenger side', l: 'Straight part of the cabinet', d: 30, s: .5, a: 10, b: 70 },
  { k: 'sinkD', g: 'Passenger side', l: 'Depth at the sink end (includes the 3/4 in door)', d: 17, s: .5, a: 10, b: 24 },
  { k: 'angLen', g: 'Passenger side', l: 'Length of the angled part of the counter front', d: 15, s: .5, a: 3, b: 40 },
  { k: 'sinkW', g: 'Passenger side', l: 'Sink cabinet width', d: 20, s: .5, a: 12, b: 40 },
  { k: 'sinkBowlD', g: 'Passenger side', l: 'Sink depth: from the countertop down to the underside of the sink, drain included (a guess until the sink is chosen)', d: 7.5, s: .25, a: 2, b: 14 },
  { k: 'slideW', g: 'Passenger side', l: 'Sliding door opening width', d: 51, s: .5, a: 30, b: 70 },
  { k: 'slideH', g: 'Passenger side', l: 'Sliding door opening height', d: 67, s: .5, a: 40, b: 76 },
  { k: 'doorX', g: 'Passenger side', l: 'Sliding door starts at', d: 104, s: .5, a: 80, b: 150 },
  { k: 'flapAuto', g: 'Fold-out table and foot ledge', l: 'Length fits the entry', d: true, t: 'c', f: 'flapLen' },
  { k: 'flapGap', g: 'Fold-out table and foot ledge', l: 'Gap left to the cab wall', d: 2, s: .5, a: 0, b: 10 },
  { k: 'flapLen', g: 'Fold-out table and foot ledge', l: 'Length', d: 29, s: .5, a: 8, b: 60 },
  { k: 'flapD', g: 'Fold-out table and foot ledge', l: 'Depth', d: 15, s: .5, a: 8, b: 30 },
  { k: 'microIn', g: 'Fold-out table and foot ledge', l: 'Microwave: set its back in from the passenger wall (the wall leans in, about 2 1/2 in at its top)', d: 2.5, s: .5, a: 0, b: 8 },
  { k: 'cabSeatH', g: 'Fold-out table and foot ledge', l: 'Cab passenger seat: top of the cushion, up from the floor', d: 17, s: .5, a: 10, b: 30 },
  { k: 'cabSeatOut', g: 'Fold-out table and foot ledge', l: 'Cab passenger seat: how far the cushion sticks out past the cab wall into the living area (the back does not)', d: 1, s: .5, a: 0, b: 10 },
  { k: 'cabSeatFwd', g: 'Fold-out table and foot ledge', l: 'Cab passenger seat pulled all the way forward: the cushion rear edge is this far in front of the cab wall', d: 6, s: .5, a: 0, b: 20 },
  { k: 'cabSeatW', g: 'Fold-out table and foot ledge', l: 'Cab passenger seat cushion: width', d: 20, s: .5, a: 10, b: 30 },
  { k: 'cabSeatD', g: 'Fold-out table and foot ledge', l: 'Cab passenger seat cushion: depth (front to back)', d: 19, s: .5, a: 10, b: 30 },
  { k: 'flapH', g: 'Fold-out table and foot ledge', l: 'Height', d: 29, s: .5, a: 20, b: 40 },
  { k: 'ledgeOff', g: 'Fold-out table and foot ledge', l: 'Foot ledge: distance from the cabinet end to where the foot platform starts (0 = it starts at the end, where it is hinged)', d: 0, s: .5, a: 0, b: 25 },
  { k: 'ledgeLen', g: 'Fold-out table and foot ledge', l: 'Foot ledge: length of the foot platform (it ends this far from the cabinet end when the distance above is 0)', d: 13, s: .5, a: 4, b: 20 },
  { k: 'ledgeH', g: 'Fold-out table and foot ledge', l: 'Foot ledge top, up from floor', d: 8.5, s: .5, a: 3, b: 20 },
  { k: 'tankAuto', g: 'Water tanks', l: 'Fresh water tank fills the floor space to the sink end', d: false, t: 'c', f: 'tankLen' },
  { k: 'tankLen', g: 'Water tanks', l: 'Fresh water tank length (35 leaves the cab-side column under the counter, 73 3/4 to 86 3/4 in, free for the trash can; 41 reaches back to 81 1/4)', d: 35, s: .5, a: 10, b: 70 },
  { k: 'tankD', g: 'Water tanks', l: 'Fresh water tank depth (out from the wall)', d: 16, s: .5, a: 4, b: 20 },
  { k: 'tankH', g: 'Water tanks', l: 'Fresh water tank height', d: 10, s: .5, a: 6, b: 24 },
  { k: 'hotGap', g: 'Water tanks', l: 'Clear space each side of the hot water tank', d: 6, s: .5, a: 0, b: 20 },
  { k: 'hotGal', g: 'Water tanks', l: 'Hot water tank: how much water it holds (gallons; 3.96 gal is 15 liters; its 14 x 14 x 13 in size is the outside of the heater)', d: 3.96, s: .1, a: 1, b: 20 },
  { k: 'hotEmptyLb', g: 'Water tanks', l: 'Heater weight: the hot water tank empty (lb)', d: 2, s: .5, a: 0, b: 60 },
  { k: 'hotX0', g: 'Water tanks', l: 'Hot water tank: where it starts along the wall when it sits on the fresh tank or is placed by hand (from the back; you can drag it)', d: 87.25, s: .5, a: 0, b: 140 },
  { k: 'hotFree', g: 'Water tanks', l: 'Hot water tank: place it by hand at any height and spot (dragging it turns this on; turn it off to go back to the floor or shelf spots)', d: false, t: 'c' },
  { k: 'hotShelf', g: 'Water tanks', l: 'Hot water tank bottom, up from the floor (0 = on the floor; 7.5 = on a shelf over the wheel well; 16.75 = on a shelf 6 in over the fresh tank; 10.75 = sitting on the 10 in fresh tank, on a 3/4 in board that spreads its weight: you said the heater is very light empty, so it sits on the tank)', d: 10.75, s: .5, a: 0, b: 30 },
  { k: 'hotW', g: 'Water tanks', l: 'Hot water tank length along the wall', d: 14, s: .5, a: 6, b: 18 },
  { k: 'hotBack', g: 'Water tanks', l: 'Hot water tank: space behind it for the hot and cold fittings and the relief valve (they are at the back)', d: 1.625, s: .125, a: 0, b: 24 },
  { k: 'tankShift', g: 'Water tanks', l: 'Fresh water tank: moved toward the rear from the sink end (negative = toward the cab; you can drag it)', d: 0, s: .5, a: -40, b: 50 },
  { k: 'tankLift', g: 'Water tanks', l: 'Fresh water tank: lifted off the floor (you can drag it)', d: 0, s: .25, a: 0, b: 40 },
  { k: 'tankBack', g: 'Water tanks', l: 'Fresh water tank: space between it and the wall (you can drag it)', d: 0, s: .25, a: 0, b: 24 },
  { k: 'jugOn', g: 'Take items out', l: 'Draw the drain jug (the sink drains into it; it stands on the fresh water tank under the sink)', d: true, t: 'c' },
  { k: 'jugH', g: 'Water tanks', l: 'Drain jug height (a 5 gallon water bottle is about 19 1/2 tall, with its neck)', d: 19.5, s: .25, a: 6, b: 30 },
  { k: 'jugD', g: 'Water tanks', l: 'Drain jug diameter (a 5 gallon water bottle is about 10 3/4 across)', d: 10.75, s: .25, a: 4, b: 18 },
  { k: 'jugGal', g: 'Water tanks', l: 'Drain jug: how much it holds (gallons; a 5 gallon water bottle holds 5)', d: 5, s: .5, a: 1, b: 15 },
  { k: 'hookOn', g: 'Take items out', l: 'Dish towel hook on the wall to the cab side of the nook, under the TV (the strip between the end of the nook and the sliding door opening)', d: true, t: 'c' },
  { k: 'hookTowel', g: 'Dish towel hook', l: 'Dish towel hook: how far the towel hangs below the hook (a dish towel folded over a hook hangs about 11 in)', d: 11, s: .5, a: 4, b: 30 },
  { k: 'hookOut', g: 'Dish towel hook', l: 'Dish towel hook: how far it sticks out from the wall', d: 2, s: .25, a: .5, b: 6 },
  { k: 'chairOn', g: 'Take items out', l: 'Lawn chairs folded and stored flat on the floor under the couch (they slide in from the rear doors). OFF: lawn chair storage is not a criterion of the plan any more (user, 2026-12-07); turn it on only to test something', d: false, t: 'c' },
  { k: 'chairN', g: 'Lawn chairs', l: 'Lawn chairs: how many (stacked flat)', d: 2, s: 1, a: 1, b: 6 },
  { k: 'chairLen', g: 'Lawn chairs', l: 'Lawn chair folded: length (a standard aluminum webbed chair folds to about 34.5 x 21.7 x 2.8; a camp quad chair in its bag is about 39 x 8 x 7)', d: 34.5, s: .25, a: 12, b: 60 },
  { k: 'chairWid', g: 'Lawn chairs', l: 'Lawn chair folded: width', d: 21.7, s: .25, a: 4, b: 40 },
  { k: 'chairThk', g: 'Lawn chairs', l: 'Lawn chair folded: thickness of each one', d: 2.8, s: .1, a: 1, b: 12 },
  { k: 'chairTurn', g: 'Lawn chairs', l: 'Lawn chairs: turn them so the long side runs across the van instead of along it', d: false, t: 'c' },
  { k: 'canOn', g: 'Take items out', l: 'Trash can on a pull-out in the cab-side column under the counter (replaces the two lower cab-side drawers and their shelves; turn it off to bring them back)', d: true, t: 'c' },
  { k: 'canGal', g: 'Trash can', l: 'Trash can: size in gallons (a tall kitchen can is 13)', d: 13, s: 1, a: 4, b: 30 },
  { k: 'canW', g: 'Trash can', l: 'Trash can: width along the wall (the column is 13 wide between the drawer slides and the pull-out tray is 1 in wider than the can, so 12 leaves 1/2 in each side)', d: 12, s: .25, a: 6, b: 20 },
  { k: 'canD', g: 'Trash can', l: 'Trash can: depth, out from the wall', d: 16, s: .25, a: 6, b: 24 },
  { k: 'canH', g: 'Trash can', l: 'Trash can: height with the lid shut', d: 24, s: .25, a: 8, b: 36 },
  { k: 'canBase', g: 'Trash can', l: 'Trash can: how high the bottom of the can is off the floor (the 3/4 in tray and 1/2 in slides are under it; 4 3/4 puts them about 1/8 in over the wheel well edge, 3 1/3 in tall at the back of the column)', d: 4.75, s: .25, a: 0, b: 16 },
  { k: 'canTravel', g: 'Trash can', l: 'Trash can pull-out: how far the slides carry it out (a 20 in slide goes about 19)', d: 19, s: .5, a: 4, b: 30 },
  { k: 'drainOn', g: 'Water tanks', l: 'Draw the relief valve drain line (over the top of the tank, down in front of the fresh tank, out through the floor)', d: true, t: 'c' },
  { k: 'drainX', g: 'Water tanks', l: 'Relief valve drain line: where it comes down (from the back)', d: 89, s: .5, a: 60, b: 125 },
  { k: 'drainDz', g: 'Water tanks', l: 'Relief valve drain line: the run over the tank moved up (+) or down (-) (you can drag it)', d: 0, s: .25, a: -12, b: 6 },
  { k: 'drainDia', g: 'Water tanks', l: 'Relief valve drain line: pipe size (at least the valve outlet, usually 3/4)', d: .75, s: .125, a: .375, b: 1.5 },
  { k: 'hotD', g: 'Water tanks', l: 'Hot water tank depth (out from the wall)', d: 14, s: .5, a: 6, b: 20 },
  { k: 'hotH', g: 'Water tanks', l: 'Hot water tank height', d: 13, s: .5, a: 8, b: 34 },
  { k: 'leanOn', g: 'Walls', l: 'The walls lean in toward the roof (checks use the measurements below)', d: true, t: 'c' },
  { k: 'leanZ1', g: 'Walls', l: 'Lean: lower measurement, height up from the floor', d: 47, s: .5, a: 20, b: 76 },
  { k: 'leanW1', g: 'Walls', l: 'Lean: inside width at that height', d: 67, s: .25, a: 50, b: 80 },
  { k: 'leanZ2', g: 'Walls', l: 'Lean: upper measurement, height up from the floor', d: 64, s: .5, a: 30, b: 80 },
  { k: 'leanW2', g: 'Walls', l: 'Lean: inside width at that height', d: 64, s: .25, a: 40, b: 80 },
  { k: 'roofWallH', g: 'Walls', l: 'Roof: height from the floor to the rib along the wall', d: 75.5, s: .25, a: 60, b: 90 },
  { k: 'roofMidH', g: 'Walls', l: 'Roof: height from the floor to the rib in the middle', d: 80, s: .25, a: 60, b: 95 },
  { k: 'wallOn', g: 'Walls', l: 'Cover the walls (3/8 in birch plywood on the furring)', d: true, t: 'c' },
  { k: 'wallSub', g: 'Walls', l: 'Take the covering thickness off the inside width (leave off if the width was measured to the covered wall)', d: false, t: 'c' },
  { k: 'wallT', g: 'Walls', l: 'Covering thickness (3/8 in plywood, you said; it was 1/8)', d: .375, s: .125, a: .125, b: .75 },
  { k: 'wallDens', g: 'Walls', l: 'Wood density (lb per cu ft; birch about 41, cedar about 23)', d: 41, s: 1, a: 15, b: 60 },
  { k: 'sheetW', g: 'Walls', l: 'Sheet width (runs floor to ceiling)', d: 48, s: 1, a: 12, b: 60 },
  { k: 'sheetH', g: 'Walls', l: 'Sheet height', d: 96, s: 1, a: 24, b: 120 },
  { k: 'wallP0', g: 'Walls', l: 'Passenger side covering: where its first sheet starts along the wall (user, 2026-12-29: 0, the back mark; there is a wall at the back of the van behind it, so it does not start at the rear-door edge, -6, like the driver side; the same as PASS_X0 in shelfdata.py)', d: 0, s: .5, a: -6, b: 6 },
  { k: 'bandH', g: 'Walls', l: 'Lower wall band behind the couch: its height (user, 2026-12-10: 29 1/2; the sheets above it start 1/8 in higher, and the nook is cut out of them from there; 0 for no band)', d: 29.5, s: .125, a: 0, b: 40 },
  { k: 'bandEnd', g: 'Walls', l: 'Lower wall band: where it ends along the wall (user, 2026-12-10: the sections meet behind the closet, at 88, 1 in inside its east face at 89, where the wall W1 stands; the driver side\'s other sheet joints are 42 and 136)', d: 88, s: .125, a: 42, b: 100 },
  { k: 'wallSpan', g: 'Walls', l: 'Most the covering may span between furring rails', d: 16, s: 1, a: 6, b: 32 },
  { k: 'ribList', g: 'Roof ribs', l: 'Rib positions along the roof: inches from the back edge (rear doors), separated by commas', d: '21.75, 37.875, 58.375, 97.375, 126.375', t: 'x' },
  { k: 'ribDepth', g: 'Roof ribs', l: 'Rib depth (how far the ribs hang below the steel roof)', d: 2, s: .25, a: .5, b: 6 },
  { k: 'ribW', g: 'Roof ribs', l: 'Rib width (the flange along the van)', d: 2.75, s: .125, a: .5, b: 8 },
  { k: 'ribRef', g: 'Roof ribs', l: 'The positions above are', d: 'back', t: 's', o: [['back', 'the edge of each rib nearest the back'], ['center', 'the middle of each rib'], ['front', 'the edge of each rib nearest the cab']] },
  { k: 'liningOn', g: 'Ceiling', l: 'Cover the ceiling (plywood, then slats)', d: true, t: 'c' },
  { k: 'ceilLen', g: 'Ceiling', l: 'Ceiling length being covered (rear doors to cab wall)', d: 160, s: 1, a: 40, b: 220 },
  { k: 'ceilW', g: 'Ceiling', l: 'Ceiling width being covered (the flat part, measured wall to wall; centered in the van)', d: 62, s: 1, a: 20, b: 90 },
  { k: 'plyT', g: 'Ceiling', l: 'Plywood thickness', d: .1875, s: .0625, a: .125, b: 1 },
  { k: 'slatW', g: 'Ceiling', l: 'Slat width', d: 3, s: .25, a: 1, b: 8 },
  { k: 'slatT', g: 'Ceiling', l: 'Slat thickness', d: .75, s: .125, a: .25, b: 3 },
  { k: 'slatDens', g: 'Ceiling', l: 'Slat wood density (lb per cu ft; western red cedar about 23, pine about 28)', d: 23, s: 1, a: 15, b: 60 },
  { k: 'slatGap', g: 'Ceiling', l: 'Gap between slats', d: 1, s: .25, a: 0, b: 6 },
  { k: 'slatAuto', g: 'Ceiling', l: 'Slats as long as the whole ceiling (no joints)', d: true, t: 'c', f: 'slatLen' },
  { k: 'slatLen', g: 'Ceiling', l: 'Slat length', d: 160, s: 1, a: 12, b: 220 },
  { k: 'lightSpots', g: 'Ceiling', l: 'Ceiling lights only at their places: over the shower, over the countertop and sink together, and two in the center row (untick for evenly spaced rows instead)', d: true, t: 'c' },
  { k: 'lightN', g: 'Ceiling', l: 'Round lights in the ceiling (count; with the box above ticked at most 4: the shower, the countertop and sink, then the two in the center row)', d: 4, s: 1, a: 0, b: 24 },
  { k: 'lightC1', g: 'Ceiling', l: 'First center-row ceiling light: along the ceiling from the rear-door edge, centered across the van (user: 36; it is moved to 2 in clear of a roof rib)', d: 36, s: .5, a: 6, b: 154 },
  { k: 'lightC2', g: 'Ceiling', l: 'Second center-row ceiling light: along the ceiling from the rear-door edge, centered across the van (user: around 100; it is moved to 2 in clear of a roof rib)', d: 100, s: .5, a: 6, b: 154 },
  { k: 'lightRows', g: 'Ceiling', l: 'Rows of lights along the ceiling', d: 2, s: 1, a: 1, b: 4 },
  { k: 'lightD', g: 'Ceiling', l: 'Light flange diameter (Acegoo 12 V slim puck: 2 3/4 in across, 1/2 in thick, clips into the plywood)', d: 2.75, s: .25, a: 1, b: 8 },
  { k: 'lightHole', g: 'Ceiling', l: 'Light cutout hole in the plywood (the puck needs 2 1/4 in; two spring clips hold it in thin plywood only, not through a slat)', d: 2.25, s: .125, a: .5, b: 8 },
  { k: 'lightGap', g: 'Ceiling', l: 'Slat cut away at each light: length along the slat (the flange 2 3/4 in plus 1/8 in each side)', d: 3, s: .25, a: 0, b: 12 },
  { k: 'blkOn', g: 'Ceiling', l: 'Ceiling furring strips CB1 to CB6: six strips running the whole length of the ceiling, screwed to the bottoms of the steel ribs, under the plywood (untick to leave them out)', d: true, t: 'c' },
  { k: 'blkW', g: 'Ceiling', l: 'Ceiling furring strips: width (user: 2 1/2)', d: 2.5, s: .125, a: .75, b: 6 },
  { k: 'blkT', g: 'Ceiling', l: 'Ceiling furring strips: thickness (user: 1/2 in). They go under the ribs, so the finished ceiling is this much lower', d: .5, s: .0625, a: .25, b: 1.5 },
  { k: 'blkYs', g: 'Ceiling', l: 'Ceiling furring strips: where they run, across from the driver wall (the six centers, in the order CB1, CB4, CB5, CB6, CB3, CB2)', d: '4.25, 14, 24.25, 43.6, 51, 63.75', t: 'x' },
  { k: 'blkJoints', g: 'Ceiling', l: 'Ceiling furring strips: the joints along the van, each on the middle of a rib (from the rear doors); a 96 in stick is the longest piece', d: '23.125, 98.75', t: 'x' },
  { k: 'fanX', g: 'Ceiling', l: 'Roof fan cutout: along the van (from the back)', d: 13.25, s: .5, a: 0, b: 220 },
  { k: 'fanY', g: 'Ceiling', l: 'Fan cutout: across (from the driver wall; 34 is the middle of the van, over the aisle)', d: 34, s: .5, a: 0, b: 90 },
  { k: 'fanUnit', g: 'Ceiling', l: 'Roof fan unit on the roof: square footprint (2012 F36AR exhaust fan: 17.7 x 17.7 x 6.4 tall)', d: 17.75, s: .25, a: 6, b: 40 },
  { k: 'fanW', g: 'Ceiling', l: 'Roof fan cutout: square size', d: 14, s: .25, a: 4, b: 30 },
  { k: 'acX', g: 'Ceiling', l: 'Air conditioning cutout: along the van (from the back)', d: 49.5, s: .5, a: 0, b: 220 },
  { k: 'acY', g: 'Ceiling', l: 'Air conditioning cutout: across (from the driver wall)', d: 34, s: .5, a: 0, b: 90 },
  { k: 'acUnit', g: 'Ceiling', l: 'Air conditioner unit on the roof: square footprint (OutEquip 12 V cooling-only: 28.3 x 28.3 x 6.3 tall, 45 lb on the listing)', d: 28.25, s: .25, a: 10, b: 50 },
  { k: 'acW', g: 'Ceiling', l: 'Air conditioning cutout: square size', d: 14.25, s: .25, a: 4, b: 30 },
  { k: 'battAh', g: 'Power', l: 'Battery capacity (Ah at 12 V)', d: 280, s: 10, a: 50, b: 800 },
  { k: 'acTurboA', g: 'Power', l: 'Air conditioner current in turbo (A at 12 V; the listing says up to 58)', d: 58, s: 1, a: 5, b: 120 },
  { k: 'acEcoA', g: 'Power', l: 'Air conditioner current in eco or sleep (A at 12 V; the listing says 21 and up, reviews 16 to 29)', d: 21, s: 1, a: 2, b: 80 },
  { k: 'acEcoH', g: 'Power', l: 'Hours a day the air conditioner runs in eco', d: 8, s: .5, a: 0, b: 24 },
  { k: 'fanLowW', g: 'Power', l: 'Roof fan power on low (W, 12 V DC)', d: 3, s: 1, a: 0, b: 100 },
  { k: 'fanHighW', g: 'Power', l: 'Roof fan power on high (W, 12 V DC)', d: 32, s: 1, a: 0, b: 200 },
  { k: 'fanHighH', g: 'Power', l: 'Hours a day the fan runs on high (the rest of the day is low)', d: 1, s: .5, a: 0, b: 24 },
  { k: 'heaterW', g: 'Power', l: 'Hot water heater power (W, 120 V): the KENUOS SY-15 is 1500 W, 12.5 A', d: 1500, s: 40, a: 200, b: 3000 }
];
// the drawers and shelves under the counter, the jar shelf and the microwave shelf: how far each is moved from its planned spot (you can drag them; double-click one to put it back)
[['TB', 'Top drawer, back side', 1], ['TC', 'Top drawer, cab side', 1], ['C1', 'Cab-side column: upper (or only) drawer', 1], ['C2', 'Cab-side column: lower drawer', 1], ['B1', 'Back-side column: upper (or only) drawer', 1], ['B2', 'Back-side column: middle drawer', 1], ['B3', 'Back-side column: bottom drawer', 1],
  ['SC', 'Shelf under the cab-side drawers', 0], ['SB', 'Shelf under the back-side drawers', 0], ['SC2', 'Board between the two cab-side lower drawers', 0], ['SB1', 'Board between the upper and middle back-side drawers', 0], ['SB2', 'Board between the middle and bottom back-side drawers', 0],
  ['Nook', 'Jar shelf in the nook (with its upper row of jars)', 0], ['Micro', 'Microwave and its shelf', 0], ['Jug', 'Drain jug (the 5 gallon bottle under the sink)', 0], ['Can', 'Trash can on its pull-out', 0], ['Hook', 'Dish towel hook', 0], ['Chairs', 'Lawn chairs under the couch', 0]].forEach(([k, nm, along]) => {
  PD.push({ k: 'dx' + k, g: 'Drawers and shelves', l: nm + ': moved along the wall (+ toward the cab, - toward the rear)', d: 0, s: .25, a: -60, b: 60 });
  PD.push({ k: 'dz' + k, g: 'Drawers and shelves', l: nm + ': moved up (+) or down (-)', d: 0, s: .25, a: -40, b: 40 });
});
PD.push({ k: 'dyChairs', g: 'Drawers and shelves', l: 'Lawn chairs under the couch: moved out from the driver wall (+) or toward it (-); 1 1/2 clears the wall posts of the couch frame', d: 1.5, s: .25, a: -30, b: 30 });
PD.push({ k: 'dyCan', g: 'Drawers and shelves', l: 'Trash can on its pull-out: moved out from the wall (+) or toward it (-)', d: 0, s: .25, a: -12, b: 12 });
PD.push({ k: 'dyJug', g: 'Drawers and shelves', l: 'Drain jug (the 5 gallon bottle under the sink): moved out from the wall (+) or toward it (-)', d: 0, s: .25, a: -12, b: 12 });
const DEF = {}; PD.forEach(p => DEF[p.k] = p.d);
let P = Object.assign({}, DEF);

/* ================= helpers ================= */
const $ = s => document.querySelector(s);
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const f1 = n => String(Math.round(n * 10) / 10);
function fmt(n) {
  const neg = n < 0; n = Math.abs(n);
  let w = Math.floor(n + 1e-9), fr = Math.round((n - w) * 16);
  if (fr === 16) { w++; fr = 0; }
  if (!w && !fr) return '0';
  const F = ['', '1/16', '1/8', '3/16', '1/4', '5/16', '3/8', '7/16', '1/2', '9/16', '5/8', '11/16', '3/4', '13/16', '7/8', '15/16'][fr];
  const s = fr ? (w ? w + ' ' + F : F) : String(w);
  return (neg ? '-' : '') + s;
}
const slatWood = P => P.slatDens <= 25 ? 'cedar' : P.slatDens <= 32 ? 'pine' : 'hardwood';
const COL = { P: '#534AB7', G: '#444441', K: '#993556', T: '#0F6E56', C: '#993C1D', B: '#8A5A00', W2: '#8A6B4D', BL: '#185FA5' };
const HALO = 'paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-opacity:.85';
function T(x, y, s, o) {
  o = o || {};
  const size = o.size || 12, fill = o.fill || '#2C2C2A', anchor = o.anchor || 'middle', w = o.w || 400, halo = o.halo !== false;
  return `<text x="${f1(x)}" y="${f1(y)}" text-anchor="${anchor}"${o.op != null && o.op < 1 ? ` opacity="${f1(o.op)}"` : ''} style="font-size:${size}px;font-weight:${w};fill:${fill};${halo ? HALO : ''}">${s}</text>`;
}
// The jar nook: it ends at 90 on the cab side and its length comes off the rear end; how many jars fit in a row
const NOOK_END = 90;                                  // the jar nook ends at 90 on the cab side (user, 2027-01-01; it was 93 1/4); JNK_X1 in shelfdata.py
const NK = P => [NOOK_END - P.nookLen, NOOK_END];
const NZ = P => [P.counterH + P.nookRise, P.counterH + P.nookRise + P.nookH];      // the jar nook's floor and top, up from the floor: 40 and 55
const TVZ = P => P.counterH + 17;                   // the TV's bottom: level with the nook's top (55; it was 54); TV_Z0 in shelfdata.py
const JN = P => Math.max(0, Math.floor((P.nookLen - 1) / P.jarW + 1e-9));
// An item label: the name and its size written on the drawing, or (the Number the items box) a small numbered badge with the name and size listed under the drawing.
// The badge carries a token that render() replaces with the final number, once it knows which labels are really in the picture and where they sit.
const KEYS = [];
function LBL(x, y, name, dims, o) {
  o = o || {};
  if (o.op != null && o.op <= .02) return '';
  const fill = o.fill || '#2C2C2A';
  if (!P.numLbl) {
    const to = Object.assign({}, o); delete to.dy;
    if (o.dimsOnly) return T(x, y, dims, to);
    let g = T(x, y, name, to);
    if (dims) g += T(x, y + (o.dy == null ? 14 : o.dy), dims, Object.assign({}, to, { size: o.size2 || Math.max(9, (o.size || 12) - 1.5) }));
    return g;
  }
  const i = KEYS.length; KEYS.push({ x, y, name, dims: [dims, o.keyMore].filter(Boolean).join(', '), fill });
  const op = o.op != null && o.op < 1 ? ` opacity="${f1(o.op)}"` : '';
  return `<g class="nb"${op}><rect x="${f1(x - 15.5)}" y="${f1(y - 8.5)}" width="31" height="17" rx="8.5" fill="#fff" fill-opacity=".94" stroke="${fill}" stroke-width="1.7"/><text x="${f1(x)}" y="${f1(y + 3.5)}" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:${fill}">\u0001${i}\u0001</text></g>`;
}
// small notes that only belong on a drawing with the names written on it
const NOTE = (x, y, s, o) => P.numLbl ? '' : T(x, y, s, o);
// the numbers, in the order the items sit across the drawing; returns the body with the tokens replaced and the key rows
function numberLabels(body, pfx) {
  // every reference is a prefix and a number (user: 'give them all different reference points, so if i say 30 you know which one exactly'): the prefix says which drawing, so DR31, PS31 and CK31 are three different things
  pfx = pfx || '';
  const seen = [...new Set([...body.matchAll(/\u0001(\d+)\u0001/g)].map(m => +m[1]))];
  const ord = seen.sort((a, b) => KEYS[a].x - KEYS[b].x || KEYS[a].y - KEYS[b].y);
  const num = {}; ord.forEach((k, n) => { num[k] = pfx + (n + 1); });
  return { body: body.replace(/\u0001(\d+)\u0001/g, (m, k) => num[k]), rows: ord.map(k => Object.assign({ n: num[k] }, KEYS[k])) };
}
function R(x, y, w, h, o) {
  o = o || {};
  return `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(0, w))}" height="${f1(Math.max(0, h))}" rx="${o.rx || 0}" fill="${o.fill || 'none'}" fill-opacity="${o.fo == null ? 1 : o.fo}" stroke="${o.stroke || 'none'}" stroke-width="${o.sw || 1.5}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}${o.so != null ? ` stroke-opacity="${o.so}"` : ''}${o.op != null && o.op < 1 ? ` opacity="${o.op}"` : ''}/>`;
}
function Ln(x1, y1, x2, y2, o) {
  o = o || {};
  return `<line x1="${f1(x1)}" y1="${f1(y1)}" x2="${f1(x2)}" y2="${f1(y2)}" stroke="${o.stroke || '#444441'}" stroke-width="${o.sw || 1.5}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}${o.so != null ? ` stroke-opacity="${o.so}"` : ''}${o.cap ? ` stroke-linecap="${o.cap}"` : ''}${o.mk ? ' marker-start="url(#arq)" marker-end="url(#arq)"' : ''}/>`;
}
function Poly(pts, o) {
  o = o || {};
  return `<polygon points="${pts.map(p => f1(p[0]) + ',' + f1(p[1])).join(' ')}" fill="${o.fill || 'none'}" fill-opacity="${o.fo == null ? 1 : o.fo}" stroke="${o.stroke || 'none'}" stroke-width="${o.sw || 1.5}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}${o.join ? ` stroke-linejoin="${o.join}"` : ''}/>`;
}
// clickable group: ids is a comma list of things to toggle. The invisible rect (hit) keeps the whole closed area clickable.
function MV(ids, inner, hit) {
  return `<g class="mv" data-act="${ids}"><title>Click to open or close</title>${hit || ''}${inner}</g>`;
}
const HITR = (x, y, w, h) => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(0, w))}" height="${f1(Math.max(0, h))}" fill="#000" fill-opacity="0"/>`;

/* ================= layout (everything derived from the sizes) ================= */

/* ================= things you can drag, and the overlap finder ================= */
// named groups in a drawing, so the page can hide an item: everything drawn between GB and GE carries data-grp (and so does the item's drag handle)
const GB = (id, label) => `<g class="hg" data-grp="${id}" data-label="${label}">`;
const GE = () => '</g>';
// items that were taken out (their tick box in Sizes is off): cut their groups and drag handles out of a finished drawing
const REMOVED = () => [['showerOn', 'shower'], ['microOn', 'Micro'], ['tvOn', 'tv'], ['towelOn', 'towels'], ['fridgeOn', 'fridge'], ['drawersOn', 'drawers'], ['battOn', 'batt'], ['closetOn', 'closet'], ['wallsOn', 'fwalls'], ['linerOn', 'liner'], ['toiletOn', 'toilet'], ['snItemsOn', 'snitems'], ['gearOn', 'gear'], ['gcabOn', 'gcab'], ['winOn', 'win']].filter(r => !P[r[0]]).map(r => r[1]);
function stripGroups(html, ids) {
  ids.forEach(id => {
    const open = `<g class="hg" data-grp="${id}"`;
    let i;
    while ((i = html.indexOf(open)) >= 0) {
      const re = /<g[\s>]|<\/g>/g; re.lastIndex = i; let depth = 0, m, end = -1;
      while ((m = re.exec(html))) { depth += m[0] === '</g>' ? -1 : 1; if (depth === 0) { end = re.lastIndex; break; } }
      if (end < 0) break;
      html = html.slice(0, i) + html.slice(end);
    }
    html = html.replace(new RegExp(`<rect class="drg"[^>]*data-grp="${id}"[^>]*>[^<]*<title>[^<]*</title></rect>`, 'g'), '');
  });
  return html;
}
// a see-through rectangle over an item that can be dragged.
// ax = [size changed by sideways drags, inches per drawing unit, size changed by up and down drags, inches per drawing unit]; a size name may be '' for none, and the inches
// are negative where the drawing runs the other way. on = a tick box size that the first drag switches on.
function HIT(id, x, y, w, h, ax, bad, label, on, grp) {
  const k = v => +(+v || 0).toFixed(5);
  return `<rect class="drg" data-drag="${id}" data-grp="${grp || id}" data-px="${ax[0]}" data-kx="${k(ax[1])}" data-py="${ax[2]}" data-ky="${k(ax[3])}" data-on="${on || ''}" x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(2, w))}" height="${f1(Math.max(2, h))}" rx="3" fill="#534AB7" fill-opacity="${bad ? .12 : .02}" stroke="${bad ? '#C0392B' : '#534AB7'}" stroke-width="${bad ? 2.6 : 1}" stroke-dasharray="${bad ? '5 2' : '2 3'}" stroke-opacity="${bad ? 1 : .6}"><title>${label}${bad ? ' (overlaps something: see the red message above the drawing)' : ' (drag to move it, double-click to put it back)'}</title></rect>`;
}
// every drawer and shelf board under the counter as a box: kind, id (the sizes that move it are dx<id> along the wall and dz<id> up), n = its name,
// x0/x1 along the wall and z0/z1 up (the planned spot plus how far it was dragged, both ways), y0/y1 out from the wall. The planned spots fill the space between the shelves, the
// top drawers and the tanks, as before; dragging only adds to them.
function cabinetParts(L) {
  const P = L.P, ch = P.counterH, d0 = L.cabS + 1.25, dm = L.cabS + 14.75, sx0 = L.cabS + (P.wallsOn ? P.fwT : 0), z0 = ch - 6.75, z1 = ch - 2.75, tl = z0 - .25, can = !!P.canOn, bs = (can ? L.backShelf : L.cabShelf) + 1, tot = tl - bs, parts = [];
  const add = (kind, id, n, x0, x1, b0, b1) => {
    const dx = P['dx' + id] || 0, dz = P['dz' + id] || 0;
    parts.push({ kind, id, n, x0: x0 + dx, x1: x1 + dx, z0: b0 + dz, z1: b1 + dz, y0: 0, y1: 20, dxk: 'dx' + id, dzk: 'dz' + id });
  };
  L.cabTot = tot; L.wellShelf = tot >= 11 || can ? L.backShelf : L.cabShelf;
  if (!P.drawersOn) return parts;   // taken out: no drawers, boards or rail (the divider the trash can needs stays in the solids)
  add('drawer', 'TB', 'the top drawer on the back side', d0, dm - .5, z0, z1);
  add('drawer', 'TC', 'the top drawer on the cab side', dm + 1, dm + 14, z0, z1);
  if (tot >= 3) {
    const ws = L.wellShelf;
    if (!can) add('shelf', 'SC', 'the shelf under the cab-side drawers', dm, L.angS - .75, L.cabShelf, L.cabShelf + .75);   // with the trash can the cab-side column has no lower drawers or shelves
    add('shelf', 'SB', 'the shelf under the back-side drawers', sx0, dm, ws, ws + .75);
    if (tot >= 11) {
      const bt = tl - 6, bb = ws + 1, many = bt - bb >= 14.5, rh2 = (bt - bb - 1) / 2;
      if (!can) {
        add('shelf', 'SC2', 'the board between the two cab-side lower drawers', dm, L.angS - .75, tl - 6, tl - 5.25);
        add('drawer', 'C1', 'the upper cab-side drawer', dm + 1, dm + 14, tl - 5, tl);
        add('drawer', 'C2', 'the lower cab-side drawer', dm + 1, dm + 14, tl - 11, tl - 6);
      }
      if (many) {
        add('shelf', 'SB1', 'the board between the upper and middle back-side drawers', sx0, dm, bt, bt + .75);
        add('shelf', 'SB2', 'the board between the middle and bottom back-side drawers', sx0, dm, bb + rh2, bb + rh2 + .75);
        add('drawer', 'B1', 'the upper back-side drawer', d0, dm - .5, tl - 5, tl);
        add('drawer', 'B2', 'the middle back-side drawer', d0, dm - .5, bb + rh2 + 1, bt);
        add('drawer', 'B3', 'the bottom back-side drawer', d0, dm - .5, bb, bb + rh2);
      } else add('drawer', 'B1', 'the back-side drawer', d0, dm - .5, bb, tl);
    } else {
      add('drawer', 'B1', 'the back-side drawer', d0, dm - .5, bs, tl);
      if (!can) add('drawer', 'C1', 'the cab-side drawer', dm + 1, dm + 14, bs, tl);
    }
  }
  return parts;
}
// solid things on the passenger side (x along the van from the back, y out from the passenger wall, z up) and the roof units; reports what overlaps.
// Movable things (the tanks, drawers, shelves, jar shelf, microwave) are checked against each other and against the fixed ones; a fixed thing with vs only counts for those kinds.
function collisions(L) {
  const P = L.P, list = [], ids = new Set(), ch = P.counterH, dm = L.cabS + 14.75, ft = 8.25 + P.fridgeH;
  const bx = (id, n, x0, x1, y0, y1, z0, z1, o) => Object.assign({ id, n, x0, x1, y0, y1, z0, z1, kind: '' }, o);
  const hot = bx('hot', 'the hot water tank', L.hotX[0], L.hotX[1], P.hotBack, P.hotBack + P.hotD, P.hotShelf, P.hotShelf + P.hotH, { kind: 'tank' });
  const fresh = bx('fresh', 'the fresh water tank', L.tankX[0], L.tankX[1], P.tankBack, P.tankBack + P.tankD, P.tankLift, P.tankLift + P.tankH, { kind: 'tank' });
  const mov = [hot, fresh];
  L.parts.forEach(p => mov.push(bx(p.id, p.n, p.x0, p.x1, p.y0, p.y1, p.z0, p.z1, { kind: p.kind })));
  const [nx0, nx1] = NK(P);
  if (P.nookOn) mov.push(bx('Nook', 'the jar shelf in the nook with its upper row of jars', L.nookX[0], L.nookX[1], 0, 4.5, L.nookZ, L.nookZ + .75 + 7, { kind: 'jars' }));
  if (P.microOn) mov.push(bx('Micro', 'the microwave and its shelf', L.microX[0], L.microX[1], 0, P.microIn + 12, L.microZ[0] - .75, L.microZ[1], { kind: 'micro' }));
  // the drain jug (a bottle) is checked by its square outline; it stands on the fresh water tank
  // the trash can with its tray and slides (a 3/4 in tray and 1/2 in slide under the can), closed in its place under the counter
  if (L.hook) mov.push(bx('Hook', 'the dish towel hook with its towel', L.hook.x0, L.hook.x1, L.hook.y0, L.hook.y1, L.hook.z0, L.hook.z1, { kind: 'hook' }));
  if (L.chairs) mov.push(bx('Chairs', 'the stack of lawn chairs', L.chairs.x0, L.chairs.x1, L.chairs.y0, L.chairs.y1, L.chairs.z0, L.chairs.z1, { kind: 'chair' }));
  if (L.can) {
    const c = L.can;
    mov.push(bx('Can', 'the trash can', c.x0, c.x1, c.y0, c.y1, c.z0, c.z1, { kind: 'can' }));
    mov.push(bx('Can', 'the pull-out tray under the trash can', c.tx0, c.tx1, c.ty0, c.ty1, c.z0 - 1.25, c.z0, { kind: 'can' }));
  }
  if (L.jug) mov.push(bx('Jug', 'the drain jug', L.jug.x0, L.jug.x1, L.jug.y0, L.jug.y1, L.jug.z0, L.jug.z1, { kind: 'jug' }));
  // the wheel well is a trapezoid: 2 in high at 42, 7.5 from 51.25 to 66.75, 2 in high at 76
  const wellH = x => x < 42 || x > 76 ? 0 : x < 51.25 ? 2 + (x - 42) * 5.5 / 9.25 : x <= 66.75 ? 7.5 : 7.5 - (x - 66.75) * 5.5 / 9.25;
  if (P.hotShelf > .5) mov.push(bx('hot', 'the hot water tank shelf', L.hotX[0] - 1, L.hotX[1] + 1, P.hotBack, P.hotBack + P.hotD, P.hotShelf - .75, P.hotShelf, { kind: 'hotboard', vs: ['drawer', 'tank', 'can', 'jug'] }));
  const fix = [
    bx('', 'the wheel well', 42, 76, 0, 7, 0, 7.5, { prof: wellH }), P.fridgeOn && bx('', 'the fridge', L.fr[0], L.fr[1], 2, 2 + P.fridgeD, 8.25, ft), bx('', 'the cab wall', P.cab, P.cab + 60, 0, 40, 0, 120),
    ...L.walls.filter(w => w.side === 'p').map(w => bx('', w.n, w.x0, w.x1, 0, w.d, 0, L.ceilF)),
    bx('', 'the floor', -10, P.cab + 10, -5, 45, -40, 0), bx('', 'the ceiling', -10, P.cab + 10, -5, 45, L.ceilF, L.ceilF + 40),
    bx('', 'the counter and its rail', L.cabS, L.angS - .75, 0, P.cabD, ch - 2.25, ch), bx('', 'the countertop', L.angS - .75, L.sinkE, 0, P.cabD, ch - 1.2, ch),
    bx('', 'the sink under the counter', L.sinkS, L.sinkE, 0, P.sinkD, ch - P.sinkBowlD, ch - 1.2),
    P.nookOn && JN(P) > 0 && bx('', 'the lower row of jars', nx0 + .75, nx0 + .75 + JN(P) * P.jarW, 0, 4.5, NZ(P)[0], NZ(P)[0] + 7), bx('', 'the top of the nook', nx0, nx1, 0, 4.5, NZ(P)[1], NZ(P)[1] + 40),
    P.tvOn && bx('', 'the TV', 76.5, 103.5, 0, 4.5, TVZ(P), TVZ(P) + 15.4),
    // the paper towel roll sits in a recess in the angled front, 6 in deep from the door face (a tank may touch its bottom, not reach into it)
    P.towelOn && bx('', 'the paper towel recess', L.sinkS - 11.5, L.sinkS - .5, Math.max(0, Math.min(L.angS < L.sinkS ? Math.max(P.sinkD, P.cabD - L.slope * (L.sinkS - L.angS)) : P.sinkD, P.cabD) - 6.75), P.cabD, 29.75, 35.25, { vs: ['tank'] }),
    // the sink cabinet door (3/4 in, at the sink end depth) and the wall: the drain jug has to stay between them
    bx('', 'the sink cabinet door', L.sinkS, L.sinkE, P.sinkD - .75, P.sinkD, 0, ch, { vs: ['jug'] }), bx('', 'the van wall', -30, P.cab + 10, -5, 0, 0, ch, { vs: ['jug', 'can'] }),
    // the divider between the two drawer columns (only drawers count: the shelves meet it by design)
    bx('', 'the divider between the two columns', dm, dm + .5, 0, 20, L.cabTot >= 3 ? L.wellShelf + .75 : ch - 7.25, ch - 2.5, { vs: ['drawer'] }),
    // under the couch: the driver wheel well, the battery, the underside of the deck, the closet and the rear doors; the lawn chairs have to stay between them (y is out from the passenger wall: the driver side is at y = vanW)
    bx('', 'the driver side wheel well', 42, 76, P.vanW - 7, P.vanW, 0, 7.5, { prof: wellH, vs: ['chair'] }), P.battOn && bx('', 'the battery', L.batt[0], L.batt[1], P.vanW - 17, P.vanW - 7, 0, 9.5, { vs: ['chair'] }),
    bx('', 'the underside of the couch deck', P.bedX0, P.bedX1, P.vanW - P.bedD, P.vanW + 5, P.platform - .75, P.platform + 40, { vs: ['chair'] }), P.closetOn && bx('', 'the closet', L.c0, L.c1, P.vanW - P.closetD, P.vanW + 5, 0, 80, { vs: ['chair'] }),
    bx('', 'the rear doors', -30, -6, -5, P.vanW + 5, 0, 90, { vs: ['chair'] }), bx('', 'the driver side wall', -30, P.cab, P.vanW, P.vanW + 5, 0, 90, { vs: ['chair'] }), bx('', 'the floor', -30, P.cab + 10, -5, P.vanW + 5, -40, 0, { vs: ['chair'] }),
    // the trash can has the divider (down to the floor for it) beside it and the cabinet door in front of it
    P.canOn && bx('', 'the divider between the two columns', dm, dm + .5, 0, 20, 0, ch - 2.5, { vs: ['can', 'tank', 'hotboard'] }), bx('', 'the cabinet door', L.cabS, L.angS - .75, P.cabD - .75, P.cabD, 0, ch - 2.5, { vs: ['can'] })
  ].filter(Boolean);
  const ov = (a0, a1, b0, b1) => Math.min(a1, b1) - Math.max(a0, b0), seen = new Set(), cp = n => n[0].toUpperCase() + n.slice(1);
  const test = (a, b) => {
    if ((b.vs && !b.vs.includes(a.kind)) || (a.vs && !a.vs.includes(b.kind)) || (a.id && a.id === b.id)) return;
    let bz1 = b.z1;
    if (b.prof) { const lo = Math.max(a.x0, b.x0), hi = Math.min(a.x1, b.x1); bz1 = Math.max(b.prof(lo), b.prof(hi), lo <= 51.25 && hi >= 51.25 ? 7.5 : 0, lo <= 66.75 && hi >= 66.75 ? 7.5 : 0); }
    const ox = ov(a.x0, a.x1, b.x0, b.x1), oy = ov(a.y0, a.y1, b.y0, b.y1), oz = ov(a.z0, a.z1, b.z0, bz1);
    if (ox > .06 && oy > .06 && oz > .06) {
      const key = a.id + '|' + b.n + '|' + b.id; if (seen.has(key)) return; seen.add(key); ids.add(a.id); if (b.id) ids.add(b.id);
      list.push({ ids: [a.id, b.id], msg: `${cp(a.n)} overlaps ${b.n} (${fmt(ox)} in along the wall, ${fmt(oy)} in out from it, ${fmt(oz)} in up).` });
    }
  };
  mov.forEach((a, i) => { for (let j = i + 1; j < mov.length; j++) test(a, mov[j]); fix.forEach(b => test(a, b)); });
  // drawers and boards must stay inside the flat part of the cabinet, the jar shelf inside the nook, the microwave shelf over the fridge
  const outOf = (id, n, x0, x1, lo, hi, what) => { const out = Math.max(lo - x0, x1 - hi); if (out > .06) { ids.add(id); list.push({ ids: [id], msg: `${cp(n)} sticks out ${fmt(out)} in past ${what} (${fmt(lo)} to ${fmt(hi)} in).` }); } };
  L.parts.forEach(p => outOf(p.id, p.n, p.x0, p.x1, p.kind === 'drawer' ? L.cabS + .75 : L.cabS, L.angS - .75, 'the flat part of the cabinet'));
  if (P.nookOn) outOf('Nook', 'the jar shelf in the nook', L.nookX[0], L.nookX[1], nx0, nx1, 'the nook');
  if (P.microOn && P.fridgeOn) outOf('Micro', 'the microwave and its shelf', L.microX[0], L.microX[1], L.fr[0], L.fr[1], 'the top of the fridge');
  if (L.hook) outOf('Hook', 'the dish towel hook with its towel', L.hook.x0, L.hook.x1, 0, P.doorX, 'the wall before the sliding door opening');
  if (L.chairs) {
    const c = L.chairs, over = c.d1 - P.bedD;
    if (over > .06 && c.x1 > P.bedX0 && c.x0 < P.bedX1) { ids.add('Chairs'); list.push({ ids: ['Chairs'], msg: `The stack of lawn chairs sticks out ${fmt(over)} in past the front of the couch deck (${fmt(P.bedD)} in out from the driver wall) into the aisle.` }); }
  }
  if (L.can) outOf('Can', 'the pull-out tray under the trash can', L.can.tx0, L.can.tx1, L.cabS, L.angS - .75, 'the flat part of the cabinet');
  if (L.jug) {
    // under the sink, and standing on the top of the fresh water tank (its footprint is the tank's: along the wall and out from it)
    outOf('Jug', 'the drain jug', L.jug.x0, L.jug.x1, L.sinkS, L.sinkE - .75, 'the sink cabinet, under the sink');
    outOf('Jug', 'the drain jug', L.jug.x0, L.jug.x1, L.tankX[0], L.tankX[1], 'the top of the fresh water tank');
    const outY = Math.max(P.tankBack - L.jug.y0, L.jug.y1 - (P.tankBack + P.tankD));
    if (outY > .06) { ids.add('Jug'); list.push({ ids: ['Jug'], msg: `The drain jug sticks out ${fmt(outY)} in past the ${P.tankBack - L.jug.y0 > L.jug.y1 - (P.tankBack + P.tankD) ? 'back' : 'front'} of the top of the fresh water tank (${fmt(P.tankBack)} to ${fmt(P.tankBack + P.tankD)} in out from the wall).` }); }
  }
  // the open floor beside the sink cabinet end is the entry: nothing may stand past the cabinet end panel
  [hot, fresh].forEach(a => { const past = a.x1 - (L.sinkE - .75); if (past > .06 && a.z0 < ch) { ids.add(a.id); list.push({ ids: [a.id], msg: `${cp(a.n)} sticks out ${fmt(past)} in past the end of the sink cabinet (${fmt(L.sinkE - .75)} in) into the entry by the sliding door.` }); } });
  // roof units: the fan and air conditioner bases must not overlap on the roof
  const f = L.fan, a = L.ac, ox = ov(f.x - f.u / 2, f.x + f.u / 2, a.x - a.u / 2, a.x + a.u / 2), oy = ov(f.y - f.u / 2, f.y + f.u / 2, a.y - a.u / 2, a.y + a.u / 2);
  if (ox > .06 && oy > .06) { ids.add('fan'); ids.add('ac'); list.push({ ids: ['fan', 'ac'], msg: `The fan unit and the air conditioner unit overlap on the roof (${fmt(ox)} x ${fmt(oy)} in).` }); }
  return { list, ids };
}

function layout(P0) {
  // the wall covering takes its thickness off each side of the inside width, only if the 'take it off' box is on
  const P = Object.assign({}, P0, { vanW: P0.vanW - (P0.wallOn && P0.wallSub ? 2 * P0.wallT : 0), bedX1: P0.bedX0 + P0.bedLen });
  const L = { P };
  L.snx = [P.snookX0, P.snookX0 + P.snookLen];      // the shower nook: 8 7/8 to 24 1/2 (user, 2026-12-29), not centered on the pan; the same as SN_X0, SN_X1 in shelfdata.py
  L.c0 = P.bedX1; L.c1 = P.bedX1 + P.closetW;
  L.bA = [L.c1, L.c1 + P.benchLen]; L.bB = [P.cab - P.benchLen, P.cab];
  // the closet: the clothes hang from the rod (the garment's shoulder is hangDrop below it), the longest one ends cloClear above the drawers, and the drawers fill the space under it
  L.hangBot = P.rodHi - P.hangDrop - P.cloLen; L.drawTop = Math.max(3, L.hangBot - P.cloClear); L.split = L.drawTop + .15;
  { const n = Math.max(1, Math.round(P.cloDrawN)), gap = .125, h = (L.drawTop - 1 - (n - 1) * gap) / n; L.cloDr = []; for (let i = 0; i < n; i++) L.cloDr.push({ z0: 1 + i * (h + gap), z1: 1 + i * (h + gap) + h }); L.cloDrH = h; L.cloDrW = P.closetW - 1.5 - 1; L.cloPull = Math.max(0, P.cloDrawD - 1); }
  // the toilet: sideways at the cab end of the wet bath, its back 2 in short of the cab-end wall W5 (it was a half inch short of the curtain; the toilet did not move), centered across the stall (y = out from the passenger wall)
  { const x1 = P.panW - P.curIn - .5, y0 = (P.panD - P.toiletW) / 2; L.toilet = P.toiletOn ? { x0: x1 - P.toiletD, x1, y0, y1: y0 + P.toiletW, z1: P.toiletH } : null; }
  // the shower nook contents: a towel bar bay at the rear end, then a shelf board with the bottles on it and the toilet paper rolls under it
  {
    const nk0 = L.snx[0], nkx = L.snx[1], bot = P.snookTop - P.snookH, top = P.snookTop, lip = P.snookLip;
    const sn = { x0: nk0, x1: nkx, z0: bot, z1: top, bay: nk0 + (P.tbarOn ? P.tbarBay : 0), shelfTop: Math.min(top - 1, P.snShelf), barOn: !!P.tbarOn };      // no towel bar: no bay for the hand towel either, the shelf and the bottles start at the rear end
    sn.bar = { x0: nk0 + .5, x1: Math.max(nk0 + .5, sn.bay - .5), z: top - P.tbarDrop };
    sn.cord = P.snCord > 0 ? { x0: nk0 + .6, x1: nkx - .6, z: Math.min(top - .75, sn.shelfTop + P.snCord) } : null;   // a bungee cord stretched across the front of the nook between two screw eyes
    sn.rolls = [[nkx - 4.75, nkx - .25], [nkx - 9.5, nkx - 5]].map(r => ({ x0: r[0], x1: r[1], z0: bot, z1: bot + 4.5 }));
    let bx0 = sn.bay + .5; sn.bottles = [[2.6, 8.5], [3, 9], [2.6, 7.5]].map(b => { const o = { x0: bx0, x1: bx0 + b[0], z0: sn.shelfTop, z1: sn.shelfTop + Math.min(b[1], top - sn.shelfTop - .5) }; bx0 += b[0] + .5; return o; });      // the sample bottles are cut down to fit under the nook top (the 14 1/4 in nook leaves 8 1/2 in over the shelf)
    sn.bottlesEnd = bx0 - .5; sn.rollClear = sn.shelfTop - .75 - bot - 4.5; sn.bottleClear = top - sn.shelfTop;
    L.sn = P.snItemsOn ? sn : null;
  }
  // the waterproof liner: PVC paneling over the plywood on the back wall of the stall, 0 to the pan length, and lining the nook (the cut-outs are the nook's back). Stood on end, 8 ft long.
  // pvcSheet (default): ONE solid 4 x 8 ft sheet (48 wide), so the whole 36 in wall is one piece with no joints and 12 in of the sheet's width is left over; otherwise tongue and groove planks that start at the cab end (the nook's edges are cut lengthwise out of the planks they fall in).
  // the cab end of the stall is the wall W5 and the other two sides are curtains, so there is no corner to line; the paneling stops a little above the pan edge
  // the valve door: a small hinged door in the paneling carries the shower valve; its opening runs from the top of furring rail S4 to the bottom of S5 (so both rails back the sheet's edges) and from 1 1/2 in past the nook (the nook frame V2 is its rear jamb) vdoorW wide; the door overlaps the opening by 1/2 in all round on a gasket,
  // is held shut by 4 stainless screws at its corners, and hangs on a hinge on the cab side, screwed through the paneling into a wood jamb behind the sheet
  { const x1 = P.panW, pz = 3.8, z0 = pz + P.linerGap, z1 = Math.min(P.linerTop, L.ceilF || P.linerTop), hh = z1 - z0;
    const nk0 = L.snx[0], nkx = L.snx[1], nb = P.snookTop - P.snookH, nt = P.snookTop;
    const sheet = !!P.pvcSheet;
    const joints = []; if (!sheet) for (let k = 1; x1 - k * P.pvcW > .5; k++) joints.unshift(x1 - k * P.pvcW);      // planks start at the cab end: full planks, the rear one cut; a solid sheet has no joints
    const planks = joints.length + 1;
    const pieces = x1 * hh, nookSides = 2 * 4.5 * (nt - nb) + 2 * P.snookLen * 4.5;   // the wall's cut-outs are the nook's back; its floor, ceiling and two sides come out of the offcuts
    const plankLen = hh <= 96 ? 96 : 0;
    const vd = P.vdoorOn && P.showerOn && P.linerOn ? { x0: nkx + 1.5, x1: nkx + 1.5 + P.vdoorW, z0: 32, z1: 41.75, ov: .5, jx1: nkx + 1.5 + P.vdoorW + 1.5, screws: 4, hinge: 'cab' } : null;   // z: the top of S4 (30 1/4 + 1 3/4) to the bottom of S5 (43 1/2 - 1 3/4)
    if (vd) { vd.w = vd.x1 - vd.x0; vd.h = vd.z1 - vd.z0; vd.dw = vd.w + 2 * vd.ov; vd.dh = vd.h + 2 * vd.ov; vd.rj = { x0: nkx, x1: nkx + 1.5, z0: vd.z0, z1: nb }; vd.cj = { x0: vd.x1, x1: vd.jx1, z0: vd.z0, z1: vd.z1 }; vd.dx0 = vd.x0 - vd.ov; vd.dx1 = vd.x1 + vd.ov; vd.dz0 = vd.z0 - vd.ov; vd.dz1 = vd.z1 + vd.ov; }
    const total = sheet ? 48 * 96 : planks * P.pvcW * 96;
    L.liner = P.linerOn ? { x0: 0, x1, z0, z1, h: hh, t: P.linerT, nook: { x0: nk0, x1: nkx, z0: nb, z1: nt }, sheet, sheetOk: sheet ? (plankLen > 0 && x1 <= 48) : true, planks: plankLen && (!sheet || x1 <= 48) ? (sheet ? 1 : planks) : 99, joints, left: total - pieces - nookSides, nookSides, lbs: sheet ? (pieces + nookSides) * P.linerT * .05 : (pieces + nookSides) / 144 * .4, door: vd } : null;
    L.vdoor = L.liner ? vd : null;
    L.pdr = { x: P.pdrX, y: P.pdrY }; }
  // the shower curtains: two flexible curtains hang from one bent rail on the ceiling that runs round the open sides (an L when the wall W5 closes the cab end), curIn inside the pan's edge (so the hems hang inside the curb); they overlap 6 in in the middle of the front
  // the cab end of the stall is the wall W5 (user, 2026-11-14: 'put up a wall between the fridge/microwave and the shower'): the rail is then an L, round the rear end and along the front, and ends 1/2 in short of the wall, so the curtain sits against it
  const w5 = !!(P.wallsOn && P.showerOn);
  L.curtain = P.showerOn ? { x0: P.curIn, x1: w5 ? P.panW - .5 : P.panW - P.curIn, y: P.panD - P.curIn, z: (L.ceilF || 74.5) - .5, over: 6, len: (L.ceilF || 74.5) - 1.5, wallEnd: w5 } : null;
  // floor-to-ceiling walls. Driver side (y = out from the driver wall): the closet's cab-side panel carried out to the bench depth, which the back of the rear bench leans on,
  // and the wall behind the driver seat (face at the cab wall mark, body behind it), which the back of the cab-end bench leans on. Passenger side (y = out from the passenger wall):
  // one on the counter side of the fridge, taken out of the counter cabinet so that no other position moves, as deep as the cabinet (W5 on the shower side of the fridge is the stall's cab end, taken out of the fridge bay)
  L.walls = !P.wallsOn ? [] : [
    { id: 'W1', side: 'd', x0: L.c1 - P.fwT, x1: L.c1, d: P.benchD, n: 'wall behind the rear dinette seat (closet end)' },
    { id: 'W2', side: 'd', x0: P.cab, x1: P.cab + P.fwT, d: P.benchD, n: 'wall behind the driver seat' },
    { id: 'W4', side: 'p', x0: P.panW + P.fridgeW, x1: P.panW + P.fridgeW + P.fwT, d: Math.max(P.cabD, 2 + P.fridgeD), n: 'wall between the fridge and the counter cabinet' },
    ...(P.showerOn ? [{ id: 'W5', side: 'p', x0: P.panW, x1: P.panW + P.fwT, d: P.panD, n: 'wall between the shower and the fridge' }] : []),   // user, 2026-11-14: the stall's cab end, as deep as the stall; taken out of the fridge bay (the bay is wider than the fridge) so no other position moves
  ];
  L.gap = L.bB[0] - L.bA[1];
  L.tableLen = P.tableAuto ? Math.max(0, L.gap) : P.tableLen;
  L.spare = L.gap - L.tableLen;
  const tx = L.bA[1] + Math.max(0, L.spare / 2);
  L.tbl = [tx, tx + L.tableLen];
  L.tableLow = Math.max(3, P.seatH - P.pillowT);
  L.cabs = [[0, P.bedX1], [L.c1, P.cab]];
  L.cabBots = [P.cabBotC, P.cabBot];   // the cabinet over the couch (0 to 74) has its bottom at 61 1/2 (user, 2026-12-12; 13 5/16 tall at the wall), 1 1/2 in lower than the dinette side one's (61 1/2 against 63); it was 60 13/16 (14 tall) on 2026-12-10 and 66 before
  L.doors = [];
  L.cabs.forEach((c, ci) => {
    const len = c[1] - c[0], w = Math.max(1, (len - 0.5) / 3), dh = ci === 0 ? P.doorHC : P.doorH, z0 = L.cabBots[ci] + 0.5;
    for (let i = 0; i < 3; i++) { const x0 = c[0] + 0.125 + i * (w + 0.125); L.doors.push({ id: 'dc' + (ci * 3 + i), x0, x1: x0 + w, w, h: dh, z0, z1: z0 + dh }); }
  });
  L.batt = [L.c0 - 1 - 21, L.c0 - 1];
  // THE GEAR BOX (user, 2026-11-30: 'The box with the gear has a top and two sides only that go under the top. Then the parts are on top and on the left side of it with the battery under. 25 wide x 20 deep x 17 high', 'the height includes the gear',
  // '25in is only the box', 'the right side can fit against the outside wall of the closet', 'wheel well is under the back of the box'): a free-standing plywood box, a 3/4 in top plate on two 3/4 in sides, 25 wide x 20 deep, 17 up with the gear on it,
  // its right side against the closet's outside wall (L.c0); the battery is under the plate; the units are on the plate and the TS-30, AC panel and fuse block on the west (left) face. The couch base does NOT rest on it (the deck is 20 1/4 up), it has its own posts,
  // back legs screwed to the wall and a cleat on the closet's side panel. Numbers the same as BOX_* in shelfdata.py.
  { const boxD = 20, boxW = 25, bt = .75, boxH = 17, gearTall = Math.max(P.dcH, P.invH, P.chH), zt = boxH - gearTall, zb = zt - bt, bx0 = L.c0 - boxW, bx1 = L.c0;
    // YOUR REAL BOARD (user, 2026-11-29: 'redraw them to match my real board'; photo IMG_0143, scaled with the inverter and the shore charger as rulers, good to about 2 in): the inverter turned lengthwise, the red and black bus bars next to it, the DC-DC charger and the shore charger at the east end and the 100 A breaker at the DC-DC's input end, now on the box's top plate (the old numbers moved 1 1/2 in along and 6 1/4 in toward the wall). Along the wall, then out from the wall, then the height; the same numbers as TRAY_PARTS in elhub.js and BOARD in shelfdata.py, so change all three
    const B = { inv: [49, 57, 3.5, 17.3, P.invH, 'the inverter', 'G1'], dc: [60.6, 71.8, 2.3, 8.9, P.dcH, 'the DC-DC charger', 'G2'], ch: [62.9, 73.2, 11.2, 18.8, P.chH, 'the shore charger', 'G3'], rb: [57.7, 59.9, 3.6, 8.4, 1.6, 'the red (+) bus bar', 'G4'], bb: [57.8, 59.6, 14.4, 18.7, 1.6, 'the black (-) bus bar', 'G5'], br: [71.8, 74, 1.5, 4, 3, 'the 100 A breaker', 'G6'] };
    const mk = q => ({ x0: q[0], x1: q[1], y0: q[2], y1: q[3], z0: zt, z1: zt + q[4], n: q[5], id: q[6] });
    const dc = mk(B.dc), inv = mk(B.inv), ch = mk(B.ch), rb = mk(B.rb), bb = mk(B.bb), br = mk(B.br);
    const sh = { x0: bx0, x1: bx1, y0: 0, y1: boxD, z0: zb, z1: zt, div: bx0 };       // the top plate (the old plan called it the tray)
    L.gear = P.gearOn ? { inv, dc, ch, rb, bb, br, sh, hatchY: boxD } : null;
    // the loose lid in the deck over the box: a hole in the middle of the deck plywood, 1 in bigger than the plate on every side but the back, with plywood left in front of it
    if (L.gear) { L.gear.lid = { x0: bx0 + 1, x1: L.c0 - 1.5, y0: 1.5, y1: boxD + 1.5 };
      const ld = L.gear.lid, fx = (ld.x0 + ld.x1) / 2, fy1 = ld.y1 - .125 - 1.625; L.gear.lid.fs = { x0: fx - 2.5, x1: fx + 2.5, y0: fy1 - 1.5, y1: fy1, hook: (ld.y1 - .75) - fy1 }; }      // the finger slot in the lid: 1 1/2 x 5 in, its front edge 1 5/8 in behind the lid's front edge, so the fingertips can hook under the lid in front of it (1 in clear of the front ledge)
    const du = P.platform - .75, bz1 = du - 3.5, fy = P.bedD - P.hsW;      // fy: the front face of the rails and posts, behind the hinge strip
    L.gcab = P.gcabOn ? { x0: bx0, x1: bx1, y1: boxD, z1: zb, zt, h: boxH, t: bt, leftParts: 4.75, leftClear: 6 } : null;    // the box: z1 the sides' height, zt the plate top
    L.cblk = P.gcabOn ? [[P.blkA, 1], [P.blkB, P.blkBOn ? 1 : 0], [P.blkC, 1]].filter(b => b[1]).map(b => ({ x: b[0], x0: b[0] - .75, x1: b[0] + .75, y0: 0, y1: 1.5, z0: 0, z1: bz1 })) : [];
    // the couch frame is a whole ladder that stands on its own: back and front rails the full length, an end rail at each end and two cross rails (3/4 x 3 1/2 on edge), on three back legs (screwed to the wall's furring rails) and two front posts, the east end on a cleat on the closet's side panel
    L.cmod = P.gcabOn ? { du, rz0: bz1, west: bx0, posts: [P.bedX0, 41.5, L.c0 - .75 - 1.5], postY: [fy - 1.5, fy], fy,
      hs: { x0: P.bedX0, x1: L.c0, y0: fy, y1: P.bedD, z0: du, z1: P.platform, w: P.hsW },            // the hinge strip: the deck's front rim, 3/4 x hsW hardwood
      hinges: [5, 19.75, 34.5, 49.25, 63.75].map(v => P.bedX0 + .125 + v), hingeL: 3.5,                // the five hinge centers (leaf.py, C3: from the rear end of the leaf, which starts 1/8 in in), each 3 1/2 in long
      legScrewZ: [3, 12], legScrews: 4, railT: 1.5, endX: [P.bedX0, L.c0 - 1.5], crossX: [26, 46],                                       // the rails are 2x4 (user, 2026-12-02): railT 1 1/2 thick (shelfdata.py RAIL_T); the end rails (left edges) and the two cross rails
      bb: { x0: P.bedX0, x1: P.bedX0 + .75, y0: 0, y1: P.bedD, cy: P.bedD / 2, r: P.bedD / 2, z0: P.platform, z1: P.platform + P.bedD / 2, plateY: [5, 21], plateW: 1.5, plateL: 6, plateZ0: P.platform - 3 },   // the half-moon backboard at the rear end of the couch (user 2026-11-30; size and fixing mine, shelfdata.py BB_*): 3/4 in plywood, flat edge on the deck over the west end rail, as wide as the deck, radius half of it; two mending plates on its rear face
      sock: { x0: L.c0 - 3, x1: L.c0, y0: fy - 2.25, y1: fy + .75, cx: L.c0 - 1.5, cy: fy - .75, t: .75, hole: 1.5, screwOff: 1.125, screws: 4 }, ledges: [], ledgeT: .75, ledgeW: 1.5 } : null;
    L.legs = legSpec(P);   // the four folding legs (user, 2026-12-01): pins, rows, fold directions; see legSpec
    { const x1 = P.bedX0 + .125 + P.bedLen - .25, lg = L.legs, eo = 11, ex = [lg[0].x + eo, lg[1].x + eo, (lg[2].x + eo + lg[3].x - eo) / 2], xs = [ex[0], (ex[0] + ex[1]) / 2, ex[1], (ex[1] + ex[2]) / 2, ex[2], x1 - .6];   // the cord (my sketch; the same numbers as CORR_U ... CCL_X in shelfdata.py): ring eyes in the corridor between the two rows of legs, the turn-around eye at the east end, the knob at rest and pulled, the cam cleat
      L.cord = { corrU: 5.75, eyes: xs, eoff: eo, x: x1 - .6, j0: x1 - .6 - 1.4, j1: x1 - .6 - 1.4 - 14, ccl: x1 - .6 - 1.4 - 14 - 2.5, pull: 14, eyeOf: [0, 2, 4, 4], tail: xs[3] - .15 }; }
    // the vent in the hanging leaf: a grille, x0..x1 along the wall, zUp0..zUp1 up from the floor when the leaf hangs, r0..r1 down from the hinge line (leaf coordinates)
    L.vent = P.ventOn && P.gearOn ? (() => { const x0 = P.ventX - P.ventW / 2, x1 = P.ventX + P.ventW / 2, zt = du - P.ventDrop; return { x0, x1, w: P.ventW, h: P.ventH, z1: zt, z0: zt - P.ventH, r0: P.ventDrop, r1: P.ventDrop + P.ventH, open: .6 }; })() : null;
    // the lid ledges: back, front, west, east (shelfdata.py LEDGES, LEDGE_H): since the rails are 2x4 (2026-12-02) the back and east ledges stand on edge against the rails' faces (1 1/2 tall, 3/4 proud), the front and west ones lie flat under the deck
    if (L.cmod && L.gear) { const ld = L.gear.lid, t = L.cmod.ledgeT; L.cmod.ledges = [[ld.x0 - t, ld.x1, ld.y0, ld.y0 + t, 1.5], [ld.x0 - t, ld.x1, ld.y1 - t, ld.y1 + t, t], [ld.x0 - t, ld.x0 + t, ld.y0 + t, ld.y1 - t, t], [ld.x1 - t, ld.x1, ld.y0 + t, ld.y1 - t, 1.5]].map(r => ({ x0: r[0], x1: r[1], y0: r[2], y1: r[3], z0: du - r[4], z1: du })); } }
  // the side window over the dinette: the cutout (the slider frame's outline, what goes through the steel) and the glass (outside, glued over the stamping)
  { const cx0 = P.winX, cx1 = cx0 + P.winCW, cz0 = P.winZ, cz1 = cz0 + P.winCH, gx0 = cx0 - P.winOL, gz0 = cz0 - P.winOB;
    L.win = P.winOn ? { cx0, cx1, cz0, cz1, gx0, gx1: gx0 + P.winGW, gz0, gz1: gz0 + P.winGH, div: gx0 + 28.625 } : null; }
  // the nook in the wall behind the couch (driver side): an opening in the covering from the top edge of furring rail S4 to the bottom edge of S6, over the pan band of the steel; the back cushion tilts back into it
  L.band = P.wallOn && P.bandH > 0 ? { x0: -6, x1: P.bandEnd, h: P.bandH, gap: .125, z1: P.bandH + .125 } : null;   // the first course of the covering behind the couch (the same as BAND_* in shelfdata.py): floor to bandH, from the rear-door edge to bandEnd, cut away over the wheel well; the sheets above it start 1/8 in higher
  L.cnook = P.cnOn ? { op0: L.band ? L.band.z1 : null, x0: P.cnX0, x1: P.cnX1, z0: P.cnZ0, z1: P.cnZ1, line: P.cnLine, face: 3.75 + .75 + P.wallT, d: 3.75 + .75 + P.wallT - .125 - P.cnLine, tilt: P.cnTilt } : null;
  L.pan = P.panW; L.fr = [P.panW, P.panW + P.fridgeW]; L.cabS = L.fr[1];
  L.angS = L.cabS + P.flatLen; L.angLen = P.cabD > P.sinkD ? P.angLen : 0;
  L.slope = L.angLen > 0 ? (P.cabD - P.sinkD) / L.angLen : 0.4;
  L.sinkS = L.angS + L.angLen; L.sinkE = L.sinkS + P.sinkW;
  L.entry = P.cab - L.sinkE;
  L.flapLen = P.flapAuto ? Math.max(1, L.entry - P.flapGap) : P.flapLen;
  // the sink cabinet is open to the area beside it, so the fresh water tank sits on the floor at the sink end (against the cab-side end panel);
  // the hot water tank is on the floor next to the wheel well (which ends at 76 in), between the well and the fresh tank, with up to hotGap in clear each side
  const endX = L.sinkE - .75 - P.tankShift, wellEnd = 76;
  if (P.tankAuto) { L.hotX = [wellEnd + P.hotGap, wellEnd + P.hotGap + P.hotW]; L.tankX = [L.hotX[1] + P.hotGap, endX]; }
  else { L.tankX = [endX - P.tankLen, endX]; const gap = Math.max(0, Math.min(P.hotGap, (L.tankX[0] - wellEnd - P.hotW) / 2)); L.hotX = [wellEnd + gap, wellEnd + gap + P.hotW]; }
  if (P.hotShelf > 10 || P.hotFree) L.hotX = [P.hotX0, P.hotX0 + P.hotW]; // on a shelf on top of the fresh tank, or put where you dragged it
  else if (P.hotShelf > .5) L.hotX = [L.fr[1] + 1.5, L.fr[1] + 1.5 + P.hotW]; // on a shelf over the wheel well, 1 1/2 in past the fridge platform
  L.tankLen = L.tankX[1] - L.tankX[0];
  L.hotGal = P.hotGal;
  {
    // the shelves under the drawers: each column's shelf sits half an inch over whatever is under it (a tank or the wheel well, 7.5)
    const dm = L.cabS + 14.75, hotTopZ = P.hotShelf + P.hotH, ov = (x0, x1, a, b) => x1 > a && x0 < b;
    const overCab = ov(L.hotX[0], L.hotX[1], dm, L.angS - .75), overBack = ov(L.hotX[0], L.hotX[1], L.cabS, dm);
    const freshCab = ov(L.tankX[0], L.tankX[1], dm, L.angS - .75), freshBack = ov(L.tankX[0], L.tankX[1], L.cabS, dm);
    const pick = (h, f) => { const c = [[7.5, 'the wheel well'], [h ? hotTopZ : 0, 'the hot water tank'], [f ? P.tankLift + P.tankH : 0, 'the fresh water tank']]; return c.reduce((a, b) => b[0] > a[0] ? b : a); };
    const cb = pick(overCab, freshCab), bb = pick(overBack, freshBack);
    L.cabShelf = cb[0] + .5; L.cabBy = cb[1]; L.backShelf = bb[0] + .5; L.backBy = bb[1];
  }
  L.hotY = [P.hotBack, P.hotBack + P.hotD];
  {
    // the relief valve drain run goes forward over the tank and back along its front to the down leg; it has to stay inside the cabinet door, which is shallower toward the sink
    const rx = L.hotX[0] + .8 * P.hotW, x0 = Math.min(P.drainX, rx), x1 = Math.max(P.drainX, rx), dA = x => x <= L.angS ? P.cabD : Math.max(P.sinkD, P.cabD - L.slope * (x - L.angS));
    L.drainInside = Math.min(dA(x0), dA(x1)) - .75;
    L.drainY = Math.min(P.tankBack + P.tankD + 2.5, L.drainInside - P.drainDia / 2 - .1);
  }
  // ceiling covering: plywood against the roof, slats on it; everything that reaches the ceiling stops at the finished ceiling
  // wall lean from two width measurements: each wall comes in k per inch of height above where it stops being vertical (found from the full width)
  L.leanK = Math.max(0, (P.leanW1 - P.leanW2) / 2 / Math.max(.1, P.leanZ2 - P.leanZ1));
  L.leanStart = L.leanK > 0 ? P.leanZ1 - Math.max(0, P.vanW - P.leanW1) / 2 / L.leanK : 1e9;
  L.leanAt = z => P.leanOn && z > L.leanStart ? L.leanK * (z - L.leanStart) : 0;
  // the roof is an arc from the wall tops (rib height at the wall) up to the middle rib; roofZ(y) is its height y in from the driver wall
  {
    const zw = P.roofWallH, c = P.vanW - 2 * L.leanAt(zw), sg = P.roofMidH - zw, R = sg > .01 ? (c * c / 4 + sg * sg) / (2 * sg) : 1e9;
    L.roofW = c; L.roofR = R; L.roofSag = Math.max(0, sg);
    L.roofZ = y => { const d = Math.min(Math.abs(y - P.vanW / 2), c / 2); return zw + (R > 1e8 ? 0 : Math.sqrt(R * R - d * d) - Math.sqrt(R * R - c * c / 4)); };
    L.roofTilt = y => R > 1e8 ? 0 : Math.atan(Math.min(Math.abs(y - P.vanW / 2), c / 2) / Math.sqrt(R * R - Math.pow(Math.min(Math.abs(y - P.vanW / 2), c / 2), 2))) * 180 / Math.PI;
  }
  // where the plywood ceiling is under the ribs and the strips (the slats go on it, 3/4 thick), and the height of the tops of the wall cabinets: with 'cabToCeil' they reach the plywood, so the top follows the curve of the roof (higher at the front of a 14 in deep cabinet than at the wall)
  L.plyUnder = y => L.roofZ(y) - (P.blkOn ? P.blkT : 0) - (P.liningOn ? P.plyT : 0);
  L.cabTop = y => P.cabToCeil && P.liningOn ? L.plyUnder(y) : L.ceilF;
  L.ribs = String(P.ribList || '').split(/[\s,;]+/).map(parseFloat).filter(v => isFinite(v) && v >= 0 && v <= P.ceilLen + 20).sort((a, b) => a - b);
  L.ribBands = L.ribs.map(r => P.ribRef === 'center' ? [r - P.ribW / 2, r + P.ribW / 2] : P.ribRef === 'front' ? [r - P.ribW, r] : [r, r + P.ribW]);
  L.ledgeTot = P.ledgeOff + P.ledgeLen;
  L.lining = P.liningOn ? P.plyT + P.slatT + (P.blkOn ? P.blkT : 0) : 0;   // the furring strips (under the ribs), the plywood and the slats
  L.ceilF = P.ceil - L.lining;
  L.cabTopWall = L.cabTop(0); L.cabTopF = L.cabTop(P.cabBackIn + P.cabDepth);   // the top of the wall cabinets at the wall and at their front
  // the closet goes up to the plywood too (user, 2026-11-29: 'the closet drawers will go up to the ceiling too'): 25 deep, so its front is higher than the cabinets' fronts; its one door goes up with it
  L.closetUp = !!(P.cabToCeil && P.closetToCeil && P.closetOn && P.liningOn);
  L.closetTopWall = L.closetUp ? L.cabTop(0) : L.ceilF; L.closetTopF = L.closetUp ? L.cabTop(P.closetD) : L.ceilF; L.cloDoorTop = L.closetTopF - .25;
  L.slatLen = P.slatAuto ? P.ceilLen : P.slatLen;
  L.nSlats = Math.max(0, Math.floor((P.ceilW + P.slatGap) / (P.slatW + P.slatGap)));
  // slat rows across the width (centered), the lights (each row of lights is mounted on the slat nearest its row, centered on it, so every slat still runs the whole length except where a cutout crosses it), and the cutouts
  {
    const n = L.nSlats, used = n * P.slatW + Math.max(0, n - 1) * P.slatGap, m = (P.ceilW - used) / 2;
    L.ceilOff = (P.vanW - P.ceilW) / 2; // the flat part is centered in the van; every ceiling y below is across from the driver wall
    L.slatY = []; for (let k = 0; k < n; k++) L.slatY.push(L.ceilOff + m + k * (P.slatW + P.slatGap));
    L.slatOut = new Set(); L.lights = []; L.chanY = [];
    const rows = Math.max(1, Math.round(P.lightRows)), N = Math.max(0, Math.round(P.lightN));
    if (P.lightSpots) {
      // lights only over the shower stall, one over the countertop and sink together, and two in the center row (user: 'one around 100 centered, the other 36 centered'): x is from the rear-door edge (the wall numbers + 6), y across from the driver wall;
      // each sits on the slat nearest the middle of what it lights (ties go toward the passenger wall) and 2 in clear of a rib (on the nearer side), so the hole and the clips miss it; the slat is cut away there (lightGap) and the puck clips into the plywood alone
      const cs = L.cabS + 6, se = L.sinkE + 6;
      const want = [[6 + P.panW / 2, P.vanW - P.panD / 2], [(cs + se) / 2, P.vanW - P.cabD / 2], [P.lightC1, P.vanW / 2], [P.lightC2, P.vanW / 2]].slice(0, N);
      want.forEach(w => {
        let x = w[0], y = w[1];
        L.ribBands.forEach(b => { if (x > b[0] - 2 && x < b[1] + 2) x = (x - (b[0] - 2)) <= ((b[1] + 2) - x) ? b[0] - 2 : b[1] + 2; });
        let sk = -1;
        if (P.liningOn && n > 0) { let best = 0, bd = 1e9; L.slatY.forEach((sy, k) => { const d = Math.abs(sy + P.slatW / 2 - y); if (d < bd - 1e-9 || (Math.abs(d - bd) < 1e-9 && sy > L.slatY[best])) { bd = d; best = k; } }); y = L.slatY[best] + P.slatW / 2; sk = best; if (L.chanY.indexOf(y) < 0) L.chanY.push(y); }
        L.lights.push({ x, y, k: sk });
      });
    } else
    for (let r = 0; r < rows; r++) {
      const cnt = Math.floor(N / rows) + (r < N % rows ? 1 : 0); if (cnt < 1) continue;
      const target = L.ceilOff + P.ceilW * (r + 1) / (rows + 1); let y = target;
      let sk = -1;
      if (P.liningOn && n > 0) { let best = 0, bd = 1e9; L.slatY.forEach((sy, k) => { const d = Math.abs(sy + P.slatW / 2 - target); if (d < bd) { bd = d; best = k; } }); y = L.slatY[best] + P.slatW / 2; sk = best; L.chanY.push(y); }
      for (let c = 0; c < cnt; c++) L.lights.push({ x: P.ceilLen * (c + .5) / cnt, y, k: sk });
    }
    L.fan = { x: P.fanX, y: P.fanY, w: P.fanW, nm: 'roof fan', u: P.fanUnit }; L.ac = { x: P.acX, y: P.acY, w: P.acW, nm: 'A/C', u: P.acUnit };
    L.slatsCut = c => L.slatY.filter((sy, k) => !L.slatOut.has(k) && sy < c.y + c.w / 2 && sy + P.slatW > c.y - c.w / 2).length;
    // the slat is cut away at each light (the puck clips into the plywood alone; the slat and the plywood together, 15/16 in, are too thick for its clips): the x ranges, from the rear-door edge, by slat
    L.lightCuts = k => L.lights.filter(l => l.k === k).map(l => [l.x - P.lightGap / 2, l.x + P.lightGap / 2]);
    // the slats stop at the wall cabinets and the closet, which reach the plywood (user, 2026-11-28 and 29): slat k is blocked, from the rear-door edge (the plan's numbers + 6), wherever its near edge is nearer the driver wall than the front of the cabinet or the closet standing there
    L.slatBlocks = k => {
      const sy = L.slatY[k], b = []; if (!P.liningOn || sy === undefined) return b;
      const add = (x0, x1, front) => { if (sy < front - 1e-6) b.push([x0 + 6, x1 + 6]); };
      if (P.cabToCeil) L.cabs.forEach(c => add(c[0], c[1], P.cabBackIn + P.cabDepth)); if (L.closetUp) add(L.c0, L.c1, P.closetD);
      b.sort((p, q) => p[0] - q[0]); const m = []; b.forEach(r => { if (m.length && r[0] <= m[m.length - 1][1] + 1e-6) m[m.length - 1][1] = Math.max(m[m.length - 1][1], r[1]); else m.push(r.slice()); }); return m;
    };
    L.slatSegs = k => { let parts = [[0, P.ceilLen]]; L.slatBlocks(k).forEach(([e0, e1]) => { const nx = []; parts.forEach(([p0, p1]) => { if (e1 <= p0 || e0 >= p1) nx.push([p0, p1]); else { if (e0 > p0) nx.push([p0, e0]); if (e1 < p1) nx.push([e1, p1]); } }); parts = nx; }); return parts.filter(p => p[1] - p[0] > .01); };
    L.slatNeed = 0; L.slatFull = 0; L.slatCutDown = 0; L.slatNone = 0; L.slatStubs = 0;   // the slats wanted: in all (in), full length, shortened by the cabinets, none left
    L.slatY.forEach((sy, k) => { if (L.slatOut.has(k)) return; const sg = L.slatSegs(k), t = sg.reduce((s, p) => s + p[1] - p[0], 0); L.slatNeed += t; if (!L.slatBlocks(k).length) L.slatFull++; else if (t > .01) { L.slatCutDown++; if (t <= 12) L.slatStubs++; } else L.slatNone++; });
    // plywood seams across the van: each lands on the middle of a roof rib, so the steel is under it and the seam needs no blocking (cut from 4 x 8 ft sheets, so no piece is longer than 96 in): the farthest rib middle within 96 in of the last seam;
    // 59 3/4 and 127 3/4 with the five ribs measured (pieces 59 3/4, 68 and 32 1/4; from the rear doors the first seam fell at 96, across the countertop light's hole). With no usable rib it falls back to 96 in steps from the cab wall.
    L.plyX = [];
    { const rc = L.ribBands.map(b => (b[0] + b[1]) / 2); let x0 = 0, ok = true, g = 0;
      while (P.ceilLen - x0 > 96 && g++ < 12) { const c = rc.filter(v => v > x0 + 1 && v <= x0 + 96).pop(); if (c === undefined) { ok = false; break; } L.plyX.push(c); x0 = c; }
      if (!ok) { L.plyX = []; for (let x = P.ceilLen - 96; x > 1; x -= 96) L.plyX.unshift(x); } }
    // the ceiling furring strips (user, 2026-11-11: 'going length wise ... held on via steel ribs ... 1/2 in ... 6 across the whole ceiling'): six strips along the whole length, under the ribs, each in pieces joined on the middle of a rib
    L.blocks = [];
    if (P.blkOn && P.liningOn) {
      const ids = ['CB1', 'CB4', 'CB5', 'CB6', 'CB3', 'CB2'], nms = ['driver side wall top, under the trim', 'between CB1 and the openings', 'beside the openings, driver side', 'beside the openings, aisle side', 'under the long plywood seam', 'passenger side wall top, under the trim'];
      const num = s => String(s || '').split(/[\s,;]+/).map(parseFloat).filter(v => isFinite(v));
      const ys = num(P.blkYs).sort((a, b) => a - b), js = num(P.blkJoints).filter(v => v > 0 && v < P.ceilLen).sort((a, b) => a - b);
      const edges = [0].concat(js, [P.ceilLen]), pieces = edges.slice(1).map((e, i) => [edges[i], e]);
      ys.forEach((yc, i) => L.blocks.push({ id: ids[i] || 'CB' + (i + 1), nm: nms[i] || '', y0: yc - P.blkW / 2, y1: yc + P.blkW / 2, yc, pieces, t: P.blkT }));
    }
  }
  // the drawers and shelves under the counter (as planned plus dragged), the jar shelf in the nook and the microwave shelf above the fridge
  L.parts = cabinetParts(L); L.partById = {}; L.parts.forEach(p => { L.partById[p.id] = p; });
  L.nookZ = NZ(P)[0] + 7.25 + P.dzNook; L.nookX = [NK(P)[0] + P.dxNook, NK(P)[1] + P.dxNook];
  // the microwave's shelf spans the fridge bay, but starts at the face of the wall W5 when it stands there (user, 2026-11-14: the shelf overlapped W5 by 3/4 in); the microwave itself (18.5 wide) stays centered in the full bay, 1 3/4 in in from each end
  { const w5 = L.walls.find(w => w.id === 'W5'), x0 = Math.max(L.fr[0], w5 ? w5.x1 : L.fr[0]);
    L.microX = [x0 + P.dxMicro, L.fr[1] + P.dxMicro]; L.microBody = [L.fr[0] + 1.75 + P.dxMicro, L.fr[1] - 1.75 + P.dxMicro]; }
  L.microZ = [8.25 + P.fridgeH + 2.75 + P.dzMicro, 8.25 + P.fridgeH + 12.75 + P.dzMicro];   // the microwave bottom and top; its shelf is the 3/4 in under it, 2 in over the fridge top
  // the dish towel hook on the wall strip between the end of the nook (90) and the sliding door opening, under the TV; the folded towel (8 in wide) hangs from it
  L.hook = null;
  if (P.hookOn) {
    const hx = 98.5 + P.dxHook, hz = 50 + P.dzHook;
    L.hook = { x: hx, z: hz, x0: hx - 4, x1: hx + 4, y0: 0, y1: P.hookOut, z0: hz - P.hookTowel, z1: hz + 1 };
  }
  // the lawn chairs: folded and stacked flat on the floor under the couch, against the driver wall at the rear end of the deck, plus how far they were dragged (d = out from the driver wall, y = out from the passenger wall)
  L.chairs = null;
  if (P.chairOn) {
    const n = Math.max(1, Math.round(P.chairN)), lx = P.chairTurn ? P.chairWid : P.chairLen, ld = P.chairTurn ? P.chairLen : P.chairWid, cx0 = P.dxChairs, cd0 = P.dyChairs, cz0 = P.dzChairs;
    L.chairs = { n, x0: cx0, x1: cx0 + lx, d0: cd0, d1: cd0 + ld, y0: P.vanW - cd0 - ld, y1: P.vanW - cd0, z0: cz0, z1: cz0 + n * P.chairThk };
  }
  // the trash can on its pull-out in the cab-side column (centered between the drawer slides, 1 1/2 in off the wall), plus how far it was dragged; z0 is the bottom of the can (the tray and slides are under it)
  L.can = null;
  if (P.canOn) {
    const ccx = L.cabS + 14.75 + 1 + 6.5 + P.dxCan, cy0 = 1.5 + P.dyCan, cz0 = P.canBase + P.dzCan;
    L.can = { x0: ccx - P.canW / 2, x1: ccx + P.canW / 2, y0: cy0, y1: cy0 + P.canD, z0: cz0, z1: cz0 + P.canH, cx: ccx };
    // the tray under it: 1/4 in wider each side than the can, 19 1/2 deep (3/4 in behind the can's back, 1 3/4 in past its front), 3/4 in thick on 1/2 in slides
    Object.assign(L.can, { tx0: L.can.x0 - .5, tx1: L.can.x1 + .5, ty0: cy0 - .75, ty1: cy0 + 18.75 });
  }
  // the drain jug stands on the top of the fresh water tank under the sink: centered on the part of the tank that is under the sink, in the middle of the tank's depth, plus how far it was dragged
  L.jug = null;
  if (P.jugOn) {
    const jo0 = Math.max(L.sinkS, L.tankX[0]), jo1 = Math.min(L.sinkE - .75, L.tankX[1]), jcx = (jo1 > jo0 ? (jo0 + jo1) / 2 : (L.sinkS + L.sinkE) / 2) + P.dxJug, jcy = P.tankBack + P.tankD / 2 + P.dyJug, jz0 = P.tankLift + P.tankH + P.dzJug;
    L.jug = { x0: jcx - P.jugD / 2, x1: jcx + P.jugD / 2, y0: jcy - P.jugD / 2, y1: jcy + P.jugD / 2, z0: jz0, z1: jz0 + P.jugH, cx: jcx, cy: jcy };
  }
  L.coll = collisions(L);
  return L;
}

/* ================= animation state ================= */
// every moving thing has an id; 0 = closed, 1 = open
const ANIM = {}; const DUR = 2080;
const ease = p => p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
function ensure(id) { return ANIM[id] || (ANIM[id] = { from: 0, to: 0, t0: -1e9 }); }
function valOf(a, now) { const p = clamp((now - a.t0) / DUR, 0, 1); return a.from + (a.to - a.from) * ease(p); }
function curVals(now) { const V = {}; for (const id in ANIM) V[id] = valOf(ANIM[id], now); return V; }
function setTarget(id, to, delay) {
  const a = ensure(id), now = performance.now();
  if (a.to === to) return;
  a.from = valOf(a, now); a.to = to; a.t0 = now + (delay || 0);
}
function isOpenIds(ids) { return ids.some(id => ensure(id).to > 0.5); }
function toggleIds(ids) {
  const open = isOpenIds(ids), gap = ids.includes('flap') && ids.includes('ledge') ? 320 : 70;
  // closing runs the list backwards, so the foot ledge folds up before the table comes down over it
  (open ? ids.slice().reverse() : ids).forEach((id, i) => setTarget(id, open ? 0 : 1, i * gap));
  kick();
}
function animating(now) { for (const id in ANIM) if (now - ANIM[id].t0 < DUR) return true; return false; }
// the four folding legs (user, 2026-12-01: 'go ahead and change the plan to this'): the pins are the old leg-slot places, 21 3/4 in apart (1 3/4 in from each end of the leaf); the legs lie flat on the back of the leaf along the free edge, 1, 2 and 3 toward the
// closet (east), 4 toward the rear doors; 1 and 3 are in the row P.legIn from the free edge, 2 and 4 in the row P.legIn2. Same numbers as LEG_* and the cord in shelfdata.py. legXs gives the pins' x, legSpec the whole leg.
const LEGPIN = .5, LEGPAD = .375, LEGT = .75, LEGW = 1.5, LEGDIR = [1, 1, 1, -1], BRKSPAN = LEGW + .0625 + 2;   // BRKSPAN: a bracket of two pieces of 1 in angle (user, 2026-12-04), 3 9/16 in across the leaf, foot tip to foot tip (shelfdata.py BRK_SPAN_U);     // a 1x2 leg, 3/4 x 1 1/2 in (user, 2026-12-03); the pin is .5 below the leaf's back face (it was .45 with the 11/16 in leg); the foot's pad is 3/4 in across
const legXs = P => { const x0 = P.bedX0 + .125, k = (P.bedLen - .25 - 3.5) / 3; return [0, 1, 2, 3].map(i => x0 + 1.75 + i * k); };
function legSpec(P) {
  const pinZ = P.platform - .75 - LEGPIN, foot = Math.max(0, pinZ - P.legBar), reach = P.legBar + foot;      // pinZ: the pin's height with the leaf level; reach: from the pin to the pad
  return legXs(P).map((x, i) => { const u = i % 2 ? P.legIn2 : P.legIn, d = LEGDIR[i], e = x + d * (reach + LEGPAD); return { x, u, dir: d, reach, foot, pinZ, row: i % 2 ? 'B' : 'A', x0: Math.min(x, e) - LEGT / 2, x1: Math.max(x, e) + LEGT / 2 }; });
}
// the bed makes up in three moves (user, 2026-11-29: the hanging leaf is the design): the leaf, hanging down over the front of the couch from its hinge under the deck edge, swings up level with the deck (ang 0 hanging, pi/2 level),
// the four legs fold down out of it, then the back cushion comes off the wall and lies on it; the seat cushion stays on the deck
function bedState(s) {
  const ang = clamp(s / .5, 0, 1) * Math.PI / 2;
  return { ang, ext: Math.sin(ang), lift: Math.sin(ang * 2), legs: clamp((s - .5) / .22, 0, 1), back: Math.cos(clamp((s - .72) / .18, 0, 1) * Math.PI / 2), flat: clamp((s - .78) / .22, 0, 1) };
}
// the dinette makes up into a bed: the table lowers, the backrest cushions come off and lie on it
function dinState(s) { return { tbl: ease(clamp(s / .5, 0, 1)), back: 1 - ease(clamp((s - .15) / .4, 0, 1)), pil: clamp((s - .55) / .45, 0, 1) }; }
const MOVER_IDS = ['dc0', 'dc1', 'dc2', 'dc3', 'dc4', 'dc5', 'clo_dr', 'clo_hi', 'bed', 'dinette', 'flap', 'ledge', 'fridge'];
MOVER_IDS.forEach(ensure);
