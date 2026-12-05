/* ================= checks ================= */
function computeChecks(L, V) {
  const P = L.P, out = [], push = (lv, t) => out.push({ lv, t });
  const O = obstacles(L, V), O0 = obstacles(L, {});
  const lvA = v => v < 0 ? 'bad' : v < 12 ? 'bad' : v < 16 ? 'warn' : 'ok';
  // solid things that overlap (the same list that turns the dragged item red)
  L.coll.list.forEach(c => push('bad', c.msg));
  {
    const dirs = (dx, dz, dy) => [dx ? `${fmt(Math.abs(dx))} in toward the ${dx > 0 ? 'cab' : 'rear'}` : '', dz ? `${fmt(Math.abs(dz))} in ${dz > 0 ? 'up' : 'down'}` : '', dy ? `${fmt(Math.abs(dy))} in ${dy > 0 ? 'out from' : 'toward'} the wall` : ''].filter(Boolean).join(', ');
    const moved = L.parts.map(p => [p.n, p.dxk ? P[p.dxk] : 0, P[p.dzk]]).concat([].concat(P.nookOn ? [['the jar shelf in the nook', P.dxNook, P.dzNook]] : [], P.microOn ? [['the microwave and its shelf', P.dxMicro, P.dzMicro]] : []).concat(P.jugOn ? [['the drain jug', P.dxJug, P.dzJug, P.dyJug]] : []).concat(P.canOn ? [['the trash can and its pull-out', P.dxCan, P.dzCan, P.dyCan]] : []).concat(P.hookOn ? [['the dish towel hook', P.dxHook, P.dzHook]] : []).concat(P.chairOn ? [['the lawn chairs', P.dxChairs, P.dzChairs, P.dyChairs]] : [])).filter(m => m[1] || m[2] || m[3]);
    if (moved.length) push('ok', `Moved by hand from the planned spots: ${moved.map(m => cap(m[0]) + ' (' + dirs(m[1], m[2], m[3]) + ')').join('; ')}. The drawers are not resized when you move a shelf, so a shelf pushed into a drawer shows as an overlap. Double-click one in the drawing to put it back; "Reset to the current design" puts everything back.`);
  }
  if (!L.coll.list.length) push('ok', 'Nothing overlaps: the two water tanks, the drain jug, the trash can, the lawn chairs, the dish towel hook, the drawers, the shelves, the jar shelf and the microwave clear each other, the wheel well, the fridge, the counter and the cab wall, and the fan and air conditioner units clear each other.');
  // dinette
  const dspace = L.bB[1] - L.bA[0];
  if (L.spare < -0.01) push('bad', `The two benches and the table are ${fmt(-L.spare)} in too long for the dinette space (${fmt(dspace)} in from the closet to the cab wall).`);
  else push('ok', `Dinette fits: ${fmt(dspace)} in of space, ${L.spare < .01 ? 'none left over' : fmt(L.spare) + ' in left over'}.`);
  // walkway, everything closed
  const a0 = aisleMin(L, O0);
  if (a0.v < 1e8) push(a0.v < 0 ? 'bad' : lvA(a0.v), a0.v < 0 ? `${cap(a0.dn)} and ${a0.qn} overlap by ${fmt(-a0.v)} in at ${fmt(a0.x)} in from the back.` : `Narrowest walkway, everything closed: ${fmt(a0.v)} in at ${fmt(a0.x)} in from the back (${a0.dn} against ${a0.qn}).`);
  // walkway right now
  const anyOpen = Object.keys(V).some(k => V[k] > .02);
  if (anyOpen) {
    const a1 = aisleMin(L, O);
    // with the bed made up the space beside it is the bed, not a walkway (and it floats above the shower pan), so that is information, not a problem
    const bedUp = a1.dn === 'the bed (made up)', clo = a1.dn === 'the closet door' || a1.dn === 'the closet drawers (pulled out)', canOut = a1.qn === 'the trash can (pulled out)', gearOut = false;
    if (a1.v < 1e8) push(bedUp || clo || canOut || gearOut ? 'ok' : a1.v < 0 ? 'bad' : lvA(a1.v), a1.v < 0 && !canOut && !gearOut ? `Right now ${a1.dn} and ${a1.qn} overlap by ${fmt(-a1.v)} in at ${fmt(a1.x)} in from the back.` : `Narrowest walkway right now: ${a1.v < 0 ? 'none' : fmt(a1.v) + ' in'} at ${fmt(a1.x)} in from the back (${a1.dn} against ${a1.qn})${bedUp ? ': with the bed made up that is where you step onto it, not a walkway' : ''}${clo ? '; you said the open closet door is fine' : ''}${canOut ? ': you stand beside the pulled-out can to change the bag; nobody walks past while it is out' : ''}${gearOut ? ': the gear shelf is out only while you work on it; nobody walks past' : ''}.`);
  }
  // bed leaf (user, 2026-11-29: the hanging leaf is the design): it hangs from the underside of the deck's front edge and swings up level
  const LGS = legSpec(P), LEG = LGS[0].pinZ, LEGB = P.legBar, foot = LGS[0].foot, hangMax = P.platform - .75 - .25, legBad = [];   // the leg runs from its pin (.5 in under the back of the level leaf) to the floor: the wood is LEGB below the pin and the rest is the leveling foot; the hanging leaf can only be as long as its hinge is high, less 1/4 in
  for (let i = 0; i < 4; i++) for (let k = i + 1; k < 4; k++) if (Math.abs(LGS[i].u - LGS[k].u) < LEGW + .1) { const gap = Math.max(LGS[i].x0, LGS[k].x0) - Math.min(LGS[i].x1, LGS[k].x1); if (gap < 1 - .01) legBad.push(`folded legs ${i + 1} and ${k + 1} lie over each other (${gap < 0 ? 'overlapping by ' + fmt(-gap) : 'only ' + fmt(gap) + ' in apart'}): move one row in or out`); }
  LGS.forEach((l, i) => { if (l.x0 < P.bedX0 + .125 + .5 || l.x1 > P.bedX1 - .125 - .5) legBad.push(`folded leg ${i + 1} would stick out past the end of the leaf (it lies from ${fmt(l.x0)} to ${fmt(l.x1)} in along)`); });
  const corr = Math.abs(P.legIn2 - P.legIn) - BRKSPAN;   // the free strip between the feet of the two rows of brackets (each two pieces of angle, 3 9/16 in foot tip to foot tip), for the cords
  if (corr < .6 - .001) legBad.push(`only ${fmt(corr)} in is left between the feet of the two rows of leg brackets for the cords (about 5/8 in is needed)`);
  if (P.legIn - BRKSPAN / 2 < 1.5 - .001) legBad.push(`the feet of the row-1 brackets would reach ${fmt(P.legIn - BRKSPAN / 2)} in from the free edge (1 1/2 in is needed for the edge banding)`);
  push(P.bedBack > hangMax + .01 ? 'bad' : 'ok', `Bed (the hanging leaf): a ${fmt(P.bedBack)} x ${fmt(P.bedLen)} in leaf of 3/4 in plywood on five loose-pin hinges (so it lifts off) under the front edge of the deck (${fmt(P.platform - .75)} in up), screwed up into the hinge strip, the deck's 3/4 x ${fmt(P.hsW)} in hardwood front rim (user, 2026-11-30: a blocking strip for the hinges; it is let into the deck edge, glued edge to edge to the plywood, so the hinge line and the leaf length do not change; the rails and posts stand ${fmt(P.hsW)} in behind it so the hinge halves lie on bare strip${P.hsW < 1.45 ? '; PROBLEM: the strip is narrower than a hinge half, about 1 1/2 in' : ''}). By day it hangs down over the front of the couch and the gear box and stops ${fmt(Math.max(0, hangMax - P.bedBack) + .25)} in off the floor${P.bedBack > hangMax + .01 ? ` (PROBLEM: it is ${fmt(P.bedBack - hangMax)} in too long for the space under the deck: it can only be ${fmt(hangMax)} in)` : ''}; for the bed it swings up level with the deck (${fmt(P.platform)} in up) and the 4 pine legs (user, 2026-12-01: wood legs; they lie FLAT on the back of the leaf along the free edge and drop by gravity once it is level: 'go ahead and change the plan to this') drop to upright: each is a ${fmt(LEGB)} in pine leg (a 1x2, 3/4 x 1 1/2 in), on a bracket of two pieces of 1 in angle (user, 2026-12-04: feet outward, uprights 1 9/16 in apart, a pin bolt and a stop bolt through them) with its pin ${fmt(LEGPIN)} in under the leaf, so ${fmt(LEG)} in from pin to floor with a ${fmt(foot)} in leveling foot set once; legs 1, 2 and 3 fold toward the closet and leg 4 (at the closet end) toward the rear doors, ${fmt(LGS[1].x - LGS[0].x)} in apart; legs 1 and 3 land ${fmt(P.bedD + P.bedBack - P.legIn)} in out (${fmt(P.legIn)} in in from the free edge) and legs 2 and 4 land ${fmt(P.bedD + P.bedBack - P.legIn2)} in out. There are no slots in the leaf. While the leaf hangs the brackets' pins stand upright, so the legs cannot drop; one cord per leg runs from its foot through ring eyes in the strip between the two rows to the east end and back to one knob (pull it about 14 in and press the cord into a cam cleat to fold all four; lift the cord out of the cleat once the leaf is level and they drop: you only ever work at the east end, reaching under the free edge from the hallway next to the closet), the back cushion goes on it (${fmt(P.bedD)} + ${fmt(P.bedBack)} = ${fmt(P.bedD + P.bedBack)} in wide). The seat cushion sits on the deck the whole time: the seat is ${fmt(P.platform + P.mattress)} in by day and ${fmt(P.bedD - P.mattress)} in deep, and the bed is ${fmt(P.platform + P.mattress)} in at night. Put the legs down before anyone sits on the free edge: with the legs up it levers on the hinge screws.${legBad.length ? ' PROBLEM: ' + legBad.join('; ') + '.' : ''}`);
  {   // taking the couch out (user, 2026-11-29: 'Make the leaf lift off and add handholds'); 3/4 in plywood about 2.6 lb a sq ft, the leaf's four legs about 8 lb, the frame's rails about 14 lb (the hinges are about 2 lb and are left out)
    const sq = 2.6 / 144, lidA = L.gear ? (L.gear.lid.x1 - L.gear.lid.x0) * (L.gear.lid.y1 - L.gear.lid.y0) : 0, deckLb = (P.bedLen * P.bedD - lidA) * sq, leafLb = P.bedBack * (P.bedLen - .25) * sq + 8, frLb = 22;      // frLb: the frame, the posts, the legs, the strip and the ledges, my estimate; it was 14 with 3/4 in hardwood rails, the 2x4 pine rails (2026-12-02) weigh about 8 lb more
    
    push('ok', `Taking the couch out: the leaf lifts off first (five loose-pin hinges on two rods: loosen the collars, pull the long rod out toward the rear doors and the short rod out toward the closet, and lift it off its hinges; about ${Math.round(leafLb)} lb with its four legs), then the gear lid, then (after the back legs' wall screws are out) the frame and deck come out as one piece (about ${Math.round(deckLb + frLb)} lb without the lid and the leaf, two people: one hand in the handhold under your rear backboard (user, 2026-11-30: no hand slot in the deck; the half-moon backboard at the rear-door end of the couch is drawn, the handholds under it are not), the other in the opening the lid leaves). The only things holding it to the van are the back legs' wall screws (${L.cblk.length * L.cmod.legScrews} #8 x 3 in screws into the furring rails S1 and S2): unscrew them first (user, 2026-12-01), then lift; nothing is screwed to the cabinet or the closet. The ${fmt(P.bedLen)} in long piece goes out through the rear doors end first: its cross-section is only about ${fmt(P.bedD)} x ${fmt(P.platform)} in (${L.cmod && L.cmod.bb ? fmt(L.cmod.bb.z1) + ' in high at the middle of the backboard' : 'no backboard'}).`);
  }
  if (foot > 2) push('warn', `The legs need a ${fmt(foot)} in leveling foot at this couch height, which is more than the short foot (about 1 in) the plan has: use a longer leg (the param 'Folding leg') or a taller foot.`);
  // wall lean
  if (P.leanOn) {
    const z0 = Math.min(P.cabBot, P.cabBotC), cabNote = P.cabBotC !== P.cabBot ? `, the one over the couch from ${fmt(P.cabBotC)}` : '', z1 = P.cabToCeil ? L.cabTopWall : L.ceilF, l0 = L.leanAt(z0), l1 = L.leanAt(z1), wc = P.vanW - 2 * L.leanAt(P.ceil), d = Math.abs(wc - P.ceilW);
    push(L.leanK <= 0 ? 'warn' : 'ok', `Wall lean: from your two widths (${fmt(P.leanW1)} in at ${fmt(P.leanZ1)} up, ${fmt(P.leanW2)} in at ${fmt(P.leanZ2)} up) each wall is straight up to about ${fmt(L.leanStart)} in (${fmt(P.vanW)} wide), then leans in ${(L.leanK * 12).toFixed(2)} in per foot, ${(Math.atan(L.leanK) * 180 / Math.PI).toFixed(1)} degrees: ${fmt(L.leanAt(P.ceil))} in each side by the bare roof, so ${fmt(wc)} in wide at ${fmt(P.ceil)} up. ${d <= .75 ? `That matches the ${fmt(P.ceilW)} in flat roof.` : `The flat roof is set to ${fmt(P.ceilW)} in; the lean says ${fmt(wc)}.`}`);
    const bk = P.cabBackIn, mk = P.microIn, m0 = L.leanAt(L.microZ[0]), m1 = L.leanAt(L.microZ[1]), yf = bk + P.cabDepth, d0 = yf - Math.max(bk, l0), d1 = yf - Math.max(bk, l1), ang = Math.atan((Math.max(bk, l1) - Math.max(bk, l0)) / Math.max(.01, z1 - z0)) * 180 / Math.PI;
    if (bk <= .01) push('ok', `The driver side wall cabinets (${fmt(z0)} to ${fmt(z1)} in up${cabNote}) have open backs and sit against the leaning wall, so only their sides follow it: the wall is ${fmt(l0)} in in at the bottom of the cabinets and ${fmt(l1)} in at the top, so each side panel is ${fmt(d0)} in deep at the bottom and ${fmt(d1)} in at the top, the rear edge cut at about ${ang.toFixed(0)} degrees (${fmt(l1 - l0)} in over ${fmt(z1 - z0)} in); the front stays ${fmt(P.cabDepth)} in out from the widest wall line. The shelves and the top are ${fmt(d1)} in deep at the top. Scribe the sides to the real wall when you fit them.`);
    else push(bk < l1 - .01 ? 'bad' : 'ok', `The driver side wall cabinets (${fmt(z0)} to ${fmt(z1)} in up${cabNote}) have a solid back set in ${fmt(bk)} in from the wall: ${fmt(bk - l0)} in off the wall at the bottom and ${fmt(bk - l1)} in at the top${bk < l1 - .01 ? `: it would run into the wall by ${fmt(l1 - bk)} in` : ''}.`);
    if (P.closetOn) {
      const cz = L.closetTopWall, cl = L.leanAt(cz), st = Math.min(Math.max(L.leanStart, 0), cz), cAng = Math.atan(L.leanK) * 180 / Math.PI;
      push('ok', `The closet (${fmt(P.closetD)} deep, ${L.closetUp ? 'up to the plywood ceiling: ' + fmt(cz) + ' in tall at the wall and ' + fmt(L.closetTopF) + ' at its front, with its door ' + fmt(L.split) + ' to ' + fmt(L.cloDoorTop) + ' in up' : fmt(cz) + ' in tall'}) has an open back, so its sides follow the wall too: ${fmt(P.closetD)} deep up to ${fmt(st)} in, then the rear edge leans in at about ${cAng.toFixed(0)} degrees to ${fmt(P.closetD - cl)} deep at the top (${fmt(cl)} in less over the last ${fmt(cz - st)} in).`);
    }
    if (P.microOn) {
    const mAt = Math.abs(mk - m1) < .0625 ? 0 : mk - m1;
    push(mk < m1 - .0625 ? 'bad' : 'ok', `The microwave (${fmt(L.microZ[0])} to ${fmt(L.microZ[1])} in up) is on a wall that leans in ${fmt(m0)} in at its bottom and ${fmt(m1)} in at its top; its back is set in ${fmt(mk)} in, so it is ${fmt(mk - m0)} in off the wall at the bottom and ${fmt(mAt)} in at the top${mk < m1 - .0625 ? `: it would run into the wall by ${fmt(m1 - mk)} in` : ''}. A microwave has to sit level (its turntable and door seal are made for that), so it cannot lean with the wall: its back touches the wall at the top corner and leaves a ${fmt(m1 - m0)} in wedge behind its bottom (good for its vent and the cord). What follows the wall is everything built around it: the shelf, its side panels and any trim are cut to the same ${(Math.atan(L.leanK) * 180 / Math.PI).toFixed(0)} degree lean. The same wedge is behind the wall covering and the vertical planks.`);
    }
  }
  // rib marks on the bare roof: each rib is a band ribW wide; an opening has to sit in the clear space between two bands
  if (L.ribs.length) {
    const bands = L.ribBands, over = (a0, a1) => bands.map((b, i) => [b, i]).filter(([b]) => a0 < b[1] && a1 > b[0]).map(([b, i]) => L.ribs[i]);
    const gaps = []; let prev = 0; bands.forEach((b, i) => { gaps.push([prev, b[0], i === 0 ? 'behind the first rib' : `between ribs ${fmt(L.ribs[i - 1])} and ${fmt(L.ribs[i])}`]); prev = b[1]; }); gaps.push([prev, P.ceilLen, 'in front of the last rib']);
    const gdesc = gaps.map(g => `${fmt(g[1] - g[0])} ${g[2]}`).join('; ');
    const fits = (w, from, to) => gaps.filter(g => g[1] - g[0] >= w - .01 && (g[0] + g[1]) / 2 >= from && (g[0] + g[1]) / 2 <= to).map(g => `${fmt((g[0] + g[1]) / 2)} (${g[2]}, ${fmt(g[1] - g[0] - w)} to spare)`);
    const units = [[L.fan, 'fan', 0, P.panW], [L.ac, 'air conditioner', 40 - 6 + 0, 70 - 6]];
    const bad = units.filter(([c]) => over(c.x - c.w / 2, c.x + c.w / 2).length);
    const msgs = units.map(([c, nm, f0, f1]) => { const o = over(c.x - c.w / 2, c.x + c.w / 2); const ok = fits(c.w, f0, f1); return o.length ? `The ${nm} opening (${fmt(c.w)} wide at ${fmt(c.x)}, ${fmt(c.x - c.w / 2)} to ${fmt(c.x + c.w / 2)}) overlaps the rib at ${o.map(fmt).join(', ')}; a ${fmt(c.w)} in opening fits the clear space centered at ${ok.length ? ok.join(' or ') : 'nowhere in the places you want it (use a smaller opening, or frame the rib out)'}.` : `The ${nm} opening clears the ribs.`; });
    push(bad.length ? 'warn' : 'ok', `Roof ribs: ${L.ribs.length} marked, each ${fmt(P.ribW)} wide (${P.ribRef === 'center' ? 'positions are the middles' : P.ribRef === 'front' ? 'positions are the edge nearest the cab' : 'positions are the edge nearest the back'}); clear space: ${gdesc}. ${msgs.join(' ')}`);
  }
  // roof arc (ribs 75 1/2 at the wall, 80 in the middle)
  {
    const fW = P.roofWallH - L.lining, fM = L.roofZ(P.vanW / 2) - L.lining, sag = L.roofSag;
    push(L.ceilF > fW + .01 ? 'warn' : 'ok', `Roof: the ribs are ${fmt(P.roofWallH)} in up at the wall and ${fmt(P.roofMidH)} in in the middle, so the roof rises ${fmt(sag)} in across ${fmt(L.roofW)} in (an arc of about ${L.roofR > 1e8 ? 'infinite' : fmt(L.roofR)} in radius). ${L.lining > 0 ? `With the ${fmt(L.lining)} in covering the finished ceiling is ${fmt(fW)} in at the wall and ${fmt(fM)} in in the middle. ` : ''}${L.ceilF > fW + .01 ? `The wall cabinets${P.closetOn ? ' and the closet are' : ' are'} cut for a flat ${fmt(L.ceilF)} in ceiling, ${fmt(L.ceilF - fW)} in above the finished ceiling at the wall, so they are too tall by that much there (or the covering is thinner at the wall). ` : ''}The ceiling is drawn flat at ${fmt(P.ceil)} in in the side views; the cross-section shows the arc. ${fmt(P.plyT)} in plywood bends across this arc easily (the slats run along the van, so each one stays at one height).`);
    push('ok', `Roof stack at the openings: the ribs hang ${fmt(P.ribDepth)} in below the steel, so the outside of the roof is ${fmt(P.roofWallH + P.ribDepth)} in up at the wall and ${fmt(P.roofMidH + P.ribDepth)} in in the middle; from the outside of the steel to the finished ceiling is the ${fmt(P.ribDepth)} in rib depth${L.lining > 0 ? ` plus the ${fmt(L.lining)} in covering` : ''} = ${fmt(P.ribDepth + L.lining)} in, plus the steel skin itself (a few hundredths of an inch). That is the thickness the fan and the air conditioner mounting kits clamp across and have to be framed for; compare it with each manual's range (not found yet).`);
    // how far the roof falls below its highest point under the unit's base (the roof is an arc, highest in the middle of the van)
    const fall = c => { const h = c.u / 2, ys = [c.y - h, c.y, c.y + h].concat(Math.abs(P.vanW / 2 - c.y) < h ? [P.vanW / 2] : []), zs = ys.map(y => L.roofZ(y)); return Math.max(...zs) - Math.min(L.roofZ(c.y - h), L.roofZ(c.y + h)); };
    const under = (c, nm) => `${nm} (${fmt(c.y)} across): the roof tilts about ${L.roofTilt(c.y).toFixed(1)} degrees there and falls away ${fmt(fall(c))} in below its highest point across its ${fmt(c.u)} in base`;
    const worst = Math.max(fall(L.fan), fall(L.ac));
    push(worst > 2 ? 'warn' : 'ok', `Units on the curved roof: ${under(L.ac, 'air conditioner')}; ${under(L.fan, 'fan')}. A flat base on a tilted roof needs a curb or a shaped gasket to sit level and seal; check the manuals for the most curve each allows.`);
  }
  // wall covering: plywood sheets standing floor to ceiling on the furring rails, both side walls
  if (P.wallOn) {
    const P0sub = P.wallSub, len = P.cab + 6, h = L.ceilF, door = P.doorX + P.slideW > len ? 0 : P.slideW * P.slideH, area = (2 * len * h - door) / 144, wt = area * P.wallT / 12 * P.wallDens;
    const tall = P.sheetH >= h, sheetsD = Math.ceil(len / P.sheetW), sheetsP = Math.ceil((P.doorX + 6) / P.sheetW), sheets = sheetsD + sheetsP;
    const gaps = FURR.slice(1).map((z, i) => z - FURR[i]), maxGap = Math.max(...gaps), clear = gaps.map(g => g - STRIP_W), maxClear = Math.max(...clear), minClear = Math.min(...clear);
    const dEd = FURR_D.map((z, i) => [z - FURR_DW[i] / 2, z + FURR_DW[i] / 2]), dClear = dEd.slice(1).map((e, i) => Math.max(0, e[0] - dEd[i][1])), dMax = Math.max(...dClear);   // the driver wall as built: S7 is 57 to 63 up and overlaps S6
    push(tall ? 'ok' : 'warn', `Wall covering: ${fmt(P.wallT)} in plywood on both side walls (${area.toFixed(0)} sq ft after the sliding door opening) takes about ${sheets} sheets of ${fmt(P.sheetW)} x ${fmt(P.sheetH)} in standing floor to ceiling (${sheetsD} on the driver side, ${sheetsP} on the passenger side; the pieces over the door and past it come out of the offcuts)${tall ? '' : `; the sheets are shorter than the ${fmt(h)} in wall, so there would be a horizontal joint`}. It weighs about ${Math.round(wt)} lb (more with adhesive and screws).`);
    push(Math.max(maxClear, dMax) <= P.wallSpan ? 'ok' : 'warn', `The furring rails are 1x4 boards laid flat (3/4 x ${fmt(STRIP_W)} in) with their centers at 3, 12, 21 1/4, 30 1/4, 43 1/2, 57 1/4, 66, 76 3/4 in up (the passenger wall, and the plan for the driver wall): at most ${fmt(maxGap)} in apart center to center, which leaves ${fmt(minClear)} to ${fmt(maxClear)} in of bare wall between them, ${maxClear <= P.wallSpan ? 'within' : 'more than'} the ${fmt(P.wallSpan)} in the covering may span. The driver wall is as built (user, 2026-11-29): S7 is one wide rail from ${fmt(dEd[6][0])} to ${fmt(dEd[6][1])} in up, ${fmt(FURR_DW[6])} wide, overlapping the top ${fmt(dEd[5][1] - dEd[6][0])} in of S6, so the bare wall above it, ${fmt(dEd[6][1])} to ${fmt(dEd[7][0])} in up, is ${fmt(dMax)} in, ${dMax <= P.wallSpan ? 'within' : 'more than'} the span. Glue to every furring rail and put a screw with a finish washer (so the head does not pull through) about every 8 in along the furring rails, near the edges first; leave 1/16 in between sheets, and cover the corners and the cut plywood edges with trim or edge banding (the Walls page of the build guide has the list). ${P0sub ? `It takes ${fmt(P.wallT)} in off each side, so the inside width is ${fmt(P.vanW)} in (bare ${fmt(P.vanW + 2 * P.wallT)}) and every aisle is ${fmt(2 * P.wallT)} in narrower.` : `The ${fmt(P.vanW)} in inside width is taken as already measured to the covered wall, so nothing is subtracted.`}`);
  }
  // ceiling covering
  if (P.liningOn) {
    const area = P.ceilLen * P.ceilW, n = L.nSlats, out = L.slatOut.size, nEff = n - out, used = n * P.slatW + Math.max(0, n - 1) * P.slatGap, margin = (P.ceilW - used) / 2;
    const sheets = Math.ceil(area / 4608), stockIn = [96, 120, 144, 168, 192].find(v => v >= L.slatLen), pieces = Math.ceil(P.ceilLen / L.slatLen) * nEff;
    const wPly = area * P.plyT * .02, wSlat = (P.cabToCeil ? L.slatNeed : nEff * P.ceilLen) * P.slatW * P.slatT * P.slatDens / 1728, wTot = wPly + wSlat;
    push('ok', `Ceiling covering: the ${P.blkOn ? fmt(P.blkT) + ' in furring strips, the ' : ''}${fmt(P.plyT)} in plywood and ${fmt(P.slatT)} in slats take ${fmt(L.lining)} in (from the bottoms of the ribs), so the finished ceiling is ${fmt(L.ceilF)} in (bare ${fmt(P.ceil)}); the wall cabinets reach ${P.cabToCeil ? 'the plywood (' + fmt(L.cabTopF) + ' in up at their fronts, ' + fmt(L.cabTopWall) + ' at the wall)' : 'the finished ceiling at the wall'}${P.closetOn ? ` and the closet ${L.closetUp ? 'too (' + fmt(L.closetTopF) + ' in up at its front)' : fmt(L.ceilF)}` : ''}${P.cabToCeil ? '' : ' (they stop at the new ceiling)'}.`);
    push(stockIn ? 'ok' : 'warn', `${fmt(P.ceilLen)} x ${fmt(P.ceilW)} in of ceiling (${(area / 144).toFixed(0)} sq ft) takes at least ${sheets} sheets of ${fmt(P.plyT)} in plywood (4 x 8 ft, laid long way) and ${nEff} slats${P.cabToCeil ? ' (' + L.slatFull + ' full length, ' + (L.slatCutDown - L.slatStubs) + ' with a gap where the closet stands, ' + L.slatStubs + ' only 6 in stubs at the rear doors: the cabinets and the closet reach the plywood, so about ' + fmt(L.slatNeed / 12) + ' ft of slats are needed, not ' + fmt(nEff * P.ceilLen / 12) + ')' : ''} ${fmt(P.slatW)} x ${fmt(P.slatT)} x ${fmt(L.slatLen)} in with ${fmt(P.slatGap)} in gaps (${fmt(margin)} in left at each side)${L.slatLen >= P.ceilLen ? ` and no joints; a ${fmt(L.slatLen)} in slat needs ${stockIn ? (stockIn / 12) + ' ft stock, ' + fmt(stockIn - L.slatLen) + ' in of waste each' : 'stock longer than 16 ft, which is not sold, so it must be joined'}` : `; ${pieces} pieces in all`}.`);
    push(wTot > 150 ? 'warn' : 'ok', `The covering weighs about ${Math.round(wTot)} lb (plywood about ${Math.round(wPly)}, ${slatWood(P)} slats about ${Math.round(wSlat)} at ${fmt(P.slatDens)} lb per cu ft, pine would be about ${Math.round(wSlat * 28 / P.slatDens)}), plus glue and screws, all above head height.${L.blocks.length ? ` The six furring strips (${fmt(P.blkT)} x ${fmt(P.blkW)} in, ${L.blocks.length} of them, about ${Math.round(L.blocks.reduce((s, b) => s + b.pieces.reduce((u, p) => u + p[1] - p[0], 0), 0) * P.blkT * P.blkW * 34 / 1728)} lb of plywood strips) are screwed to the ribs and carry the plywood, screws about every 8 in; their joints are on the middle of ribs ${L.blocks[0].pieces.slice(1).map(p => fmt(p[0])).join(' and ')} in from the rear doors, the plywood seams across the van are on the middle of ribs ${L.plyX.map(fmt).join(' and ')}, so the two never meet; the pieces are ${L.blocks[0].pieces.map(p => fmt(p[1] - p[0])).join(', ')} in long (each strip is ${L.blocks[0].pieces.length} pieces, ${L.blocks[0].pieces.every(p => p[1] - p[0] <= 96) ? 'all within an 8 ft stick' : 'one is longer than an 8 ft stick'}).` : ''}`);
  }
  {
    const fit = P.lightD <= P.slatW + .01 || !P.liningOn;
    let holeBad = false, holeTxt = '';
    if (P.liningOn && P.lightN > 0 && L.lights.length) {
      const ribClr = l => Math.min(99, ...L.ribBands.map(b => Math.max(b[0] - (l.x + P.lightHole / 2), (l.x - P.lightHole / 2) - b[1]))), minClr = Math.min(...L.lights.map(ribClr));
      const seamHit = L.lights.filter(l => L.plyX.some(sx => Math.abs(l.x - sx) < P.lightHole / 2 + .25) || Math.abs(l.y - (L.ceilOff + 48)) < P.lightHole / 2 + .25);
      holeBad = minClr < .5 || seamHit.length > 0;
      holeTxt = ` The ${fmt(P.lightHole)} in holes are at least ${fmt(Math.max(0, minClr))} in from a rib edge${minClr < .5 ? ' (too close: the spring clips open behind the plywood and need room)' : ''}${seamHit.length ? `, but ${seamHit.length} of them sit on a plywood seam (the seams are at ${L.plyX.map(fmt).join(' and ')} in from the rear doors and 48 in across): move the seam or the light` : ', and none crosses a plywood seam (the cross seams are on the middle of ribs, at ' + (L.plyX.length ? L.plyX.map(fmt).join(' and ') : '--') + ' in from the rear doors, and the long seam is 48 in from the driver-side edge)'}.`;
    }
    if (P.lightN > 0 && P.lightSpots && L.lights.length) push(fit && !holeBad ? 'ok' : 'warn', `Ceiling lights: ${L.lights.length} round light${L.lights.length > 1 ? 's' : ''}, ${fmt(P.lightD)} in across, at their places only: over the shower, over the countertop and sink together, and two in the center row (${L.lights.map(l => fmt(l.x) + ' in from the rear-door edge, ' + fmt(l.y) + ' across from the driver wall').join('; ')}). Each is centered on a slat, which is cut away ${fmt(P.lightGap)} in there so the puck clips into the ${fmt(P.plyT)} in plywood alone (a ${fmt(P.lightHole)} in hole; the slat and plywood together, ${fmt(P.plyT + P.slatT)} in, are too thick for its clips), and is kept 2 in clear of a rib so the hole and the clips miss it (the center-row ones were asked for at ${fmt(P.lightC1)} and ${fmt(P.lightC2)}). The one over the shower must be wet rated (IP65). The two in the center row share one switch on the passenger wall, just rear of the sink.${holeTxt}`);
    if (P.lightN > 0 && !P.lightSpots) push(fit && !holeBad ? 'ok' : 'warn', `Ceiling lights: ${L.lights.length} round lights ${fmt(P.lightD)} in across in ${Math.max(1, Math.round(P.lightRows))} row${P.lightRows > 1 ? 's' : ''} (${L.lights.map(l => fmt(l.x)).filter((v, i, a) => a.indexOf(v) === i).join(', ')} in from the back; rows ${L.chanY.length ? L.chanY.map(fmt).join(' and ') : '--'} in from the driver wall), each centered on a ${fmt(P.slatW)} in slat${P.liningOn ? ` (${fmt((P.slatW - P.lightD) / 2)} in to spare each side of the flange), with the slat cut away ${fmt(P.lightGap)} in at the light so the puck clips into the ${fmt(P.plyT)} in plywood alone${fit ? '' : `; the lights are wider than the slat (${fmt(P.slatW)} in): use a smaller light or wider slats`}${P.lightGap < P.lightD + .1 ? `; the cut (${fmt(P.lightGap)} in) is not longer than the flange (${fmt(P.lightD)} in), so the slat ends would touch it` : ''}` : ''}. The hole in the ${fmt(P.plyT)} in plywood is ${fmt(P.lightHole)} in; the puck is 1/2 in thick, so its face sits about ${fmt(P.slatT - .125)} in behind the slat faces.${holeTxt}`);
    const outside = c => c.x - c.w / 2 < 0 || c.x + c.w / 2 > P.ceilLen || c.y - c.w / 2 < L.ceilOff || c.y + c.w / 2 > L.ceilOff + P.ceilW;
    const over = (a, b) => Math.abs(a.x - b.x) < (a.w + b.w) / 2 && Math.abs(a.y - b.y) < (a.w + b.w) / 2;
    const near = c => L.lights.filter(l => { const dx = Math.max(Math.abs(l.x - c.x) - c.w / 2, 0), dy = Math.max(Math.abs(l.y - c.y) - c.w / 2, 0); return Math.hypot(dx, dy) < P.lightD / 2 + 2; }).length;
    const panY = P.vanW - P.panD, onBath = L.fan.x >= 0 && L.fan.x <= P.panW && L.fan.y >= panY - .01, overhang = Math.max(0, panY - (L.fan.y - L.fan.w / 2), L.fan.x + L.fan.w / 2 - P.panW, -(L.fan.x - L.fan.w / 2));
    const prob = [];
    if (outside(L.fan) || outside(L.ac)) prob.push('a cutout reaches past the ceiling being covered');
    if (over(L.fan, L.ac)) prob.push('the fan and A/C cutouts overlap');
    if (near(L.fan) + near(L.ac) > 0) prob.push(`${near(L.fan) + near(L.ac)} light${near(L.fan) + near(L.ac) === 1 ? ' is' : 's are'} within 2 in of a cutout`);
    [[L.ac, 'air conditioner'], [L.fan, 'fan']].forEach(([c, nm]) => { const h = c.u / 2; if (c.x - h < 0 || c.x + h > P.ceilLen || c.y - h < L.ceilOff || c.y + h > L.ceilOff + P.ceilW) prob.push(`the ${fmt(c.u)} in ${nm} unit does not fit on the flat part of the roof (${fmt(P.ceilW)} wide)`); });
    if (Math.abs(L.ac.x - L.fan.x) < (L.ac.u + L.fan.u) / 2 && Math.abs(L.ac.y - L.fan.y) < (L.ac.u + L.fan.u) / 2) prob.push('the fan unit and the air conditioner unit overlap on the roof');
    push(prob.length ? 'warn' : 'ok', `Cutouts: roof fan ${fmt(L.fan.w)} x ${fmt(L.fan.w)} in at ${fmt(L.fan.x)} in from the back and ${fmt(L.fan.y)} across from the driver wall (${onBath ? `its center is over the wet bath${overhang > .1 ? `, with ${fmt(overhang)} in of the opening past the pan edge` : ''}` : 'in the middle of the van, not over the wet bath, as you decided'}), and air conditioning ${fmt(L.ac.w)} x ${fmt(L.ac.w)} in at ${fmt(L.ac.x)} and ${fmt(L.ac.y)}. They go through the plywood and the slats${P.liningOn ? `, so the fan cuts ${L.slatsCut(L.fan)} slats and the A/C cuts ${L.slatsCut(L.ac)} (each cut slat becomes two pieces, ending at a framed curb)` : ''}.${prob.length ? ' Problem: ' + prob.join('; ') + '.' : ''} The air conditioner is the OutEquip 12 V cooling-only rooftop unit (white, non-ducted): 28.3 x 28.3 in on the roof, 6.3 in tall, 45 lb on the listing (the maker's sheet says 33 lb), a roof opening of at least 14.1 x 13.7 in (drawn at 14 1/4) and an indoor panel up to 14.5 x 10 in; the fan is the 2012 F36AR exhaust fan (white, 12 V DC): 17.7 x 17.7 in on the roof, 6.4 in tall, cutout 356 x 356 mm, which is 14.02 in (drawn 14 x 14). Both openings need a frame between the roof bows.`);
  }
  // dinette bed
  const dbw = Math.min(P.benchD, P.tableD), dbl = L.bB[1] - L.bA[0], cover = Math.min(100, 2 * P.benchLen * (P.backH - P.seatH) / Math.max(1, L.tableLen * P.tableD) * 100);
  push('ok', `Dinette bed: ${fmt(dbl)} x ${fmt(dbw)} in with its top at ${fmt(P.seatH)} in: the table lowers to ${fmt(L.tableLow)} in and the two backrest cushions (${fmt(P.pillowT)} thick) lie on it so all three sections are level.${dbl < 72 ? ` It is ${fmt(72 - dbl)} in short of a 72 in adult bed, so it suits a child or a guest who curls up; you said that size is fine.` : ''}`);
  if (L.tableLen > 0) push(cover < 98 ? 'warn' : 'ok', `The two backrest cushions (${fmt(P.benchLen)} x ${fmt(P.backH - P.seatH)} in each) cover ${Math.round(cover)}% of the lowered table (${fmt(L.tableLen)} x ${fmt(P.tableD)} in)${cover < 98 ? '; add a filler cushion or a thicker table pad' : ''}.`);
  if (P.tableD < P.benchD - .01) push('warn', `The table (${fmt(P.tableD)} deep) is shallower than the benches (${fmt(P.benchD)}), so the dinette bed has a ${fmt(P.benchD - P.tableD)} in notch along its edge.`);
  if (L.walls.length) {
    const w = id => L.walls.find(a => a.id === id);
    push('ok', `Floor-to-ceiling walls (${fmt(P.fwT)} in thick, their tops follow the arched ceiling): two behind the dinette backs, ${fmt(P.benchD)} in out from the driver wall, one at the closet's cab-side end (${fmt(w('W1').x0)} to ${fmt(w('W1').x1)} in, inside the closet's width) and one behind the driver seat (${fmt(w('W2').x0)} to ${fmt(w('W2').x1)} in, its face at the cab wall mark); and one on the counter side of the fridge (${fmt(w('W4').x0)} to ${fmt(w('W4').x1)} in, ${fmt(w('W4').d)} out, which is the end panel of the counter cabinet). The shower side of the fridge has a wall too: W5 (${w('W5') ? fmt(w('W5').x0) + ' to ' + fmt(w('W5').x1) + ' in, ' + fmt(w('W5').d) + ' out, the cab end of the stall, taken out of the fridge bay' : 'off'}), so the stall has curtains only on its rear end and its front. It replaces the cab-end curtain, and the fridge's side stands against it (the fridge bay is wider than the fridge, so the wall's 3/4 in comes out of the gap beside it). Nothing else moves: the shelves under the back-side drawers start 3/4 in later to meet the cabinet end panel. The one behind the driver seat is the only one drawn past a measured mark (the cab wall, which you said could be off by 2 to 4 in).`);
  }
  push(P.cabBot - P.seatH < 24 ? 'warn' : 'ok', `${fmt(P.cabBot - P.seatH)} in between the dinette bed and the wall cabinets.`);
  // closet doors fully open
  if (P.closetOn) {
  const hx = P.hinge === 'rear' ? L.c0 + 0.125 : L.c1 - 0.125, wC = P.closetW - 0.25;
  const O1 = obstacles(L, { clo_hi: 1 }), hits = doorHits(L, O1), r1 = aisleAt(L, O1, hx);
  const sw = wC * Math.sin(P.openAng * Math.PI / 180);
  if (hits.length) push('bad', `Closet doors opened to ${P.openAng} degrees run into ${[...new Set(hits)].join(' and ')}. Open them less, or use a bi-fold or flip-up door.`);
  else push('ok', `Closet doors open to ${P.openAng} degrees stick out ${fmt(sw)} in${r1.dm > 0 && r1.qm > 0 ? `, leaving ${fmt(r1.v)} in of walkway beside them` : ''}${r1.v < 10 ? '; you said the open closet door is fine' : ''}.`);
  if (P.closetOn) {
    const Od = obstacles(L, { clo_dr: 1 }), rd = aisleAt(L, Od, (L.c0 + L.c1) / 2), tall = L.cloDoorTop - L.split;
    push(L.hangBot < 6 || L.drawTop < 8 ? 'bad' : 'ok', `Closet: the clothes hang from the rod at ${fmt(P.rodHi)} in up (a garment's shoulder is ${fmt(P.hangDrop)} in below it), so a ${fmt(P.cloLen)} in garment reaches down to ${fmt(L.hangBot)} in; the ${L.cloDr.length} drawers fill the space under it, from 1 to ${fmt(L.drawTop)} in up (${fmt(P.cloClear)} in under the longest garment): each ${fmt(L.cloDrH)} tall x ${fmt(L.cloDrW)} wide x ${fmt(P.cloDrawD)} deep inside (the closet is about ${fmt(P.closetW - 1.5)} clear across after its two side panels, less 1 in for the slides). The one door above them is ${fmt(P.closetW - .25)} x ${fmt(tall)}, and the rod has about ${fmt(L.ceilF - P.rodHi)} in over it to the ceiling. Pulled out all the way (${fmt(L.cloPull)} in) a drawer leaves ${fmt(Math.max(0, rd.v))} in of the aisle across from the closet${rd.v < 10 ? '; you said that is understood: nobody passes while a drawer is open' : ''}.`);
  }
  }
  // bed out and the shower
  const Ob = obstacles(L, { bed: 1 });
  const xs = Math.min(14, P.panW - 2), rb = aisleAt(L, Ob, xs);
  if (rb.v < 0) push('ok', `With the bed made up (${fmt(P.bedD + P.bedBack)} in) it floats above the shower pan, so they overlap by ${fmt(-rb.v)} in in the drawing; you said that does not matter (the shower is fixed and does not tip).`);
  else push('ok', `Bed made up (${fmt(P.bedD + P.bedBack)} in) leaves ${fmt(rb.v)} in in front of the shower pan.`);
  { const legY = P.bedD + P.bedBack - P.legIn, panEdge = P.vanW - P.panD, legX = 1; // the end leg at 1 in from the rear is across from the pan (the pan is panW long)
    push('ok', panEdge - legY >= 0 ? `The leg at the rear end of the leaf lands ${fmt(legY)} in out from the wall, ${fmt(panEdge - legY)} in short of the shower pan's front edge (${fmt(panEdge)} in) ; the leaf edge hangs ${fmt(Math.max(0, P.bedD + P.bedBack - panEdge))} in over the pan when it is swung up.` : `The leg at the rear end of the leaf lands ${fmt(legY)} in out from the wall, ${fmt(-(panEdge - legY))} in over the shower pan (its front edge is at ${fmt(panEdge)} in), so the leaf overlaps it there; you said the bed floats above the shower pan and the leg sits in front of it, so that does not matter.`); }
  // fold-out table
  const reach = L.sinkE + L.flapLen, left = P.cab - reach;
  if (left < -0.01) push('bad', `The fold-out table (${fmt(L.flapLen)} long) runs ${fmt(-left)} in past the cab wall.`);
  else push(left < .5 ? 'warn' : 'ok', `Fold-out table: ${fmt(L.flapLen)} long, reaching ${fmt(reach)} in from the back, ${fmt(left)} in short of the cab wall. Open, it closes off the sliding door entry (${fmt(L.entry)} in).`);
  const fold = P.flapH - (L.flapLen - .75);
  if (fold < 0) push('warn', `Folded down, the fold-out table (${fmt(L.flapLen)} long) is longer than its hinge height (${fmt(P.flapH)}) and would touch the floor by ${fmt(-fold)} in.`);
  const rF = aisleAt(L, obstacles(L, { flap: 1 }), L.sinkE + 1);
  if (rF.dm > 0 && rF.qm > 0 && rF.v < 14) push(rF.v < 8 ? 'bad' : 'warn', `With the fold-out table open only ${fmt(rF.v)} in is left between it and the ${rF.dn}.`);
  // foot ledge
  const lclr = P.flapH - .75 - P.ledgeH;
  if (P.ledgeH - .75 + L.ledgeTot > P.flapH + .01 && P.ledgeH - .75 + L.ledgeTot <= P.counterH - 1) push('warn', `Folded up, the ${fmt(L.ledgeTot)} in foot ledge reaches ${fmt(P.ledgeH - .75 + L.ledgeTot)} in up, ${fmt(P.ledgeH - .75 + L.ledgeTot - P.flapH)} in above the fold-out table's hinge (${fmt(P.flapH)} in), so that much of it shows above the folded-down table; shorten the ledge, set the foot platform nearer, or lower the ledge.`);
  if (L.ledgeTot > L.flapLen + .01) push('warn', `The foot ledge (${fmt(L.ledgeTot)} long) is longer than the fold-out table (${fmt(L.flapLen)}).`);
  else if (P.ledgeH - .75 + L.ledgeTot > P.counterH - 1) push('warn', `Folded up, the foot ledge (${fmt(P.ledgeH - .75 + L.ledgeTot)} in up) is taller than the cabinet end (${fmt(P.counterH)}).`);
  else push(lclr < 16 ? 'warn' : 'ok', `Foot ledge: a ${fmt(L.ledgeTot)} x ${fmt(P.sinkD)} in plate hinged on the cabinet end${P.ledgeOff > 0 ? `, with the ${fmt(P.ledgeLen)} in foot platform starting ${fmt(P.ledgeOff)} in from the end` : ''}, its outer edge ${fmt(L.ledgeTot)} in from the end (${fmt(L.sinkE)} to ${fmt(L.sinkE + L.ledgeTot)} in from the back). Its top is ${fmt(P.ledgeH)} in up and ${fmt(lclr)} in under the table${lclr < 16 ? ' (tight for knees)' : ''}; folded up it stands ${fmt(L.ledgeTot)} in tall in the end panel recess. The cab passenger seat is ${fmt(P.cabSeatH)} in up (see the next line). The cabinet base is full, so it folds up into the end panel.`);
  {
    const gap = P.flapH - P.cabSeatH, below = P.cabSeatH - P.ledgeH, swR = Math.hypot(P.cabSeatW / 2, P.cabSeatD / 2), swIn = swR - (P.cabSeatD / 2 - P.cabSeatOut), swFwd = swR - (P.cabSeatD / 2 + P.cabSeatFwd);
    push(gap < 9 || gap > 13 || P.cab - P.cabSeatOut - L.sinkE - L.flapLen < .5 ? 'warn' : 'ok', `Cab passenger seat: ${fmt(P.cabSeatH)} in up, so the fold-out table is ${fmt(gap)} in above the seat cushion (a dining table is usually about 11 to 12 in above its seat) and the foot ledge (${fmt(P.ledgeH)} in up) is ${fmt(below)} in below the seat. The seat sticks out ${fmt(P.cabSeatOut)} in past the cab wall, so at seat height the living area ends at ${fmt(P.cab - P.cabSeatOut)} in: the open table (to ${fmt(L.sinkE + L.flapLen)} in) leaves ${fmt(P.cab - P.cabSeatOut - L.sinkE - L.flapLen)} in to the seat and the entry is ${fmt(P.cab - P.cabSeatOut - L.sinkE)} in clear there. The seat back does not stick out; the seat is on a swivel. Swivel: the ${fmt(P.cabSeatW)} x ${fmt(P.cabSeatD)} in cushion turns about its pivot (at the middle of the cushion), so its corners sweep a circle ${fmt(swR)} in in radius; in the rearmost position they reach ${fmt(Math.max(0, swIn))} in past the cab wall into the living area (to ${fmt(P.cab - Math.max(0, swIn))} in) as it turns. At 17 in up the cushion passes under the table (${fmt(P.flapH - .75)} in up underneath) and over the foot ledge (${fmt(P.ledgeH)} in up), so the turn is clear of both. Turned in its rearmost position the corners reach into the entry, leaving ${fmt(P.cab - Math.max(0, swIn) - L.sinkE)} in to the sink cabinet end. Pulled all the way forward (the cushion rear edge ${fmt(P.cabSeatFwd)} in in front of the cab wall) the corners reach ${fmt(Math.abs(swFwd))} in ${swFwd > 0 ? 'past the cab wall into the living area' : 'short of the cab wall, so the turn does not enter the living area at all'}: slide the seat forward before turning it.`);
  }
  // tanks: the sink cabinet is open to the area beside it, so the fresh tank runs out of it; the hot tank is on a shelf over the wheel well with clear space each side
  {
    const wellEnd = P.hotShelf > .5 ? L.fr[1] : 76, gapL = L.hotX[0] - wellEnd, gapR = L.tankX[0] - L.hotX[1], hotTop = P.hotShelf + P.hotH, gal = (L.tankLen * P.tankD * P.tankH / 231).toFixed(1);
    const dAt = x => x <= L.angS ? P.cabD : Math.max(P.sinkD, P.cabD - L.slope * (x - L.angS)), room = Math.min(dAt(L.hotX[0]), dAt(L.hotX[1])) - .75 - P.hotBack - P.hotD;
    const dTk = Math.min(dAt(L.tankX[0]), dAt(L.tankX[1]));   // the cabinet is shallowest at the sink end of the tank
    if (dTk - .75 - P.tankBack - P.tankD < -.0625) {
      const dEnd = dTk - .75, xs = L.slope > 0 ? Math.max(L.angS, L.angS + (P.cabD - .75 - P.tankBack - P.tankD) / L.slope) : L.angS;
      push('bad', `The fresh water tank (${fmt(L.tankLen)} x ${fmt(P.tankD)} x ${fmt(P.tankH)} in, about ${gal} gal) is deeper than the cabinet it sits in: inside the door the cabinet is ${fmt(dEnd)} in clear at the sink end (${fmt(dEnd + .75)} in deep with the 3/4 in door), so the tank (${fmt(P.tankBack)} in from the wall, ${fmt(P.tankD)} deep) sticks out ${fmt(P.tankBack + P.tankD - dEnd)} in past the door line there (from about ${fmt(xs)} in on the angled front to its end at ${fmt(L.tankX[1])} in). To fit: a shallower tank, a deeper cabinet at the sink end (Sink end depth), or let the tank stand under the angled front only (it is ${fmt(dAt(L.angS) - .75)} in clear at ${fmt(L.angS)} in, ${fmt(dAt(L.sinkS) - .75)} in at ${fmt(L.sinkS)} in).`);
    }
    else push('ok', `Fresh water tank: ${fmt(L.tankLen)} x ${fmt(P.tankD)} x ${fmt(P.tankH)} in ${P.tankLift > .01 ? fmt(P.tankLift) + ' in off the floor' : 'on the floor'} (${fmt(L.tankX[0])} to ${fmt(L.tankX[1])} in), about ${gal} gal; it sits at the sink end against the cab-side end panel (partly in the open area beside the sink cabinet), and ${fmt(dTk - .75 - P.tankBack - P.tankD)} in of cabinet depth is left in front of it. Full, it holds about ${Math.round(L.tankLen * P.tankD * P.tankH / 231 * 8.34)} lb of water; with the ${L.hotGal.toFixed(1)} gal hot tank the water on the passenger side weighs about ${Math.round(L.tankLen * P.tankD * P.tankH / 231 * 8.34 + L.hotGal * 8.34)} lb (${Math.round(L.tankLen * P.tankD * P.tankH / 231 * 8.34 + L.hotGal * 8.34 + P.hotEmptyLb)} lb with the ${fmt(P.hotEmptyLb)} lb heater), plus the fresh tank itself${L.jug ? ` and up to ${Math.round(P.jugGal * 8.34)} lb of grey water in the drain jug when it is full` : ''}.`);
    if (L.jug) {
      // there is no sink pipe: the sink drains into a jug standing on top of the fresh tank under the sink
      const j = L.jug, under = P.counterH - P.sinkBowlD, room = under - j.z0, spare = room - P.jugH, fullLb = P.jugGal * 8.34, doorGap = (P.sinkD - .75) - j.y1;
      push(spare >= 0 && spare < .5 ? 'warn' : 'ok', `Drain jug: ${fmt(P.jugH)} tall x ${fmt(P.jugD)} across (a 5 gallon water bottle is about 19 1/2 x 10 3/4; ${fmt(P.jugGal)} gal), standing on the fresh tank under the sink at ${fmt(j.x0)} to ${fmt(j.x1)} in from the back, ${fmt(j.y0)} to ${fmt(j.y1)} in out from the wall (${fmt(Math.max(0, doorGap))} in behind the cabinet door). Its top is ${fmt(j.z1)} in up and the underside of the sink ${fmt(under)} in, so ${spare >= 0 ? `${fmt(spare)} in is left above it` : `it is ${fmt(-spare)} in too tall`} (the sink depth, ${fmt(P.sinkBowlD)} in, is a guess until the sink is chosen). ${spare >= 0 && spare < 3 ? 'That is too little to lift it straight up off the drain hose, so pull the hose out of the neck first, then slide the bottle forward out of the cabinet. ' : ''}A 5 gallon bottle's neck is only about 2 1/8 in across (55 mm), so the drain hose goes into a small opening, and the bottle needs a vent so air can leave as it fills. Full it weighs about ${Math.round(fullLb)} lb of water, resting on top of the fresh water tank, so put a flat board under it if the tank top is not flat.`);
    }
    if (hotTop > P.counterH - 2) push('bad', `The hot water tank top (${fmt(hotTop)} in) is up against the counter (${fmt(P.counterH)} in).`);
    else if (P.hotShelf < 7.5 && gapL < -.01) push('bad', `The hot water tank starts at ${fmt(L.hotX[0])} in, over the wheel well (7 1/2 in tall, to 76 in at the wall); raise it onto a shelf or move it toward the sink.`);
    else if (P.hotShelf <= 10 && gapR < -.01) push('bad', `The hot water tank (${fmt(L.hotX[0])} to ${fmt(L.hotX[1])} in) runs into the fresh water tank (from ${fmt(L.tankX[0])} in).`);
    else if (room < -.0625) push('bad', `The hot water tank (${fmt(P.hotD)} deep, with ${fmt(P.hotBack)} in behind it for the fittings and the relief valve, which are at its back, so its front is ${fmt(P.hotBack + P.hotD)} in from the wall) sticks out past where the cabinet door goes by ${fmt(-room)} in at its sink end (the angled front makes the cabinet shallower there, ${fmt(room + P.hotBack + P.hotD)} in clear inside the door). To fit: slide the tank back toward the drawers, use less space behind it, notch the door at that corner, or make the angled front start later.`);
    else if (P.hotShelf > 10) {
      const onT = L.hotX[0] >= L.tankX[0] - .01 && L.hotX[1] <= L.tankX[1] + .01, dr = L.hotX[0] < L.angS - .75 && L.hotX[1] > L.cabS + 1.25, sinkHit = L.hotX[1] > L.sinkS + .01;
      push(onT && !dr && !sinkHit && P.counterH - 1.5 - hotTop >= 3 ? 'ok' : 'warn', `Hot water tank: ${fmt(P.hotW)} x ${fmt(P.hotD)} x ${fmt(P.hotH)} tall ${P.hotShelf - .75 - P.tankLift - P.tankH > .05 ? `on a 3/4 in shelf over the fresh water tank (${fmt(P.hotShelf - .75 - P.tankLift - P.tankH)} in above its top; the shelf at ${fmt(P.hotShelf - .75)} to ${fmt(P.hotShelf)} in, carried by the cabinet sides, not by the tank)` : `sitting on the fresh water tank (you said the heater is very light empty), on a 3/4 in board at ${fmt(P.hotShelf - .75)} to ${fmt(P.hotShelf)} in that spreads its weight over the tank's top (the tank carries about ${Math.round(L.hotGal * 8.34 + P.hotEmptyLb)} lb when the heater is full of water: check the tank's top takes that, or stand the board on blocks at the tank's ends)`}, ${fmt(L.hotX[0])} to ${fmt(L.hotX[1])} in from the back, top at ${fmt(hotTop)} in, ${fmt(P.counterH - 1.5 - hotTop)} in under the counter for its fittings and relief valve; it holds ${L.hotGal.toFixed(1)} gal (${Math.round(L.hotGal * 8.34)} lb of water; the heater itself weighs ${fmt(P.hotEmptyLb)} lb, so ${Math.round(L.hotGal * 8.34 + P.hotEmptyLb)} lb full). ${room < .0625 ? 'no spare cabinet depth is left' : fmt(room) + ' in of cabinet depth is left'} in front of it at its tightest end (the front is angled from ${fmt(L.angS)} in); the hot and cold fittings and the relief valve are at its back, in the ${fmt(P.hotBack)} in between the tank and the wall (about ${fmt(P.hotBack + P.hotD)} in from the wall to its front). ${onT ? '' : 'It is not all over the fresh tank. '}${dr ? 'It is over the drawers. ' : ''}${sinkHit ? `It reaches ${fmt(L.hotX[1] - L.sinkS)} in into the sink cabinet, under the sink (its underside is at ${fmt(P.counterH - P.sinkBowlD)} in); keep it to ${fmt(L.sinkS)} in. ` : ''}${P.towelOn ? `The paper towel recess (${fmt(L.sinkS - 11.5)} to ${fmt(L.sinkS - .5)} in, 29 3/4 to 35 1/4 in up) is ${L.hotX[1] <= L.sinkS - 11.5 + .06 || L.hotX[0] >= L.sinkS - .5 - .06 ? 'not over the tank' : Math.abs(hotTop - 29.75) < .06 ? 'just above it: they touch' : hotTop < 29.75 ? fmt(29.75 - hotTop) + ' in above it' : 'cut into by the tank top (' + fmt(hotTop - 29.75) + ' in)'}.` : ''}`);
    }
    else push(gapL < P.hotGap - .01 || gapR < P.hotGap - .01 ? 'warn' : 'ok', `Hot water tank: ${fmt(P.hotW)} x ${fmt(P.hotD)} x ${fmt(P.hotH)} tall ${P.hotShelf > .5 ? `on a shelf at ${fmt(P.hotShelf)} in` : 'on the floor'} ${P.hotShelf > .5 ? 'over the wheel well' : 'next to the wheel well'} (${fmt(L.hotX[0])} to ${fmt(L.hotX[1])} in from the back), top at ${fmt(hotTop)} in, ${fmt(P.counterH - hotTop)} in under the counter, holds ${L.hotGal.toFixed(1)} gal (${Math.round(L.hotGal * 8.34)} lb of water; the ${fmt(P.hotW)} x ${fmt(P.hotD)} x ${fmt(P.hotH)} in is the outside of the heater, the heater itself weighs ${fmt(P.hotEmptyLb)} lb, so ${Math.round(L.hotGal * 8.34 + P.hotEmptyLb)} lb full), ${fmt(gapL)} in from the ${P.hotShelf > .5 ? 'fridge platform end (58 in)' : 'wheel well end'} and ${fmt(gapR)} in from the fresh tank${gapL < P.hotGap - .01 || gapR < P.hotGap - .01 ? ` (you wanted ${fmt(P.hotGap)} in each side; the ${fmt(L.tankX[0] - wellEnd)} in between the well and the fresh tank holds the tank plus ${fmt(L.tankX[0] - wellEnd - P.hotW)} in of space)` : ''}; ${fmt(room)} in of cabinet depth is left in front of it at its tightest end.`);
    {
      const hasCan = !!L.can, shelfZ = hasCan ? L.backShelf : L.cabShelf, shelfBy = hasCan ? L.backBy : L.cabBy, tot = P.counterH - 6.75 - .25 - (shelfZ + 1), tlz = P.counterH - 7, bbz = L.backShelf + 1, manyB = tlz - 6 - bbz >= 14.5;
      const fitL = L.angS - .75 - L.cabS, fitD = P.cabD - .75;
      if (!P.drawersOn) { /* taken out: nothing to check */ } else if (fitL < 29.2 || fitD < 19.95) push('bad', `The drawers under the counter need a flat part 29 1/4 in long between end panels (58 to 87 1/4 in) and a cabinet 20 3/4 in deep (20 in boxes plus a 3/4 in front); here the flat part is ${fmt(fitL)} in and the cabinet is ${fmt(P.cabD)} in deep.`);
      else if (tot < 3) push('bad', `The lower drawers under the top pair do not fit: only ${fmt(Math.max(0, tot))} in is left between the shelf over ${shelfBy} (${fmt(shelfZ)} in up) and the top drawers.`);
      else push(tot < 11 ? 'warn' : 'ok', `Lower drawers: ${tot >= 11 ? `${hasCan ? 'on the back side (the cab-side column holds the trash can instead), ' : `two 13 x 20 x 5 in drawers one above the other on the cab side (shelf at ${fmt(shelfZ)} in up, 1/2 in over what is under it) and, toward the back, `}${manyB ? `a 13 x 20 x 5 in drawer over two 13 x 20 x ${fmt((tlz - 6 - bbz - 1) / 2)} in ones` : `one 13 x 20 x ${fmt(tlz - bbz)} in drawer`} on a shelf at ${fmt(L.backShelf)} in up (1/2 in over ${L.backBy}), all under the top pair` : hasCan ? `one 13 x 20 x ${fmt(tot)} in drawer on the back side under the top pair (the cab-side column holds the trash can instead)` : `one row of two, 13 x 20 x ${fmt(tot)} in`}. All are 20 deep so they reach the wall. Nothing may come out of the top of the hot water tank (fittings, relief valve).`);
      if (L.can) {
        const c = L.can, door = P.cabD - .75, tdz = P.drawersOn ? P.counterH - 6.75 : P.counterH - 2.25, above = tdz - c.z1, need = P.drawersOn ? Math.max(0, 20 - c.y0) : 0, out = P.canTravel;
        const wellH = x => x < 42 || x > 76 ? 0 : x < 51.25 ? 2 + (x - 42) * 5.5 / 9.25 : x <= 66.75 ? 7.5 : 7.5 - (x - 66.75) * 5.5 / 9.25;
        const wh = Math.max(wellH(c.tx0), wellH(c.tx1)); let rA = { v: 1e9, dn: '', qn: '' }; { const OA = obstacles(L, { can: 1 }); for (let x = c.x0; x <= c.x1 + 1e-9; x += .25) { const r = aisleAt(L, OA, x); if (r.qm > 0 && r.v < rA.v) rA = r; } }
        push(out < need - .01 ? 'warn' : 'ok', `Trash can: a ${fmt(P.canGal)} gallon can, ${fmt(P.canW)} wide along the wall x ${fmt(P.canD)} deep x ${fmt(P.canH)} tall with the lid shut, on a pull-out tray and slides in the cab-side column (${fmt(c.x0)} to ${fmt(c.x1)} in from the back, ${fmt(c.y0)} to ${fmt(c.y1)} in out from the wall, ${fmt(Math.max(0, door - c.y1))} in behind the door). It takes the place of the two lower cab-side drawers and their shelves; the divider beside it runs down to the floor, and the fresh water tank (${fmt(L.tankLen)} in long) starts at ${fmt(L.tankX[0])} in, ${L.tankX[0] >= c.x1 - .06 ? 'past' : 'under'} the can. The bottom of the can is ${fmt(c.z0)} in up: the tray (3/4 in) and slides (1/2 in) under it ride ${fmt(c.z0 - 1.25 - wh)} in over the wheel well edge, which is ${fmt(wh)} in tall at the edge of the tray. Its top is ${fmt(c.z1)} in up, ${fmt(above)} in under ${P.drawersOn ? 'the top drawer above it' : 'the counter rail above it (the drawers are taken out)'} (${fmt(tdz)} in up). Pulled out ${fmt(out)} in (the slide travel) the front of the can is ${fmt(c.y1 + out)} in from the wall and the front of the tray ${fmt(c.ty1 + out)} in; ${P.drawersOn ? `to lift a bag up and out, the back edge of the can has to come past the front of the top drawers above it (20 in from the wall), so the slides must carry it at least ${fmt(need)} in${out >= need - .01 ? ', which they do' : ', which they do not: the bag cannot come up clear'}.` : 'with the drawers out nothing is over the can but the counter rail, so it only has to come out far enough to reach the bag.'} With it out, the aisle across from it is ${rA.v < 0 ? 'blocked' : fmt(rA.v) + ' in'} at its narrowest, at the tray${rA.dn ? ' (' + rA.dn + ' against ' + rA.qn + ')' : ''}: you stand beside the can to change the bag and nobody walks past while it is out${P.closetOn ? ', with the closet door shut' : ''}. Fit a latch so it cannot slide out while the van is moving, and a strap or bracket so the can cannot tip.`);
      }
      if (L.hook) {
        const h = L.hook, tvBot = P.counterH + 16, strip = P.doorX - 93.25;
        push('ok', `Dish towel hook: on the wall ${fmt(h.x)} in from the back, ${fmt(h.z)} in up and ${fmt(P.hookOut)} in out, on the strip of wall between the end of the nook (93 1/4 in) and the sliding door opening (${fmt(P.doorX)} in), which is ${fmt(strip)} in wide. ${P.tvOn ? `The TV above it starts at ${fmt(tvBot)} in up, ${fmt(tvBot - h.z)} in over the hook. ` : ''}A dish towel folded over it (about 8 in wide) hangs ${fmt(P.hookTowel)} in, down to ${fmt(h.z0)} in: ${fmt(h.z0 - P.counterH)} in over the countertop (${fmt(P.counterH)} in), with the hook ${fmt(h.x0 - 93.25)} in from the nook end on that side and ${fmt(P.doorX - h.x1)} in from the door opening. The nook's shelf label moved to the right of the strip on the Passenger side tab. NOT set: how the hook is fastened to the wall covering (use a screw into a furring rail or the backing behind it).`);
      }
      if (L.chairs) {
        const c = L.chairs, free = P.platform - .75, along = 42 - c.x1;
        push('ok', `Lawn chairs: ${c.n} folded ${fmt(P.chairLen)} x ${fmt(P.chairWid)} x ${fmt(P.chairThk)} in each (a standard aluminum webbed chair is about 34 1/2 x 21 3/4 x 2 3/4), stacked flat on the floor under the couch: ${fmt(c.x0)} to ${fmt(c.x1)} in from the back, ${fmt(c.d0)} to ${fmt(c.d1)} in out from the driver wall, ${fmt(c.z0)} to ${fmt(c.z1)} in up${P.chairTurn ? ', turned so the long side runs across the van' : ''}. The space under the deck is ${fmt(free)} in tall (the deck underside), ${fmt(P.bedD)} in deep and ${fmt(P.bedLen)} in long, so there is ${fmt(free - c.z1)} in over the stack and ${fmt(P.bedD - c.d1)} in to the front of the deck; along the wall the stack ends ${along >= 0 ? fmt(along) + ' in short of' : fmt(-along) + ' in past the start of'} the driver wheel well (42 in) and ${fmt(L.batt[0] - c.x1)} in from the battery (${fmt(L.batt[0])} in). They slide in from the rear doors, which assumes the space under the deck is open at the rear (the datum, 0 in, is 6 in in from the rear edge). Nothing else is under the couch except the wheel well and the battery.`);
      }
    }
    if (P.drainOn && P.hotShelf > 10) {
      const rx = L.hotX[0] + .8 * P.hotW, dx = P.drainX, dyy = L.drainY, topz = P.hotShelf + P.hotH + 1.5 + P.drainDz, above = P.counterH - 1.5 - topz - P.drainDia, strip = dAt(dx) - .75 - P.tankBack - P.tankD, through = topz - P.drainDia / 2 < P.hotShelf + P.hotH - .01, tight = dyy - P.drainDia / 2 < P.hotBack + P.hotD + .05;
      const len = Math.max(0, topz - (P.hotShelf + P.hotH - 2)) + Math.abs(dyy - P.hotBack / 2) + Math.abs(rx - dx) + topz + 4, bad = above < 0 || strip < P.drainDia + .5 || dx < L.angS - .75 && dx > L.cabS + 1.25 || dx < L.hotX[0] - 4;
      push(through ? 'bad' : bad || tight ? 'warn' : 'ok', `${through ? `The relief valve drain run (${fmt(topz)} in up) passes through the hot water tank (its top is at ${fmt(P.hotShelf + P.hotH)} in): raise the run to at least ${fmt(P.hotShelf + P.hotH + P.drainDia / 2)} in. ` : ''}${tight ? `The drain run in front of the tank (${fmt(dyy)} in from the wall) is tighter than the pipe needs: the cabinet door is ${fmt(L.drainInside)} in clear at its shallowest point along the run and the tank front is ${fmt(P.hotBack + P.hotD)} in out. ` : ''}Relief valve drain line (${fmt(P.drainDia)} in pipe, at least the valve outlet): from the valve on the back of the tank (at ${fmt(rx)} in from the back) it goes up and over the top of the tank (${fmt(topz)} in up, ${fmt(Math.max(0, above))} in under the counter), forward across the tank to ${fmt(dyy)} in from the wall, back along the front to ${fmt(dx)} in, and down in the ${fmt(strip)} in clear strip in front of the fresh tank, through the shelf and the floor to outside under the van: about ${fmt(len)} in of pipe. It must fall all the way (no sags or dips where water can sit), have no valve, cap or smaller pipe anywhere, be a material rated for hot water, and end outside or within 6 in of the ground, pointing down where the discharge scalds nobody. The line cannot go down behind the tank: the fresh tank is against the wall, and the drawers reach the wall above the shelf.`);
    }
    const ac = P.heaterW / 120, dc = P.heaterW / (12 * .9), kwhGal = 8.34 * 80 / 3412, ahGal = kwhGal / .9 * 1000 / 12;
    {
      const eco = P.acEcoA, turbo = P.acTurboA, ahDay = eco * P.acEcoH, hrsEco = P.battAh / eco, hrsTurbo = P.battAh / turbo, heaterA = P.heaterW / (12 * .9), fanA = P.fanHighW / 12;
      push(ahDay > P.battAh * .6 ? 'warn' : 'ok', `Air conditioner power (12 V DC, 10,000 BTU, cooling only; from the listing and reviews, confirm with the manual): about ${fmt(eco)} A in eco and up to ${fmt(turbo)} A in turbo (about ${Math.round(turbo * 12)} W). ${fmt(P.acEcoH)} hours a day in eco is ${Math.round(ahDay)} Ah, ${(ahDay / P.battAh * 100).toFixed(0)} percent of the ${fmt(P.battAh)} Ah battery; on its own the battery runs it about ${hrsEco.toFixed(0)} hours in eco or ${hrsTurbo.toFixed(1)} hours in turbo (nothing else running, a full battery, no reserve). Wire and fuse the feed for ${fmt(turbo)} A with margin (the cable size depends on the run length). With the water heater on too (about ${Math.round(heaterA)} A through the inverter) and the fan on high the worst case is about ${Math.round(turbo + heaterA + fanA)} A, which the battery's BMS has to allow (its limit is not known yet).`);
    }
    {
      const aLo = P.fanLowW / 12, aHi = P.fanHighW / 12, ah = aLo * (24 - P.fanHighH) + aHi * P.fanHighH, pct = ah / P.battAh * 100;
      push('ok', `Roof fan power (12 V DC, no inverter): ${fmt(P.fanLowW)} W on low is ${aLo.toFixed(2)} A and ${fmt(P.fanHighW)} W on high is ${aHi.toFixed(1)} A. Run ${fmt(P.fanHighH)} hour${P.fanHighH === 1 ? '' : 's'} on high and the rest of the day on low it uses about ${ah.toFixed(1)} Ah a day, ${pct.toFixed(1)} percent of the ${fmt(P.battAh)} Ah battery. Small next to the water heater; wire and fuse it for ${aHi.toFixed(1)} A.`);
    }
    push('ok', `Hot water power: ${fmt(P.heaterW)} W at 120 V is ${ac.toFixed(0)} A AC, about ${Math.round(dc)} A from a 12 V battery through an inverter. The ${fmt(P.battAh)} Ah battery is said to handle it; what is left to size for about ${Math.round(dc)} A is an inverter of ${Math.ceil(P.heaterW * 1.25 / 500) * 500} W or more, the battery cable and its fuse. Heating a gallon by 80 F takes about ${kwhGal.toFixed(2)} kWh, ${Math.round(ahGal)} Ah of the ${fmt(P.battAh)} Ah battery, so a full battery is about ${Math.round(P.battAh / ahGal)} gal of hot water from cold if nothing else runs; each gallon takes about ${Math.round(kwhGal / (P.heaterW / 1000) * 60)} min to heat. The ${L.hotGal.toFixed(1)} gal tank heated from cold by 80 F takes about ${(kwhGal * L.hotGal).toFixed(2)} kWh, ${Math.round(ahGal * L.hotGal)} Ah (${Math.round(ahGal * L.hotGal / P.battAh * 100)} percent of the battery) and about ${Math.round(kwhGal * L.hotGal / (P.heaterW / 1000) * 60)} minutes at ${fmt(P.heaterW)} W, so a full tank is about one short shower of hot water (mixed with cold it goes further), not a day's; the ${L.hotGal.toFixed(1)} gal is refilled from the fresh tank as you use it.`);
  }
  const ov = Math.min(L.sinkE, P.doorX + P.slideW) - Math.max(L.sinkS, P.doorX);
  if (ov > .5) push('ok', `The sink cabinet (${fmt(L.sinkS)} to ${fmt(L.sinkE)}) sits ${fmt(ov)} in inside the sliding door opening (${fmt(P.doorX)} to ${fmt(P.doorX + P.slideW)} in, ${fmt(P.slideH)} tall); you said that overlap is intended.`);
  if (P.showerOn) {
    push(P.headZ > L.ceilF - 1 ? 'bad' : 'ok', `Shower head: ${fmt(P.headX)} in from the back (the stall runs 0 to ${fmt(P.panW)}), ${fmt(P.headZ)} in up on a ${fmt(P.headOut)} in arm, ${fmt(L.ceilF - P.headZ)} in under the finished ceiling at the wall. A 6 ft person (72 in) is taller than the head, so they stand ${fmt(P.headOut + 2)} in or more out from the wall under the spray, or you use a hand-held wand on a slide bar. The shower plumbing is on the cab side of the nook, the left of it in this view (the nook is ${fmt(L.snx[0])} to ${fmt(L.snx[1])} in from the back): the head and its feed ${fmt(P.headX)} in from the back, and the valve ${fmt(P.valveX)} in from the back and ${fmt(P.valveZ)} in up, between furring rails S4 and S5, over the toilet end. The hot and cold lines rise beside the valve between the blocks of S4 (at 17 3/4 and 31 1/4), through S4, and the feed rises from the valve to the head between the same blocks, through S5, S6 and S7 (drilled, not notched).`);
  }
  if (L.toilet) {
    const t = L.toilet, front = t.x0, side = t.y0, reachH = Math.hypot(P.valveX - (t.x0 - 6), P.panD / 2), reach = Math.hypot(reachH, P.valveZ - 55);
    push(front < 12 ? 'bad' : front < 16 ? 'warn' : 'ok', `Toilet: the Reliance Fold-To-Go, ${fmt(P.toiletD)} deep x ${fmt(P.toiletW)} wide x ${fmt(P.toiletH)} high, set up sideways at the cab end of the wet bath with its back about 2 in short of the cab-end wall W5, next to the fridge (${fmt(t.x0)} to ${fmt(t.x1)} in from the back), centered across the ${fmt(P.panD)} in stall: ${fmt(side)} in each side. That leaves ${fmt(front)} in of floor in front of it, where you stand to shower and where a seated person's feet and knees go (about 12 in is the least for the knees). It is a folding frame that holds a bag (Reliance's Double Doodie bags), so there is no tank, no vent, no drain and no plumbing; it stays set up in the stall (you said so), so the seat and frame get wet when you shower and need a wipe afterward; it folds to about ${fmt(5)} in thick if you ever want the floor clear. The seat is about ${fmt(P.toiletH)} in high, lower than a house toilet (15 to 17 in); reviewers call it low. Used bags go in a sealed bag in the trash or out with you; the spare bags can be stored anywhere dry (you said it does not matter where).`);
    if (P.showerOn && P.valveX < t.x0 - .01) push('ok', `The shower valve (${fmt(P.valveX)} in from the back, ${fmt(P.valveZ)} up) is over the standing space, ${fmt(t.x0 - P.valveX)} in behind the toilet's front edge, so you reach it from where you stand, without leaning over the toilet.`);
    if (P.showerOn && P.valveX > t.x0 - .01) push(reach > 26 ? 'warn' : 'ok', `The shower valve (${fmt(P.valveX)} in from the back, ${fmt(P.valveZ)} up) is above the back of the toilet: easy to reach from the seat; from the standing space (6 in in front of the toilet, 55 in up at the shoulder) it is a reach of about ${fmt(reach)} in over the toilet${reach > 26 ? ', long for a short arm: moving the valve toward the head (a smaller number in Shower valve: along the wall) shortens it' : ''}.`);
  }
  if (L.sn) {
    const n = L.sn, dHead = P.showerOn ? Math.min(...n.rolls.map(r => Math.abs(P.headX - (r.x0 + r.x1) / 2))) : 0;
    push(n.rollClear < -.01 || n.bottleClear < 6 ? 'bad' : 'ok', `Shower nook contents (the nook is ${fmt(n.x1 - n.x0)} wide x ${fmt(P.snookH)} tall, ${fmt(n.z0)} to ${fmt(n.z1)} up, 4 1/2 deep): ${n.barOn ? `a ${fmt(n.bar.x1 - n.bar.x0)} in towel bar ${fmt(n.bar.z)} up in the rear ${fmt(P.tbarBay)} in of it (a hand towel hangs inside the nook, from the bar down to ${fmt(Math.max(n.z0, n.bar.z - 9))} up); in the rest` : 'no towel bar (you took it out), so the whole width'} a shelf board (top ${fmt(n.shelfTop)} up) with ${fmt(n.shelfTop - .75 - n.z0)} in under it for the toilet paper, a roll in use and a spare (a 4 1/2 in roll leaves ${fmt(n.rollClear)} in), and ${fmt(n.bottleClear)} in above it for three bottles up to ${fmt(n.bottleClear - .5)} in tall.${n.cord ? ` There is no front lip (so water runs straight out over the open edge): a bungee cord stretched across the front between two screw eyes, ${fmt(n.cord.z)} up (${fmt(n.cord.z - n.shelfTop)} in above the shelf), keeps the bottles from falling out.` : ''} The nook is centered on the pan (${fmt(n.x0)} to ${fmt(n.x1)} in, with ${fmt(n.x0)} in of wall to its left and ${fmt(P.panW - n.x1)} in to its right). The nook is 4 1/2 deep to the plywood back and about ${fmt(4.5 - (+P.linerT))} in clear inside the PVC lining, and a standard roll is about 4 1/2 in across (wide), so it is a tight fit: use an RV-size roll (about 4 in) or recess the back a little more.`);
    if (n.x0 - 1.5 < 6) push('warn', `The nook's rear frame (V1, 1 1/2 in wide) would start at ${fmt(n.x0 - 1.5)} in, in the 6 in at the rear where the steel stands 3 3/4 in off the body: shorten the nook.`);
    if (P.showerOn) push('warn', `The toilet paper is about ${fmt(dHead)} in along the wall from the shower head and faces into the stall, so it will be splashed: put a small hinged acrylic door on the paper's part of the nook, or keep the rolls in a lidded holder, and keep a spare roll dry in the closet.`);
  }
  { // the bought shower pan, its drain and the PVC paneling over the plywood
    const ln = L.liner, d = L.pdr, t = L.toilet, bad = [], warn = [], toToilet = t ? t.x0 - d.x : 99;
    if (d.x < 3) warn.push(`the drain is only ${fmt(d.x)} in from the rear end of the pan (a pan keeps its drain at least 3 in from the edge)`);
    if (t && toToilet < 8) warn.push(`the drain is ${fmt(toToilet)} in from the toilet's rear edge`);
    if (ln) {
      if (ln.z1 < P.headZ + 2) warn.push(`the paneling stops ${fmt(ln.z1 - P.headZ)} in over the shower head (${fmt(P.headZ)} up): carry it higher so the spray never reaches bare plywood`);
      if (ln.sheet && !ln.sheetOk) bad.push(`the wall (${fmt(ln.x1 - ln.x0)} in wide, ${fmt(ln.h)} in tall) does not fit on one 4 x 8 ft sheet (48 x 96 in): use planks, or shorten the wall`);
      if (ln.left < ln.nookSides) bad.push(`the offcuts (${Math.round(ln.left)} sq in left after the wall) are too small for the nook's floor, ceiling and two sides (${Math.round(ln.nookSides)} sq in): ${ln.sheet ? 'buy a second sheet, or a 2 x 4 ft piece' : 'add a plank'}`);
      if (!ln.sheet && ln.planks > 6) warn.push(`${ln.planks} planks of 8 ft`);
      const vh = P.valveHole / 2, jn = (ln.joints || []).find(j => Math.abs(j - P.valveX) < vh + .4);
      if (P.showerOn && jn !== undefined) warn.push(`a plank joint (at ${fmt(jn)} in) runs through the valve hole: move the valve or the nook so the hole sits in the middle of a plank`);
      const vd = ln.door;
      if (P.showerOn && !vd) warn.push(`there is no valve door, so the back of the valve and its two elbows are sealed behind the wall; tick the valve door to get at them for a leak`);
      if (vd) {
        const pl = 2.25, vz1 = P.valveZ + pl, vz0 = P.valveZ - pl;     // the valve's 4 1/2 in plate
        if (P.valveX - pl < vd.dx0 + .25 || P.valveX + pl > vd.dx1 - .25 || vz0 < vd.dz0 + .25 || vz1 > vd.dz1 - .25) warn.push(`the valve (its ${fmt(2 * pl)} in plate, ${fmt(P.valveX - pl)} to ${fmt(P.valveX + pl)} in along and ${fmt(vz0)} to ${fmt(vz1)} up) does not fit on the door (${fmt(vd.dx0)} to ${fmt(vd.dx1)} in along and ${fmt(vd.dz0)} to ${fmt(vd.dz1)} up): move the valve or widen the opening`);
        if (P.valveX - 2 - 1.25 < vd.x0 || P.valveX + 2 + 1.25 > vd.x1) warn.push(`the two elbows behind the valve (its inlets are at ${fmt(P.valveX - 2)} and ${fmt(P.valveX + 2)} in along) do not clear the edges of the opening (${fmt(vd.x0)} and ${fmt(vd.x1)} in)`);
      }
    }
    push(bad.length ? 'bad' : warn.length ? 'warn' : 'ok', `Shower pan and paneling: you bought the pan (${fmt(P.panW)} x ${fmt(P.panD)} in, 3 in curb), so it is set on the floor, not built: bedded and leveled, with its drain over a hole through the floor at ${fmt(d.x)} in along and ${fmt(d.y)} out (the middle of the rear-door end: 5 in from the rear end, as you said, and 12 out, the middle of the depth, which I assumed: check it on the pan), ${t ? fmt(toToilet) + ' in from the toilet\'s rear edge and ' : ''}${fmt(Math.abs(d.x - P.headX))} in along from the shower head. Only the back wall of the stall is lined: ${ln ? `PVC paneling (${ln.sheet ? 'ONE solid 4 x 8 ft sheet, ' : 'tongue and groove planks, '}${fmt(P.linerT)} in thick) glued over the plywood, stood on end, from ${fmt(ln.x0)} to ${fmt(ln.x1)} in along the wall and ${fmt(ln.z0)} to ${fmt(ln.z1)} up (it stops ${fmt(P.linerGap)} in above the pan edge, and that gap is filled with flexible sealant), ${ln.sheet ? 'one piece with no joints (the wall takes ' + fmt(ln.x1 - ln.x0) + ' of the sheet\'s 48 in width and ' + fmt(ln.h) + ' of its 96 in length; the rest is for the nook and the door)' : ln.planks + ' planks of 8 ft in all with the joints at ' + (ln.joints || []).map(fmt).join(', ') + ' in (they start at the cab end, so the head and the valve are in the middle of the full cab-end plank; the nook\'s edges are cut lengthwise out of the planks they fall in)'}, and it lines the shower nook (the wall\'s cut-out is the nook\'s back; the floor, ceiling and two sides come out of the offcuts), about ${Math.round(ln.lbs)} lb. It leaves ${fmt(Math.max(0, 4.5 - ln.t))} in of depth in the nook.${ln.door ? ` The shower valve is on a small hinged door in the paneling: the opening is ${fmt(ln.door.w)} wide (${fmt(ln.door.x0)} to ${fmt(ln.door.x1)} in along, starting 1 1/2 in past the nook so that the nook frame V2, with the short piece VD2 under it, is its rear jamb) and ${fmt(ln.door.h)} tall (${fmt(ln.door.z0)} to ${fmt(ln.door.z1)} up, from the top of furring rail S4 to the bottom of S5, so both rails back the sheet\'s edges); the door is ${fmt(ln.door.dw)} x ${fmt(ln.door.dh)} in, overlaps the opening ${fmt(ln.door.ov)} in all round on a foam gasket, is held shut by ${ln.door.screws} stainless screws at its corners, and hangs on a hinge on the cab side, screwed through the paneling into the wood jamb VD1 (${fmt(ln.door.x1)} to ${fmt(ln.door.jx1)} in). Open it and you see the back of the valve, its two elbows and the two PEX lines, with about 8 to 12 in of spare line so the valve can be pulled forward.` : ''}` : 'the paneling is switched off (the plywood in the stall would need its own waterproof coating).'} The cab end of the stall is the wall W5 and the other two sides, the rear end and the front, have no wall: two curtains hang from one rail on the ceiling round them, ${fmt(P.curIn)} in inside the pan's edge, and overlap 6 in in the middle of the front. ${bad.length ? 'PROBLEM: ' + bad.join('; ') + '. ' : ''}${warn.length ? 'Check: ' + warn.join('; ') + '. ' : ''}The holes in the paneling are ${fmt(P.headHole)} in for the shower arm and ${fmt(P.valveHole)} in for the valve (each 1/4 in bigger than the part that goes through, hidden by its flange or trim plate with a ring of sealant behind it${ln && ln.door ? '; the valve hole is in the door, not in the wall' : ''}). The plywood's screws with finish washers must be countersunk and filled flush where the paneling goes, and the paneling is glued with the maker's panel adhesive, with no screws through the face (the only screws are the door's four and its hinge). The build guide has a Shower pan page with the drawings and the order.`);
  }
  if (L.gear) {
    const g = L.gear, sh = g.sh, u = [g.inv, g.dc, g.ch], names = ['the inverter', 'the DC-DC charger', 'the shore charger'], gc = L.gcab || { leftParts: 4.75, leftClear: 6, h: 17 };
    const ovl = (a, b) => Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0) > .01 && Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0) > .01;
    const under = P.platform - .75, bad = [], top = Math.max(...u.map(q => q.z1)), air = under - top;
    for (let i = 0; i < 3; i++) {
      for (let j = i + 1; j < 3; j++) if (ovl(u[i], u[j])) bad.push(`${names[i]} and ${names[j]} overlap`);
      if (u[i].x0 < sh.x0 - .01 || u[i].x1 > sh.x1 + .01 || u[i].y0 < sh.y0 - .01 || u[i].y1 > sh.y1 + .01) bad.push(`${names[i]} hangs off the box's top plate`);
    }
    if (air < 0) bad.push(`the tallest unit is ${fmt(-air)} in too tall for the space under the deck (${fmt(under)} in up)`);
    push(bad.length ? 'bad' : air < 1 ? 'warn' : 'ok', `Charging gear on the TOP of the gear box (user, 2026-11-30: 'the box with the gear has a top and two sides only that go under the top ... the parts are on top and on the left side of it with the battery under', 25 wide x 20 deep x 17 high with the gear): a free-standing plywood box, a ${fmt(gc.t || .75)} in top plate on two ${fmt(gc.t || .75)} in sides, ${fmt(sh.x1 - sh.x0)} wide (${fmt(sh.x0)} to ${fmt(sh.x1)} in along the wall, its right side against the closet's outside wall) and ${fmt(sh.y1)} deep, the plate's top ${fmt(sh.z1)} in up so the tallest unit reaches ${fmt(top)} in; the battery (9 1/2 tall) stands under the plate, and the wheel well (42 to 76 in along, 7 out, 7 1/2 up) is under the back of the box, so the sides are notched there. The inverter, the DC-DC charger, the shore charger, the two bus bars and the breaker (your real board) are on the plate; the TS-30, the AC panel and the fuse block are on the box's west (left) face, which stick out about ${fmt(gc.leftParts)} in, so ${fmt(gc.leftClear)} in west of that face (${fmt(sh.x0 - gc.leftClear)} to ${fmt(sh.x0)} in) is kept clear. The couch deck is ${fmt(under)} in up, ${fmt(air)} in over the tallest unit; the loose lid in the deck over the plate is ${fmt(g.lid.x1 - g.lid.x0)} x ${fmt(g.lid.y1 - g.lid.y0)} in (${fmt(g.lid.x0)} to ${fmt(g.lid.x1)} along, ${fmt(g.lid.y0)} to ${fmt(g.lid.y1)} out) with a finger slot through it (${fmt(g.lid.fs.y1 - g.lid.fs.y0)} x ${fmt(g.lid.fs.x1 - g.lid.fs.x0)} in, rounded ends, centered across the lid at ${fmt(g.lid.fs.x0)} to ${fmt(g.lid.fs.x1)} along, its front edge ${fmt(g.lid.y1 - .125 - g.lid.fs.y1)} in behind the lid's front edge so your fingertips hook under the lid in front of it, ${fmt(g.lid.fs.hook)} in clear of the ledge): it just sits on its four ledges, so lift the seat cushion off, hook your fingers in the slot and pull straight up, no prying. ${bad.length ? 'PROBLEM: ' + bad.join('; ') + '.' : ''} The box is NOT a support for the couch: the deck does not touch it.`);
    { const v = L.vent;
      if (!v) push('warn', `Air for the gear: the leaf hangs over the whole front of the couch and in front of the gear box (it stops 1/4 in off the floor and is about 6 in in front of the box), so the inverter and the two chargers sit in a nearly closed space with only the lid's edges and that 1/4 in gap for air. The vent in the leaf is switched off (untick 'Take items out: the vent in the hanging leaf' to see it); the manuals give each unit's clearance (not checked).`);
      else {
        const vb = [], names = [[g.inv, 'the inverter'], [g.dc, 'the DC-DC charger'], [g.ch, 'the shore charger']], front = names.filter(n => v.x1 > n[0].x0 + .01 && v.x0 < n[0].x1 - .01), top = Math.max(...names.map(n => n[0].z1));
        if (v.z0 - .25 < P.legIn2 + BRKSPAN / 2 + 1) vb.push(`the vent's lower edge is only ${fmt(v.z0 - .25 - P.legIn2 - BRKSPAN / 2)} in from the feet of the leg brackets and the cords on the back of the leaf (1 in is needed)`);
        if (P.ventDrop < (P.hsW || 1.5) + 1) vb.push(`its top is only ${fmt(P.ventDrop)} in under the hinge line, so the hinge halves (about ${fmt(P.hsW || 1.5)} in wide) leave under 1 in of plywood`);
        if (v.x0 < P.bedX0 + 1 || v.x1 > P.bedX1 - 1 || v.z0 < 1) vb.push('it runs off the leaf');
        const area = v.w * v.h * v.open, gap = P.bedLen * .25;
        push(vb.length ? 'bad' : !front.length || area < 25 ? 'warn' : 'ok', `Air for the gear (user, 2026-11-30: 'The vent in the leaf'): the leaf closes the front of the couch about 6 in in front of the gear box, so it has a vent, one ${fmt(v.h)} x ${fmt(v.w)} in louvered grille (the 4 x 12 in register you bought: it has no screw holes, so it is glued in) in the leaf, ${fmt(v.x0)} to ${fmt(v.x1)} in along the wall and ${fmt(v.z0)} to ${fmt(v.z1)} in up while it hangs, ${fmt(P.ventDrop)} in under the hinge line (${fmt(P.ventDrop)} in of solid plywood is left at the hinges) and clear of the legs and cords on the back of the leaf (the row of legs 2 and 4 is ${fmt(P.legIn2)} in in from the free edge, the vent starts ${fmt(v.z0 - .25)} in in). ${front.length ? 'It is in front of ' + front.map(n => n[1]).join(' and ') : 'It is NOT in front of any of the three units'}, its top ${v.z1 >= top ? 'at or above' : 'below'} the tallest unit (${fmt(top)} in up), as the exhaust: the hot air collects under the deck over the gear. About ${area.toFixed(0)} sq in is open (60 percent of the grille, my estimate), and the 1/4 in gap under the leaf along its whole ${fmt(P.bedLen)} in (about ${gap.toFixed(0)} sq in) is the intake. The grille is fitted from the inside face of the leaf (the face toward the gear), so from the aisle you see the louvers set back in a clean opening with its plywood edges banded, and the face that becomes the sleeping surface stays smooth; with the bed made up the opening is under the back cushion. One grille is enough (user, 2026-11-30: 'yes'); the manuals give each unit's clearance (not checked against them), so if the inverter still runs hot a second grille low in the leaf, under this one, is the fallback. ${vb.length ? 'PROBLEM: ' + vb.join('; ') + '.' : ''}`);
      } }
  }
  if (L.gcab) {
    const c = L.gcab, m = L.cmod, blk = L.cblk, S2 = [15, 30.75, 40, 54, 62, 72, 80], bad = [], warn = [], s2 = [FURR[1] - STRIP_W / 2, FURR[1] + STRIP_W / 2];
    blk.forEach(b => {
      if (b.z0 < 8 && b.x1 > 42 && b.x0 < 76) bad.push(`the back leg at ${fmt(b.x)} is on the wheel well`);
      if (b.x0 < P.bedX0 || b.x1 > P.bedX1) bad.push(`the back leg at ${fmt(b.x)} is outside the couch's ${fmt(P.bedX0)} to ${fmt(P.bedX1)} in`);
      if (b.x1 > c.x0 - c.leftClear && b.x0 < c.x1) bad.push(`the back leg at ${fmt(b.x)} is in the kept-clear zone west of the box (${fmt(c.x0 - c.leftClear)} to ${fmt(c.x0)} in)`);
      if (Math.min(b.z1, s2[1]) - Math.max(b.z0, s2[0]) < .5) bad.push(`the back leg at ${fmt(b.x)} (${fmt(b.z0)} to ${fmt(b.z1)} up) does not reach the furring rail S2 (${fmt(s2[0])} to ${fmt(s2[1])} up) to screw into`);
      if (L.chairs && L.chairs.d0 < b.y1 - .01 && b.x1 > L.chairs.x0 && b.x0 < L.chairs.x1) bad.push(`the lawn chairs touch the back leg at ${fmt(b.x)}: move them 1 1/2 in out from the wall`);
    });
    const pgap = m.posts[1] - (m.posts[0] + 1.5), lx = L.chairs ? (P.chairTurn ? P.chairWid : P.chairLen) : 0;
    m.posts.forEach((px, i) => { if (i > 0 && px < c.x0 && px + 1.5 > c.x0 - c.leftClear + .01) bad.push(`the front post at ${fmt(px)} to ${fmt(px + 1.5)} in is inside the kept-clear zone west of the box (${fmt(c.x0 - c.leftClear)} to ${fmt(c.x0)} in)`); if (px >= c.x0 && px < c.x1 && m.postY[0] < c.y1 + 1) bad.push(`the front post at ${fmt(px)} in is within 1 in of the gear box's front edge`); });
    if (L.gear) ['inv', 'dc', 'ch', 'rb', 'bb', 'br'].forEach(k => { const u = L.gear[k]; if (u && u.x1 > m.cleat.x0 && u.x0 < m.cleat.x1 && u.y0 < m.cleat.y1 && u.z1 > m.cleat.z0 - .2) bad.push(`the cleat (${fmt(m.cleat.z0)} to ${fmt(m.cleat.z1)} up) is less than 1/4 in over the ${k === 'br' ? 'breaker' : k === 'dc' ? 'DC-DC charger' : k === 'ch' ? 'shore charger' : k === 'inv' ? 'inverter' : 'bus bar'} (top ${fmt(u.z1)} up)`); });
    const chairNote = (L.chairs && m.posts.some(px => px < L.chairs.x1 && px + 1.5 > L.chairs.x0) && L.chairs.d1 > m.postY[0] + .01) ? ` The lawn chairs reach ${fmt(L.chairs.d1)} in out and the front posts stand directly under the rail (${fmt(m.postY[0])} to ${fmt(m.postY[1])} out; user, 2026-12-04: 'don't extend them out for chairs under'), so the stack overlaps the posts' side by ${fmt(L.chairs.d1 - m.postY[0])} in: slide the chairs in at a slight tilt past the west post, or keep them between the posts (6 1/2 to 41 1/2 in along).` : '';
    push(bad.length ? 'bad' : 'warn', `Couch base and gear box: the couch base is a ladder that stands on its own and lifts out (diagram C5); the deck, the rails, the three posts and the back legs are ONE permanent piece (user, 2026-11-30: 'the deck can be put on permanent to the legs'), glued and screwed, and only that whole piece comes out: a back rail and a front rail the full ${fmt(P.bedLen)} in, an end rail at each end and two cross rails (all 2x4 on edge, 1 1/2 x 3 1/2 in, ${fmt(m.rz0)} to ${fmt(m.du)} up, ${fmt(m.fy)} in out to the front rail's face, ${fmt(P.hsW)} in behind the hinge strip), with the deck glued on top. It stands on ${blk.length} back legs against the wall (${blk.map(b => fmt(b.x)).join(', ')} in from the back; each a 2x2 leg of the base, 1 1/2 x 1 1/2 in and ${blk.length ? fmt(blk[0].z1) : ''} in tall with its screw-out foot, glued and pocket-screwed under the back rail like the front posts, and screwed through the planks into the furring rails S1 (3 up) and S2 (12 up) with ${m.legScrews} #8 x 3 in screws each: that attaches the base to the van, user 2026-12-01 'they'll be legs that I will screw into the furring strip on the wall. I'll unscrew it if the couch needs to be removed'), on three 1 1/2 in posts with screw-out feet at the front (${m.posts.map(fmt).join(', ')} in along, the last at the east front corner in front of the gear box (user, 2026-12-01: 'Put another leg in front corner of the couch where the gear box is'); ${pgap >= lx ? 'the lawn chairs slide in between them' : `${fmt(pgap)} in apart clear, less than the ${fmt(lx)} in lawn chairs, which go in from the rear doors along the wall instead`}), and at its east end on a 3/4 x 1 in cleat on the closet's side panel (74 in, ${fmt(m.cleat.y1)} in out, its top ${fmt(m.cleat.z1)} up, glued and screwed to the closet's side panel with waterproof glue and ${m.cleatScrews} #8 x 1 in screws about ${fmt(m.cleatPitch)} in apart: the closet's side panel is 1/2 in plywood (user, 2026-11-30), so the screws go only 1/4 in into it and stop 1/4 in short of its inside face, where the slides of the closet's third drawer are screwed; the screws alone carry only about ${m.cleatScrews * 25} lb against a worst case of about 250 lb on the east end (rough hand figure), so the glue line (about ${fmt(m.cleat.y1)} sq in) is what holds it: clamp it while it dries; if you want more margin, a third post under the east end rail is the simplest). The base touches the gear box nowhere: the box is ${fmt(c.h)} in up with the gear and the deck is ${fmt(m.du)} in up. The dowels: two in the cleat fit holes in the underside of the east end rail, so the east end cannot slide; the base is held to the wall by the back legs' screws (${fmt(blk.length * m.legScrews)} in all, ${m.legScrews} a leg), which come out to lift it. ${bad.length ? 'PROBLEM: ' + bad.join('; ') + '.' : `The closet panel is 1/2 in (user), the box's floor cleat is screwed to the floor's ribs (user). Still open: how much the front edge gives, and how well the cleat holds (its screws bite only 1/4 in, the glue does the work).`}${chairNote}`);
    if (m.bb) {      // the backboard at the rear end of the couch (user, 2026-11-30: 'the backboard is half moon and prevents a pillow from falling between the couch and back door'; the size and the fixing are mine)
      const b = m.bb, seat = P.platform + P.mattress, over = b.z1 - seat, bw = [];
      if (over < 4) bw.push(`its top is only ${fmt(over)} in over the seat cushion: a pillow could still slip over it`);
      if (b.z1 + .5 > P.cabBotC) bw.push(`its top (${fmt(b.z1)} up) is within 1/2 in of the wall cabinet over the couch (${fmt(P.cabBotC)} up)`);
      if (b.y1 - b.y0 < P.bedD - .01) bw.push(`it is narrower than the deck (${fmt(b.y1 - b.y0)} of ${fmt(P.bedD)} in): a pillow could fall at the sides`);
      push(bw.length ? 'warn' : 'ok', `Backboard (user, 2026-11-30: "the backboard is half moon and prevents a pillow from falling between the couch and back door"): a half disc of ${fmt(.75)} in plywood standing on the deck at the rear end of the couch (${fmt(b.x0)} to ${fmt(b.x1)} in along, over the west end rail), as wide as the deck (${fmt(b.y1 - b.y0)} in, so ${fmt(b.r)} in radius): ${fmt(b.z1)} in up at the middle, ${fmt(over)} in over the seat cushion, ${fmt(P.cabBotC - b.z1)} in under the cabinet; it is glued to the deck and held by two flat steel mending plates (${fmt(b.plateW)} x ${fmt(b.plateL)} in, at ${b.plateY.map(fmt).join(' and ')} in out from the wall) on its rear face, the side nobody sits against; the cushions end against its face (they are ${fmt(.75)} in shorter). Its size, its place and its fixing are my suggestion (you gave the shape and the job); the handholds you will cut under it are not drawn.${bw.length ? ' Check: ' + bw.join('; ') + '.' : ''}`);
    }
  }
  if (L.cnook) {
    // the nook behind the couch: the opening runs from the top edge of S4 to the bottom edge of S6; the cushion tilts back about its base, which stands out from the wall so that its rear edge just reaches the wall face at the bottom of the opening
    const n = L.cnook, oz0 = FURR[3] + STRIP_W / 2, oz1 = FURR[5] - STRIP_W / 2, th = n.tilt * Math.PI / 180, tn = Math.tan(th), seat = P.platform + P.mattress, top = seat + P.bedBack;
    const setout = Math.max(0, (oz0 - seat) * tn), topIn = Math.max(0, (top - oz0) * tn), maxTilt = Math.atan(n.d / Math.max(.01, top - oz0)) * 180 / Math.PI, seatDepth = P.bedD - setout - P.mattress / Math.cos(th), bad = [], warn = [];
    if (topIn > n.d + .01) bad.push(`the top of the cushion goes ${fmt(topIn)} in into the nook, which is only ${fmt(n.d)} deep: tilt it less (at most about ${fmt(maxTilt)} degrees)`);
    if (top > oz1 - 1) warn.push(`the cushion top (${fmt(top)} up) is within ${fmt(Math.max(0, oz1 - top))} in of the top of the opening (${fmt(oz1)})`);
    if (n.x0 < P.bedX0 - .01 || n.x1 > P.bedX1 + .01) warn.push(`the nook (${fmt(n.x0)} to ${fmt(n.x1)} in) is wider than the couch (${fmt(P.bedX0)} to ${fmt(P.bedX1)} in)`);
    if (n.z0 > oz0 + .01 || n.z1 < oz1 - .01) warn.push(`the recess in the steel (${fmt(n.z0)} to ${fmt(n.z1)} up) is smaller than the opening (${fmt(oz0)} to ${fmt(oz1)} up)`);
    if (n.x0 < 3 || n.x1 + 1.5 > 93.25) warn.push(`the steel is 3 3/4 in off the body before 3 in and after 93 1/4 in, so there is no depth there`);
    if (L.win && n.x1 + 1.5 > L.win.cx0 - 1.5) bad.push('the nook runs into the side window frame');
    push(bad.length ? 'bad' : warn.length ? 'warn' : 'ok', `Couch nook (user: "I'm gonna put in a nook behind the couch ... the back will tilt into the nook", "from 31 to 57"): an opening in the wall covering ${fmt(n.x0)} to ${fmt(n.x1)} in along the wall (${fmt(n.x1 - n.x0)} long, the couch is ${fmt(P.bedLen)} long from ${fmt(P.bedX0)} to ${fmt(P.bedX1)}) and ${fmt(oz0)} to ${fmt(oz1)} in up, which is the top edge of furring rail S4 to the bottom edge of S6, so those two rails stay where they are and are its bottom and top; S5 (${fmt(FURR[4])} up) is cut away between the nook's two 1x2 frames V5 (${fmt(n.x0 - 1.5)} to ${fmt(n.x0)}) and V6 (${fmt(n.x1)} to ${fmt(n.x1 + 1.5)}). It sits over the pan band of the steel (${fmt(n.z0)} to ${fmt(n.z1)} up: the pans are 0 in off the body, the ribs 1/8 in), ${fmt(n.d)} in deep from the face of the walls to the back. The ${fmt(P.bedBack)} in back cushion (${fmt(seat)} to ${fmt(top)} up) tilts back ${fmt(n.tilt)} degrees: below the opening the wall is in the way, so its base stands ${fmt(setout)} in out from the wall (the opening starts ${fmt(oz0 - seat)} in above the seat), its rear edge is at the wall face at ${fmt(oz0)} up and goes ${fmt(topIn)} in into the nook at the top, which leaves ${fmt(n.d - topIn)} in behind it; the nook would take up to about ${fmt(maxTilt)} degrees, but every degree costs seat depth (${fmt(seatDepth)} in now, ${fmt(P.bedD - P.mattress / Math.cos(th))} with no set-out). ${bad.length ? 'PROBLEM: ' + bad.join('; ') + '. ' : ''}${warn.length ? 'Check: ' + warn.join('; ') + '. ' : ''}${n.line > 0 ? `Lined (user: "add plywood lined in the back of the nook"): ${fmt(n.line)} in plywood, all from one 4 x 8 sheet: the back (${fmt(n.x1 - n.x0)} x ${fmt(oz1 - oz0 - .125)} in, 1/8 in shorter than the gap so it goes in between S4 and S6, glued to the 1/8 in ribs with a 6 x 4 3/4 in notch at its lower rear corner where the steel angle stands 1 1/2 in off the body), a floor on S4 and a ceiling under S6 (${fmt(n.x1 - n.x0)} x ${fmt(n.d)} in each), and two sides (${fmt(oz1 - oz0 - 2 * n.line)} x ${fmt(n.d)} in each) at the ends against V5 and V6; clear inside ${fmt(n.x1 - n.x0 - 2 * n.line)} x ${fmt(oz1 - oz0 - 2 * n.line)} in. ` : 'The back of the nook is bare steel (pans and ribs), so the cushion rubs on the paint. '}Not settled: there is no insulation behind it, so expect a cold spot and some condensation behind the cushion in cold weather; the shore inlet, the couch plate and the light switch are not in the nook (the plate and the dimmer moved up onto S6).`);
  }
  if (L.win) {
    const w = L.win, cw = w.cx1 - w.cx0, ch = w.cz1 - w.cz0, cabGap = P.cabBot - w.cz1, sill = w.cz0 - P.tableH, toW1 = w.cx0 - 89, toCab = P.cab - w.cx1, glassEnd = P.cab - w.gx1;
    const bad = [], warn = [];
    if (cabGap < 0) bad.push(`the cutout reaches ${fmt(-cabGap)} in into the wall cabinets (bottom ${fmt(P.cabBot)})`); else if (cabGap < 1) warn.push(`only ${fmt(cabGap)} in under the wall cabinets, too little for a trim ring`);
    if (toW1 < 0 || toCab < 0) bad.push('the cutout runs into a floor-to-ceiling wall (W1 at 89, the cab wall at 154)');
    if (glassEnd < 0) bad.push(`the glass runs ${fmt(-glassEnd)} in past the cab wall`); else if (glassEnd < 1) warn.push(`the glass ends only ${fmt(glassEnd)} in from the cab wall`);
    if (sill < 0) bad.push('the sill is below the table top');
    const bk = [[L.bA[0], L.bA[0] + P.pillowT], [L.bB[1] - P.pillowT, L.bB[1]]].some(r => w.cx0 < r[1] && w.cx1 > r[0]);
    if (bk && w.cz0 < P.backH) warn.push(`the cutout overlaps a backrest cushion (top ${fmt(P.backH)} up)`);
    const strips = FURR.map((h, i) => [h, 'S' + (i + 1)]).filter(r => r[0] + STRIP_W / 2 > w.cz0 - 1.5 && r[0] - STRIP_W / 2 < w.cz1 + 1.5).map(r => `${r[1]} (${fmt(r[0])} up)`);
    if (w.cx0 < 98.5 && w.cx1 > 97.5) warn.push('the cutout crosses the seam or pillar at about 98 in');
    push(bad.length ? 'bad' : warn.length ? 'warn' : 'ok', `Side window over the dinette (Van Windows Direct TL201-SE, driver side forward slider): the cutout, which is the slider frame's outline, is ${fmt(cw)} x ${fmt(ch)} in, ${fmt(w.cx0)} to ${fmt(w.cx1)} in from the back (centered ${fmt((w.cx0 + w.cx1) / 2)}, the table is centered at ${fmt((L.tbl[0] + L.tbl[1]) / 2)}) and ${fmt(w.cz0)} to ${fmt(w.cz1)} in up; the glass is ${fmt(w.gx1 - w.gx0)} x ${fmt(w.gz1 - w.gz0)} in glued on the outside over the stamping (${fmt(w.gx0)} to ${fmt(w.gx1)} in, ${fmt(w.gz0)} to ${fmt(w.gz1)} up, ${fmt(glassEnd)} in short of the cab wall). ${bad.length ? 'PROBLEM: ' + bad.join('; ') + '. ' : ''}${warn.length ? 'CAUTION: ' + warn.join('; ') + '. ' : ''}The sill is ${fmt(sill)} in over the table top (${fmt(P.tableH)}) and ${fmt(w.cz0 - P.backH)} in over the backrest tops (${fmt(P.backH)}); the cutout is ${fmt(toW1)} in from the closet-end wall and ${fmt(toCab)} in from the cab wall, and ${fmt(cabGap)} in under the wall cabinets (they were raised 2 in). ${strips.length ? 'The furring rails ' + strips.join(' and ') + ' cross the opening: they stop at its frame (the opening is framed with a sill, a head and two jambs of the same furring rail), which takes ' + FURR.filter(h => h + STRIP_W / 2 > w.cz0 - 1.5 && h - STRIP_W / 2 < w.cz1 + 1.5).length + ' furring rails out of the run. ' : ''}The dinette outlet that was over the middle of the table moves down to 34 in up, under the sill. The opening is already cut, but where it really is on the steel is not in the plan (these numbers assume it is centered over the table, sill at 39): measure its edges and type the numbers in the Side window sizes.`);
  }
  // headroom, battery, doors
  const head = Math.max(P.platform + P.mattress, P.seatH) + 37, hg = P.cabBotC - head;
  push(hg < 1 ? 'bad' : hg < 3 ? 'warn' : 'ok', `Seated headroom under the wall cabinets: ${fmt(hg)} in for a 6 ft person (head at ${fmt(head)} up).`);
  const bc = P.platform - .75 - 9.5;
  if (P.battOn) push(bc < 0 ? 'bad' : 'ok', bc < 0 ? `The battery (9 1/2 in) is taller than the space under the deck (${fmt(P.platform - .75)} in).` : `The battery clears the underside of the deck (${fmt(P.platform - .75)} in up) by ${fmt(bc)} in.`);
  if (P.doorHC > L.ceilF - P.cabBotC - .5 || P.doorH > L.ceilF - P.cabBot - .5) push('bad', 'The wall cabinet doors are taller than the cabinet.');
  else push('ok', `${P.cabToCeil ? 'The wall cabinets go up to the plywood ceiling (you hang them before the slats go on): their tops and sides are cut to the curve of the roof, so the top is ' + fmt(L.cabTopWall) + ' in up at the wall and ' + fmt(L.cabTopF) + ' in up at the front, and the slats stop at their fronts. ' : ''}Wall cabinet doors: ${fmt(L.doors[0].w)} x ${fmt(P.doorHC)} on the bed side (the cabinet is ${fmt(L.cabTopF - P.cabBotC)} tall at the front${P.cabToCeil ? ', so ' + fmt(L.cabTopF - L.doors[0].z1) + ' in of plain front above the doors' : ''}) and ${fmt(L.doors[3].w)} x ${fmt(P.doorH)} on the dinette side (the cabinet is ${fmt(L.cabTopF - P.cabBot)} tall at the front${P.cabToCeil ? ', ' + fmt(L.cabTopF - L.doors[3].z1) + ' in above the doors' : ''}; 3 each, widths follow the cabinet).`);
  {   // a rail behind each driver side wall cabinet: the cabinet's screws go through the covering into a furring rail whose height overlaps the cabinet at the wall (user, 2026-11-29: S7 is now 57 to 63 up and 'the cabinet hangs from S8')
    const cz1 = L.cabTopWall, rl = FURR_D.map((z, i) => ['S' + (i + 1), z - FURR_DW[i] / 2, z + FURR_DW[i] / 2]), nm = ['over the couch', 'over the dinette'];
    const per = L.cabBots.map((z0, k) => ({ k, z0, hit: rl.filter(r => Math.min(r[2], cz1) - Math.max(r[1], z0) >= 1) })), none = per.filter(m => !m.hit.length);
    push(none.length ? 'warn' : 'ok', none.length ? `Nothing to screw the wall cabinet${none.length > 1 ? 's' : ''} to: on the driver wall as built (user, 2026-11-29) S6 runs ${fmt(rl[5][1])} to ${fmt(rl[5][2])} up, S7 ${fmt(rl[6][1])} to ${fmt(rl[6][2])} and S8 from ${fmt(rl[7][1])}, and the cabinet ${none.length > 1 ? 'bottoms are at ' + none.map(m => fmt(m.z0)).join(' and ') + ' up (' + none.map(m => nm[m.k]).join(' and ') : 'bottom is at ' + fmt(none[0].z0) + ' up (' + nm[none[0].k]}) with the top at ${fmt(cz1)} at the wall. S7 ends at or below the bottom and S8 starts above the plywood underside (${fmt(cz1)}), so no rail is behind ${none.length > 1 ? 'them' : 'it'} and the cabinet cannot hang from S8: add a rail about 3 1/2 in wide between ${fmt(Math.max(...none.map(m => m.z0)) + 1)} and ${fmt(cz1 - 1)} up on the driver wall before the covering and the cabinets go on.` : `Each driver side wall cabinet has a furring rail behind it to screw to: ${per.map(m => nm[m.k] + ' ' + m.hit.map(r => r[0]).join(' and ')).join('; ')}.`);
  }
  if (P.fridgeOn && P.fridgeD > P.cabD + .01) push('warn', `The fridge (${fmt(P.fridgeD)} deep) sticks out ${fmt(P.fridgeD - P.cabD)} in past the cabinet front (${fmt(P.cabD)}).`);
  const rank = { bad: 0, warn: 1, ok: 2 };
  return out.map((c, i) => [c, i]).sort((a, b) => rank[a[0].lv] - rank[b[0].lv] || a[1] - b[1]).map(x => x[0]);
}
const cap = s => s.charAt(0).toUpperCase() + s.slice(1);

/* ================= views, movers, drawing loop ================= */
const ALLDC = ['dc0', 'dc1', 'dc2', 'dc3', 'dc4', 'dc5'];
// the reference prefix of the items numbered on each drawing (DR3 is the third item on the driver side, PS3 on the passenger side): the checks are CK1, CK2 ... and the build steps BS1, BS2 ..., so no number means two things
const VIEW_PFX = { driver: 'DR', pass: 'PS', end: 'BE', cross: 'XS', bare: 'RF', ceil: 'CL', plan: 'FA' };
const VIEWS = [
  { id: 'driver', label: 'Driver side', drag: 'the lawn chairs under the couch (left-right and up-down)', draw: drawDriver, movers: [['Couch to bed', ['bed']], ['Dinette to bed', ['dinette']], ['Wall cabinet doors, bed side', ['dc0', 'dc1', 'dc2']], ['Wall cabinet doors, dinette side', ['dc3', 'dc4', 'dc5']], ['Closet door', ['clo_hi']], ['Closet drawers', ['clo_dr']]] },
  { id: 'pass', label: 'Passenger side', drag: 'the drawers and shelves under the counter, the jar shelf, the microwave, the trash can, the dish towel hook, the hot water tank, the fresh water tank, the drain jug and the drain line (all of them left-right and up-down)', draw: drawPass, movers: [['Shower pan', ['pan']], ['Fridge door', ['fridge']], ['Trash can pull-out', ['can']], ['Fold-out table with the foot ledge', ['flap', 'ledge']], ['Foot ledge only', ['ledge']]] },
  { id: 'end', label: 'Bed, from the end', draw: drawBedEnd, movers: [['Couch to bed', ['bed']]] },
  { id: 'cross', label: 'Cross-section', draw: drawCross, movers: [] },
  { id: 'bare', label: 'Bare roof (mark the ribs)', drag: 'the roof fan and the air conditioner', draw: drawBare, movers: [] },
  { id: 'ceil', label: 'Ceiling', drag: 'the roof fan and the air conditioner', draw: drawCeiling, movers: [] },
  { id: 'plan', label: 'From above', drag: 'the drawers (a whole column along the wall), the microwave, the trash can, the lawn chairs under the couch, the hot water tank, the fresh water tank, the drain jug (left-right and up-down, which is along the wall and out from it) and the drain line (along the wall only; its height is on the Passenger side tab)', draw: drawPlan, movers: [['Couch to bed', ['bed']], ['Dinette to bed', ['dinette']], ['Shower pan', ['pan']], ['Closet door', ['clo_hi']], ['Closet drawers', ['clo_dr']], ['Fridge door', ['fridge']], ['Trash can pull-out', ['can']], ['Fold-out table with the foot ledge', ['flap', 'ledge']], ['Foot ledge only', ['ledge']], ['Wall cabinet doors', ALLDC]] }
];
let view = 'driver', L = layout(P), lastSig = '';
const DEFS = '<defs><marker id="arq" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#888780" stroke-width="1"/></pattern><pattern id="hq" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#888780" stroke-width="1"/></pattern></defs>';
let raf = 0;
function kick() { if (!raf) raf = requestAnimationFrame(frame); }
function frame() { raf = 0; render(); if (animating(performance.now())) kick(); }
// the build order: what to do first, with the numbers from the current sizes; ticks are kept in this browser
let buildSig = '', buildDone = {};
try { buildDone = JSON.parse(localStorage.getItem('van-build-done') || '{}') || {}; } catch (e) { buildDone = {}; }
function buildSteps(L) {
  const P = L.P, rib = L.ribs.map(fmt).join(', '), strips = FURR.map(fmt).join(', ');
  return [
    ['manuals', 'Get the two manuals before you cut anything', `The fan (2012 F36AR, 356 mm opening) and the OutEquip air conditioner: the exact roof opening and how thick a roof each kit clamps across. Your stack from the outside of the steel to the finished ceiling is ${fmt(P.ribDepth + L.lining)} in (${fmt(P.ribDepth)} in of rib plus ${fmt(L.lining)} in of covering) plus the steel skin.`],
    ['roof', 'Cut and frame the roof openings', `Air conditioner ${fmt(L.ac.w)} in square at ${fmt(L.ac.x)} in from the rear doors and ${fmt(L.ac.y)} across; fan ${fmt(L.fan.w)} in square at ${fmt(L.fan.x)} and ${fmt(L.fan.y)} across. Ribs start at ${rib} in (${fmt(P.ribW)} wide), so the openings sit between them: frame each opening, then seal, rust-proof the cut edges and fit the units.`],
    ...(L.win ? [['window', 'Cut and fit the side window', `The cutout (the slider frame's outline) is ${fmt(L.win.cx1 - L.win.cx0)} x ${fmt(L.win.cz1 - L.win.cz0)} in, ${fmt(L.win.cx0)} to ${fmt(L.win.cx1)} in from the back and ${fmt(L.win.cz0)} to ${fmt(L.win.cz1)} in up, over the dinette table (the glass is bigger, ${fmt(L.win.gx1 - L.win.gx0)} x ${fmt(L.win.gz1 - L.win.gz0)} in). The opening is already cut and dry-fitted; the glass is not bonded yet. Where the hole really is on the van is not in the plan (the numbers here assume it is centered over the table): measure its edges from the back mark and the floor and type them in the Side window sizes. Then bond the glass in one planned session. It is steel work, so it comes before the insulation and the wiring.`]] : []),
    ['wiring', 'Rough in the wiring before anything is covered', `12 V DC runs for the fan (up to ${(P.fanHighW / 12).toFixed(1)} A), the air conditioner (up to ${fmt(P.acTurboA)} A), the ${L.lights.length} ceiling lights and the battery cable; the hot water heater needs about ${Math.round(P.heaterW / (12 * .9))} A through the inverter. Decide the battery (${fmt(P.battAh)} Ah), inverter and fuses first, since the electrics are still undecided.`],
    ['insulate', 'Insulate between the ribs and in the walls', `The ribs hang ${fmt(P.ribDepth)} in, so the insulation fits between them without going past the ceiling plane. Keep it clear of the openings' frames and the wiring. It is Havelock sheep wool (chosen 2026-11-08) for the walls and the ceiling, about R-3.6 per inch, so about R-7 at the full ${fmt(P.ribDepth)} in between the ribs; none of the wool goes in the nooks (not enough depth): they get Siless Liner (chosen 2026-11-09), a 4 mm (157 mil) self-adhesive closed cell foam with a foil face, 36 sq ft, stuck to the clean steel behind each nook lining before the lining goes in.`],
    ['floor', 'Prepare the floor, then lay the vinyl sheeting', `No new subfloor (chosen 2026-11-08): the floor already laid down in the van stays, with vinyl sheeting on top, so the heights measured up from the floor do not change. Everything else stands on it: the gear box, the couch frame, the counter, the tanks${P.battOn ? ' and the battery' : ''}.`],
    ['furring', 'Fit the furring rails and the ceiling strips', `The eight horizontal furring rails on each wall (1x4 boards laid flat, 3/4 x 3 1/2 in, centered at ${strips} in up (the driver wall as built, user 2026-11-29: S7 is one wide rail from 57 to 63 in up, 6 in wide, overlapping the top 2 in of S6, and S8 is the one the wall cabinets hang from), at most 13 3/4 in apart center to center; each sits on spacer blocks 3 5/8 out (lying on their side, 3 1/2 along the wall x 1 1/2 up, on S4 and S6; standing up, 1 1/2 along x 3 1/2 up, on S5 and the frames), or on the steel; S7 stops at the sliding door opening and only S8 carries over it), ${L.win ? 'On the driver side S5 and S6 stop at a four-piece frame around the side window, and the dinette outlet sits at ' + fmt(L.win.cz0 - 5) + ' in up under it; ' : ''}${L.cnook ? 'behind the couch S5 is cut away between two 1x2 frames, V5 at ' + fmt(L.cnook.x0 - 1.5) + ' to ' + fmt(L.cnook.x0) + ' in and V6 at ' + fmt(L.cnook.x1) + ' to ' + fmt(L.cnook.x1 + 1.5) + ' in, each on three blocks, with S4 as the nook\'s bottom edge and S6 as its top edge (the opening is ' + fmt(FURR[3] + STRIP_W / 2) + ' to ' + fmt(FURR[5] - STRIP_W / 2) + ' in up), then the nook is lined with ' + fmt(L.cnook.line) + ' in plywood (a back glued to the ribs, a floor on S4, a ceiling under S6, two sides); ' : ''}then the ceiling furring strips${L.blocks.length ? ': ' + L.blocks.length + ' strips ' + fmt(P.blkT) + ' x ' + fmt(P.blkW) + ' in, CB1 to CB6, running the whole length of the ceiling across from the driver wall at ' + L.blocks.map(b => fmt(b.yc)).join(', ') + ' in, each screwed to the bottoms of the steel ribs it crosses (two self-drilling screws at each rib); each strip is ' + L.blocks[0].pieces.length + ' pieces joined on the middle of a rib. They lower the finished ceiling by ' + fmt(P.blkT) + ' in (the Ceiling page of the build guide has the cut list)' : ''}. Do the ceiling strips before the walls.`],
    ['cover', 'Cover the ceiling, then the walls', `Ceiling: ${P.ceilLen > 0 ? Math.ceil(P.ceilLen * P.ceilW / 4608) : 0} sheets of ${fmt(P.plyT)} in plywood${P.cabToCeil ? ' first, then the wall cabinets (the cabinets step), and last' : ' and'} ${L.nSlats - L.slatOut.size} ${slatWood(P)} slats${P.cabToCeil ? ' (' + L.slatFull + ' full length; the rest shorter, because they stop at the cabinets and the closet)' : ''} ${fmt(P.slatW)} x ${fmt(P.slatT)} in, the slats cut ${fmt(P.lightGap)} in at each of the ${L.lights.length} lights, which clip into the plywood alone. Walls: ${fmt(P.wallT)} in birch plywood standing floor to ceiling, joints at 42, 90 and 138 in. Seal both faces and finish before hanging (clear water-based finish or hardwax oil), glue to every furring rail, a screw with a finish washer about every 8 in, 1/16 in between sheets; then cover the corners and the cut edges with trim and edge banding (the Walls page of the build guide).${L.cnook ? ' Cut the nook behind the couch out of the sheets (' + fmt(L.cnook.x0) + ' to ' + fmt(L.cnook.x1) + ' in along, ' + fmt(FURR[3] + STRIP_W / 2) + ' to ' + fmt(FURR[5] - STRIP_W / 2) + ' in up) before hanging them, and finish its edges.' : ''}`],
    ['heavy', 'Build the heavy low things first', `${[P.battOn && `The battery (${fmt(P.battW || 21)} x ${fmt(P.battD || 10)} in, 52 to 73 in from the back)`, `${P.battOn ? 'the' : 'The'} hot water tank (${fmt(L.hotX[0])} to ${fmt(L.hotX[1])} in)`, `the fresh water tank (${fmt(L.tankX[0])} to ${fmt(L.tankX[1])} in)`].filter(Boolean).join(', ').replace(/, ([^,]*)$/, ' and $1')}, then ${L.gcab ? 'the gear box (a top plate on two sides, the gear on top, reached through a loose lid in the deck), the removable couch frame beside and over its back legs and the deck' : 'the couch base'}${P.drawersOn ? ', the counter and the drawers under it' : ' and the counter'}. The shower pan (bought, ${fmt(P.panW)} x ${fmt(P.panD)} in) is bedded over its drain hole and fill-tested, then the back wall of the stall is lined${L.liner ? ' with PVC paneling' : ''} and the curtain rail goes on the ceiling (the Shower pan page of the build guide).`],
    ['cabinets', `Wall cabinets${P.closetOn ? ' and closet' : ''} (the driver side ones go up before the ceiling slats) and the fold-out table`, `The walls lean in about ${(Math.atan(L.leanK) * 180 / Math.PI).toFixed(0)} degrees above ${fmt(L.leanStart)} in, so the wall cabinets (${fmt(P.cabBot)} to ${fmt(L.ceilF)} in up, ${fmt(P.cabBotC)} over the couch) stand ${fmt(L.leanAt(P.cabBot))} in off the wall at the bottom and ${fmt(L.leanAt(L.ceilF))} in at the top: scribe the backs or fill the wedge, and ${P.cabToCeil ? 'cut their tops and sides to the plywood ceiling, which is ' + fmt(L.cabTopWall) + ' in up at the wall and ' + fmt(L.cabTopF) + ' in up at the front of a ' + fmt(P.cabDepth) + ' in deep cabinet because the roof arcs up toward the middle (user, 2026-11-28: the cabinets go all the way up to the ceiling, so they are hung after the plywood and before the slats, which stop at their fronts; the soft LED strip goes on the top front of the driver side ones)' + (L.closetUp ? '. The closet goes up to the plywood too (user, 2026-11-29): its top and sides are cut to the curve, ' + fmt(L.closetTopWall) + ' in up at the wall and ' + fmt(L.closetTopF) + ' at its front, and its door goes up with it to ' + fmt(L.cloDoorTop) + ' in' : '') : 'cut their tops to the finished ceiling at the wall (' + fmt(P.roofWallH - L.lining) + ' in, because the roof arcs up toward the middle)'}. These are the pieces most likely to need small adjustments, so fit them as soon as the ceiling plywood is up, and before the slats.`]
  ];
}
function renderBuild(L) {
  const steps = buildSteps(L), sig = JSON.stringify(steps) + JSON.stringify(buildDone);
  if (sig === buildSig) return; buildSig = sig;
  $('#build').innerHTML = steps.map(s => `<li class="${buildDone[s[0]] ? 'done' : ''}"><label><input type="checkbox" data-s="${s[0]}"${buildDone[s[0]] ? ' checked' : ''}><span><span class="bt">${s[1]}</span><span class="bb">${s[2]}</span></span></label></li>`).join('');
}
document.addEventListener('change', e => {
  const t = e.target; if (!t || !t.dataset || !t.dataset.s || t.type !== 'checkbox') return;
  buildDone[t.dataset.s] = t.checked; if (!t.checked) delete buildDone[t.dataset.s];
  try { localStorage.setItem('van-build-done', JSON.stringify(buildDone)); } catch (err) { }
  renderBuild(L);
});
// the list under the drawing for the numbered items (only touched when its text changes)
let keySig = '';
const escH = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
function renderKey(rows) {
  const el = $('#key'); if (!el) return;
  const sig = JSON.stringify(rows.map(r => [r.n, r.name, r.dims, r.fill])); if (sig === keySig) return; keySig = sig;
  if (!rows.length) { el.className = 'keybox'; el.innerHTML = ''; return; }
  el.className = 'keybox on';
  el.innerHTML = '<h2>Items in the drawing</h2><ol>' + rows.map(r => `<li><span class="kn" style="color:${r.fill};border-color:${r.fill}">${r.n}</span><span><b>${escH(r.name)}</b>${r.dims ? ` <span class="kd">${escH(r.dims)}</span>` : ''}</span></li>`).join('') + '</ol>';
}
function render() {
  const now = performance.now(), V = curVals(now), vw = VIEWS.find(v => v.id === view);
  L = layout(P);
  KEYS.length = 0;
  const r = vw.draw(L, V), svg = $('#svg');
  svg.setAttribute('viewBox', `0 0 ${Math.round(r.w)} ${Math.round(r.h)}`);
  const nl = numberLabels(stripGroups(r.body, REMOVED()), VIEW_PFX[view]);
  svg.innerHTML = DEFS + nl.body;
  renderKey(nl.rows);
  // checks (only touch the page when the text changed)
  const ch = computeChecks(L, V), sig = JSON.stringify(ch);
  if (sig !== lastSig) { lastSig = sig; $('#checks').innerHTML = ch.map((c, i) => `<li class="${c.lv}"><span class="no">CK${i + 1}</span> ${c.t}</li>`).join(''); }
  renderAlerts(L, ch);
  renderHideBar();
  renderBuild(L);
  // movers: pressed state
  document.querySelectorAll('#movers .chip[data-ids]').forEach(b => b.setAttribute('aria-pressed', isOpenIds(b.dataset.ids.split(',')) ? 'true' : 'false'));
  // auto-sized fields show the value they work out
  PD.filter(p => p.t === 'c' && P[p.k]).forEach(p => { const el = $('#in_' + p.f); if (el && document.activeElement !== el) el.value = Math.round(L[p.f] * 100) / 100; });
}
function buildTabs() {
  const t = $('#tabs');
  t.innerHTML = VIEWS.map(v => `<button class="tab" role="tab" data-v="${v.id}" aria-selected="${v.id === view}">${v.label}</button>`).join('');
  t.querySelectorAll('.tab').forEach(b => b.onclick = () => { view = b.dataset.v; $('#svg').__zoomReset && $('#svg').__zoomReset(); buildTabs(); buildMovers(); saveHash(); render(); });
}
function buildMovers() {
  const vw0 = VIEWS.find(v => v.id === view), m = $('#movers');
  const vw = Object.assign({}, vw0, { movers: vw0.movers.filter(x => !(x[1].includes('fridge') && !P.fridgeOn) && !(x[1].includes('can') && !P.canOn) && !((x[1].includes('clo_hi') || x[1].includes('clo_dr')) && !P.closetOn)) });   // nothing to open for an item that was taken out
  m.innerHTML = (vw.drag ? `<span class="lab drghint">Drag the dotted purple boxes to move ${vw.drag}; double-click one to put it back.</span>` : '') + '<span class="lab">Open or close:</span>' + vw.movers.map(x => `<button type="button" class="chip" data-ids="${x[1].join(',')}" aria-pressed="false">${x[0]}</button>`).join('') + '<button type="button" class="chip all" id="openall">Open everything</button><button type="button" class="chip all" id="closeall">Close everything</button>';
  m.querySelectorAll('.chip[data-ids]').forEach(b => b.onclick = () => toggleIds(b.dataset.ids.split(',')));
  const all = [].concat(...vw.movers.map(x => x[1]));
  $('#openall').onclick = () => { all.forEach((id, i) => setTarget(id, 1, i * 240)); kick(); };
  $('#closeall').onclick = () => { all.forEach((id, i) => setTarget(id, 0, i * 160)); kick(); };
  render();
}
// click anything marked data-act in the drawing (looked up by position, so it still works while the drawing is redrawing)
$('#svg').addEventListener('click', e => {
  if (blockClick) return;
  for (const el of document.elementsFromPoint(e.clientX, e.clientY)) {
    const g = el.closest && el.closest('[data-act]');
    if (g) { toggleIds(g.dataset.act.split(',')); return; }
  }
});

/* ================= dragging items, and the message that says right away what does not fit ================= */
// the first sentence of a check, for the message above the drawing
const headline = t => { const s = String(t).replace(/\s+/g, ' ').trim(), m = s.match(/^.*?[.!?](?=\s|$)/), h = m ? m[0] : s; return h.length > 230 ? h.slice(0, 227) + '...' : h; };
// what to say while an item is being moved
const DRAG_SAYS = {
  hot: L => `Hot water tank: ${fmt(L.hotX[0])} to ${fmt(L.hotX[1])} in from the back, bottom ${fmt(L.P.hotShelf)} in up, ${fmt(L.P.hotBack)} in behind it (${fmt(L.P.hotBack + L.P.hotD)} in from the wall to its front)`,
  fresh: L => `Fresh water tank: ${fmt(L.tankX[0])} to ${fmt(L.tankX[1])} in from the back, ${fmt(L.P.tankLift)} to ${fmt(L.P.tankLift + L.P.tankH)} in up, ${fmt(L.P.tankBack)} in from the wall`,
  drain: L => `Relief valve drain line comes down at ${fmt(L.P.drainX)} in from the back, its run is ${fmt(L.P.hotShelf + L.P.hotH + 1.5 + L.P.drainDz)} in up`,
  fan: L => `Roof fan: ${fmt(L.fan.x)} in from the back, ${fmt(L.fan.y)} in across from the driver wall`,
  ac: L => `Air conditioner: ${fmt(L.ac.x)} in from the back, ${fmt(L.ac.y)} in across from the driver wall`,
  Can: L => L.can ? `Trash can: ${fmt(L.can.x0)} to ${fmt(L.can.x1)} in from the back, ${fmt(L.can.y0)} to ${fmt(L.can.y1)} in out from the wall, ${fmt(L.can.z0)} to ${fmt(L.can.z1)} in up (the tray under it is ${fmt(L.can.z0 - 1.25)} up)` : '',
  Jug: L => L.jug ? `Drain jug: ${fmt(L.jug.x0)} to ${fmt(L.jug.x1)} in from the back, ${fmt(L.jug.y0)} to ${fmt(L.jug.y1)} in out from the wall, ${fmt(L.jug.z0)} to ${fmt(L.jug.z1)} in up (the sink underside is ${fmt(L.P.counterH - L.P.sinkBowlD)} up)` : '',
  Hook: L => L.hook ? `Dish towel hook: ${fmt(L.hook.x)} in from the back, ${fmt(L.hook.z)} in up; the towel hangs to ${fmt(L.hook.z0)} (the TV starts at ${fmt(L.P.counterH + 16)}, the countertop is at ${fmt(L.P.counterH)})` : '',
  Chairs: L => L.chairs ? `Lawn chairs: ${fmt(L.chairs.x0)} to ${fmt(L.chairs.x1)} in from the back, ${fmt(L.chairs.d0)} to ${fmt(L.chairs.d1)} in out from the driver wall, ${fmt(L.chairs.z0)} to ${fmt(L.chairs.z1)} in up (under the deck: ${fmt(L.P.platform - .75)} tall, ${fmt(L.P.bedD)} deep)` : ''
};
// drawers, boards, the jar shelf and the microwave (their ids are in L.partById, Nook and Micro)
const sayMore = (L, id) => {
  const p = L.partById[id];
  if (p) return `${cap(p.n)}: ${fmt(p.x0)} to ${fmt(p.x1)} in from the back, ${fmt(p.z0)} to ${fmt(p.z1)} in up`;
  if (id === 'Nook') return `Jar shelf in the nook: ${fmt(L.nookX[0])} to ${fmt(L.nookX[1])} in from the back, ${fmt(L.nookZ)} in up (${fmt(L.nookZ - L.P.counterH)} in over the counter); the upper row of jars reaches ${fmt(L.nookZ + .75 + 7)} in, the nook top is ${fmt(L.P.counterH + L.P.nookH)} in`;
  if (id === 'Micro') return `Microwave: ${fmt(L.microX[0])} to ${fmt(L.microX[1])} in from the back, ${fmt(L.P.microIn)} in from the wall, ${fmt(L.microZ[0])} to ${fmt(L.microZ[1])} in up, its shelf at ${fmt(L.microZ[0] - .75)} in (the fridge top is ${fmt(8.25 + L.P.fridgeH)} in)`;
  return '';
};
let dragging = null, blockClick = false;
function blurSizes() { const a = document.activeElement; if (a && a !== document.body && a.closest && a.closest('#sizes') && a.blur) a.blur(); }
function renderAlerts(L, ch) {
  const bad = ch.filter(c => c.lv === 'bad'), warn = ch.filter(c => c.lv === 'warn'), el = $('#alerts');
  if (!el) return;
  const txt = dragging && dragging.moved ? (DRAG_SAYS[dragging.id] ? DRAG_SAYS[dragging.id](L) : sayMore(L, dragging.id)) : '', say = txt ? `<div class="rd">${txt}</div>` : '';
  const head = bad.length ? `<b>&#10007; ${bad.length === 1 ? '1 thing does not fit' : bad.length + ' things do not fit'}</b>` : '<b>&#10003; Everything fits</b>';
  const cau = warn.length ? ` <span class="cau">${warn.length} caution${warn.length === 1 ? '' : 's'}: ${warn.map(c => 'CK' + (ch.indexOf(c) + 1)).join(', ')} in Does it fit? below</span>` : '';
  const html = head + cau + say + (bad.length ? `<ul>${bad.map(c => `<li><span class="no">CK${ch.indexOf(c) + 1}</span> ${headline(c.t)}</li>`).join('')}</ul>` : '');
  el.className = 'alerts' + (bad.length ? ' bad' : '');
  if (el.innerHTML !== html) el.innerHTML = html;
  $('.stage').classList.toggle('bad', bad.length > 0);
}
$('#svg').addEventListener('pointerdown', e => {
  const h = e.target.closest && e.target.closest('[data-drag]');
  if (!h || (e.button != null && e.button > 0)) return;
  blurSizes();   // a size box still holding the cursor would show a stale number and write it back on blur
  const svg = $('#svg'), r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
  if (!r.width || !vb || !vb.width) return;
  // a handle can move several sizes at once (a whole column of drawers): its size names are a comma list
  const axis = a => { const ks = (h.dataset['p' + a] || '').split(',').filter(k => k && P[k] != null); return ks.length ? { ks, f: parseFloat(h.dataset['k' + a]) || 0, v0: ks.map(k => P[k]) } : null; };
  dragging = { id: h.dataset.drag, on: h.dataset.on, x0: e.clientX, y0: e.clientY, u: vb.width / r.width, ax: [axis('x'), axis('y')], moved: false };
  e.preventDefault(); e.stopPropagation();   // so the zoom and pan does not also grab it
  document.body.classList.add('dragging'); const sel = window.getSelection && window.getSelection(); if (sel) sel.removeAllRanges();
});
document.addEventListener('selectstart', e => { if (dragging) e.preventDefault(); });
window.addEventListener('pointermove', e => {
  if (!dragging) return;
  const d = dragging;
  if (!d.moved) { if (Math.hypot(e.clientX - d.x0, e.clientY - d.y0) < 3) return; d.moved = true; if (d.on) P[d.on] = true; }
  [e.clientX - d.x0, e.clientY - d.y0].forEach((px, i) => {
    const a = d.ax[i]; if (!a) return;
    a.ks.forEach((k, j) => { const p = PD.find(q => q.k === k); P[k] = clamp(Math.round((a.v0[j] + px * d.u * a.f) / .25) * .25, p.a, p.b); });
  });
  e.preventDefault(); kick();
});
function endDrag() {
  if (!dragging) return;
  const moved = dragging.moved; dragging = null;
  document.body.classList.remove('dragging');
  // only redraw after a real move: redrawing replaces the box under the pointer, and a click or double-click needs it to still be there
  if (moved) { blockClick = true; setTimeout(() => { blockClick = false; }, 0); syncInputs(); saveHash(); render(); }
}
// every size that moves one of the drawn items by hand (a handle on each tab moves some of them)
const RESET_ALL = { hot: ['hotX0', 'hotShelf', 'hotBack', 'hotFree'], fresh: ['tankShift', 'tankLift', 'tankBack'], Micro: ['dxMicro', 'dzMicro', 'microIn'], drain: ['drainX', 'drainDz'] };
// double-click a handle to put the item back to its planned spot
$('#svg').addEventListener('dblclick', e => {
  for (const el of document.elementsFromPoint(e.clientX, e.clientY)) {
    const h = el.closest && el.closest('[data-drag]'); if (!h) continue;
    blurSizes();
    const back = k => { if (k && k in DEF) P[k] = DEF[k]; };
    [h.dataset.px, h.dataset.py, h.dataset.on].forEach(list => (list || '').split(',').forEach(back));
    // the item's other sizes too (the other tab moves it along other axes): along the wall, up and out from the wall go together
    (RESET_ALL[h.dataset.drag] || []).forEach(back);
    [h.dataset.px, h.dataset.py].forEach(list => (list || '').split(',').forEach(k => { const m = /^dx(\w+)$/.exec(k); if (m) { back('dz' + m[1]); back('dy' + m[1]); } }));
    syncInputs(); saveHash(); render(); return;
  }
});
window.addEventListener('pointerup', endDrag);
window.addEventListener('pointercancel', endDrag);
window.addEventListener('touchmove', e => { if (dragging) e.preventDefault(); }, { passive: false });

/* ================= hiding things ================= */
// every item in a drawing is a group (GB/GE) with an id and a name; hidden ids are kept in this browser and in the link (hide=a,b), and a style rule hides them (handles too)
let HID = {}, hideSig = '';
const okId = k => /^[A-Za-z0-9_]+$/.test(k);
try { HID = JSON.parse(localStorage.getItem('van-hidden') || '{}') || {}; Object.keys(HID).forEach(k => { if (!okId(k) || !HID[k]) delete HID[k]; }); } catch (e) { HID = {}; }
function applyHidden() { $('#hidecss').textContent = Object.keys(HID).filter(k => HID[k] && okId(k)).map(k => `#svg [data-grp="${k}"]{display:none}`).join('\n'); }
function saveHidden() { try { localStorage.setItem('van-hidden', JSON.stringify(HID)); } catch (e) { } applyHidden(); saveHash(); renderHideBar(true); }
function renderHideBar(force) {
  const groups = [], seen = {};
  document.querySelectorAll('#svg g.hg[data-grp]').forEach(g => { const id = g.dataset.grp; if (!seen[id]) { seen[id] = 1; groups.push([id, g.dataset.label || id]); } });
  const sig = JSON.stringify(groups) + JSON.stringify(HID);
  if (!force && sig === hideSig) return; hideSig = sig;
  const n = groups.filter(g => HID[g[0]]).length;
  $('#hidebar summary').textContent = 'Show or hide things' + (n ? ` (${n} hidden)` : '');
  if (!groups.length) { $('#hdlist').innerHTML = '<span class="note">Nothing in this view can be hidden.</span>'; $('#hdshow').disabled = !Object.keys(HID).some(k => HID[k]); return; }
  const ae = document.activeElement, had = ae && ae.dataset && ae.dataset.hg;
  $('#hdlist').innerHTML = groups.map(g => `<label class="${HID[g[0]] ? 'off' : ''}"><input type="checkbox" data-hg="${g[0]}"${HID[g[0]] ? '' : ' checked'}> ${g[1]}</label>`).join('');
  if (had) { const back = [...document.querySelectorAll('#hdlist input')].find(i => i.dataset.hg === had); if (back) back.focus(); }
  $('#hdshow').disabled = !Object.keys(HID).some(k => HID[k]);
}
$('#hdlist').addEventListener('change', e => { const t = e.target; if (!t || !t.dataset || !t.dataset.hg) return; if (t.checked) delete HID[t.dataset.hg]; else HID[t.dataset.hg] = true; saveHidden(); });
$('#hdshow').onclick = () => { HID = {}; $('#hdmsg').textContent = 'Everything is showing again.'; saveHidden(); };
// a short message over the drawing (the hide box can be scrolled out of sight)
let toastTimer = 0;
function toast(t) { const el = $('#toast'); if (!el) return; el.textContent = t; el.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(() => el.classList.remove('on'), 3500); }
// right-click an item to hide it: the item drawn on top at that spot (a drag handle is only used when there is nothing else under the pointer)
$('#svg').addEventListener('contextmenu', e => {
  let g = null, spare = null;
  for (const el of document.elementsFromPoint(e.clientX, e.clientY)) {
    const q = el.closest && el.closest('[data-grp]'); if (!q) continue;
    if (el.classList && el.classList.contains('drg')) { spare = spare || q; continue; }
    g = q; break;
  }
  g = g || spare; if (!g) return;
  e.preventDefault(); const id = g.dataset.grp, nm = (document.querySelector(`#svg g.hg[data-grp="${id}"]`) || g).dataset.label || id;
  HID[id] = true; $('#hdmsg').textContent = `Hid "${nm}". Tick it again in the list below to bring it back.`; toast(`Hid "${nm}". Tick it in "Show or hide things" to bring it back.`); saveHidden();
});

/* ================= sizes panel ================= */
function buildSizes() {
  const groups = []; PD.forEach(p => { if (!groups.includes(p.g)) groups.push(p.g); });
  $('#sizes').innerHTML = groups.map((g, gi) => `<details${gi < 2 ? ' open' : ''}><summary>${g}</summary>${PD.filter(p => p.g === g).map(p => {
    if (p.t === 'c') return `<label class="fld chk"><input type="checkbox" id="in_${p.k}"${P[p.k] ? ' checked' : ''}><span>${p.l}</span></label>`;
    if (p.t === 'x') return `<label class="fld" style="grid-template-columns:1fr"><span>${p.l}</span><input type="text" id="in_${p.k}" placeholder="for example 12, 26.5, 41" style="width:100%;padding:4px 6px;border:1px solid #B4B2A9;border-radius:6px;font:inherit"></label>`;
    if (p.t === 's') return `<label class="fld"><span>${p.l}</span><select id="in_${p.k}">${p.o.map(o => `<option value="${o[0]}"${P[p.k] === o[0] ? ' selected' : ''}>${o[1]}</option>`).join('')}</select></label>`;
    return `<label class="fld"><span>${p.l}</span><input type="number" id="in_${p.k}" value="${P[p.k]}" step="${p.s}" min="${p.a}" max="${p.b}" inputmode="decimal"></label>`;
  }).join('')}</details>`).join('');
  PD.forEach(p => {
    const el = $('#in_' + p.k);
    if (p.t === 'x') el.value = P[p.k];   // set as a value, never as html (the text can come from a link)
    if (p.t === 'c') el.onchange = () => { P[p.k] = el.checked; syncAuto(); saveHash(); if (p.k === 'fridgeOn' || p.k === 'canOn' || p.k === 'closetOn') buildMovers(); else render(); };
    else if (p.t === 'x') el.oninput = () => { P[p.k] = el.value; saveHash(); render(); };
    else if (p.t === 's') el.onchange = () => { P[p.k] = el.value; saveHash(); render(); };
    else {
      el.oninput = () => { const v = parseFloat(el.value); if (!isNaN(v)) { P[p.k] = clamp(v, p.a, p.b); saveHash(); render(); } };
      el.onchange = () => { const v = parseFloat(el.value); P[p.k] = isNaN(v) ? p.d : clamp(v, p.a, p.b); el.value = P[p.k]; syncAuto(); saveHash(); render(); };
    }
  });
  syncAuto();
}
// put the current sizes into the boxes (after a drag changed them)
function syncInputs() {
  PD.forEach(p => { const el = $('#in_' + p.k); if (!el || document.activeElement === el) return; if (p.t === 'c') el.checked = !!P[p.k]; else el.value = P[p.k]; });
  syncAuto();
}
function syncAuto() {
  PD.filter(p => p.t === 'c').forEach(p => { const el = $('#in_' + p.f); if (el) { el.disabled = !!P[p.k]; if (!P[p.k]) el.value = P[p.f]; } });
}
function setAll(vals) {
  P = Object.assign({}, DEF, vals);
  PD.forEach(p => { const el = $('#in_' + p.k); if (!el) return; if (p.t === 'c') el.checked = !!P[p.k]; else el.value = P[p.k]; });
  syncAuto(); saveHash(); buildMovers();
}
$('#reset').onclick = () => setAll({});

/* ================= link with the sizes in it ================= */
function saveHash() {
  const q = new URLSearchParams(); q.set('view', view);
  PD.forEach(p => { if (P[p.k] !== p.d) q.set(p.k, p.t === 'c' ? (P[p.k] ? '1' : '0') : P[p.k]); });
  const hk = Object.keys(HID).filter(k => HID[k]); if (hk.length) q.set('hide', hk.join(','));
  try { history.replaceState(null, '', '#' + q.toString()); } catch (e) { }
  try { localStorage.setItem('van-state', q.toString()); } catch (e) { }   // kept in this browser: opening the bare file again brings it back
}
function loadHash() {
  let hs = location.hash.replace(/^#/, ''), restored = false;
  if (!hs) { try { hs = localStorage.getItem('van-state') || ''; restored = !!hs; } catch (e) { hs = ''; } }   // a bare file: use what this browser remembers
  const q = new URLSearchParams(hs), vals = {};
  if (VIEWS.some(v => v.id === q.get('view'))) view = q.get('view');
  if (hs) { HID = {}; if (q.has('hide')) q.get('hide').split(',').filter(okId).forEach(k => { HID[k] = true; }); }   // a link or the remembered design decides what is hidden; only a bare file with nothing remembered keeps the older hidden list
  PD.forEach(p => {
    if (!q.has(p.k)) return;
    const raw = q.get(p.k);
    if (p.t === 'c') vals[p.k] = raw === '1';
    else if (p.t === 'x') { if (/^[0-9.,;\s-]*$/.test(raw)) vals[p.k] = raw.slice(0, 400); }   // numbers only
    else if (p.t === 's') { if (p.o.some(o => o[0] === raw)) vals[p.k] = raw; }
    else { const v = parseFloat(raw); if (!isNaN(v)) vals[p.k] = clamp(v, p.a, p.b); }
  });
  P = Object.assign({}, DEF, vals);
  return restored;
}
$('#share').onclick = () => {
  saveHash();
  const url = location.href, msg = $('#sharemsg');
  const done = ok => { msg.textContent = ok ? 'Link copied. It opens this view with these sizes.' : 'Copy this link: ' + url; };
  try { navigator.clipboard.writeText(url).then(() => done(true), () => done(false)); } catch (e) { done(false); }
};

if (loadHash()) saveHash();
applyHidden();
buildTabs(); buildSizes(); buildMovers();
makeZoomable($('#svg'));
</script>
</body>
</html>
