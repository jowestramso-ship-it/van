/* The hub board space (section 1b of the electric page). Two views: (1) the gear box's west face (the outside of its west side), where the TS-30, the AC panel and the fuse block go;
   (2) the inner face of the gear box's east side (against the closet's outside wall, at 73 1/4 in), seen from the battery side, with the Class T holder and the shunt.
   The box (user, 2026-11-30): a top plate on two sides, 25 wide x 20 deep x 17 high with the gear, 49 to 74 in along the wall; the battery under it, the wheel well under its back.
   The plan's sizes come from the plan (pl); the TS-30 is from its listing (9.65 x 7.28 x 4.75 in); the AC panel and the fuse block are accepted at the sizes drawn (user, 2026-11-30: 'The AC panel and fuse block are fine, no need to measure'); the Class T holder and the shunt use typical sizes and are drawn dashed. x = along the wall from the back mark, y = out from the driver wall, z = up. */
const INK = '#1b1a17';
function hubSVG(pl, esc) {
  const g = pl.gear, s = 21, W = 1070, H = 1140, o = [];
  const txt = (x, y, t, st = '') => `<text x="${x}" y="${y}" style="font-size:11.5px;fill:${INK};${st}">${esc(t)}</text>`;
  const defs = `<defs><pattern id="hubhat" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#9a9a94" stroke-width="2"/></pattern></defs>`;
  o.push(defs);
  // ---------------------------------------------------------------- view 1: the gear box's west face, its outer face, seen from the rear doors
  { const X0 = 120, Z0 = 450, PX = y => X0 + s * y, PZ = z => Z0 - s * z;       // y = out from the driver wall (left to right), z = up
    const rect = (y0, y1, z0, z1, a) => `<rect x="${PX(y0)}" y="${PZ(z1)}" width="${s * (y1 - y0)}" height="${s * (z1 - z0)}" ${a}/>`;
    const ctr = (y0, y1, z0, z1, lines, st = '') => lines.map((t, i) => `<text x="${PX((y0 + y1) / 2)}" y="${PZ((z0 + z1) / 2) + 4 + (i - (lines.length - 1) / 2) * 13}" text-anchor="middle" style="font-size:11px;font-weight:${i ? 400 : 700};fill:${INK};${st}">${esc(t)}</text>`).join('');
    const gc = pl.gcab || { y1: 20, z1: 11.75, h: 17, t: .75 };
    o.push(txt(24, 30, 'EF3 · The TS-30, the AC panel and the fuse block go on the west face of the gear box: the outside of its west side, seen from the rear doors (driver wall on the left)', 'font-weight:700;font-size:13px'));
    o.push(txt(24, 48, `The face is ${gc.y1} in out and ${gc.z1} in up (the side, under the top plate), minus the 7 1/4 x 7 3/4 in notch at its back bottom corner (the wheel well).`, 'fill:#5F5E5A'));
    o.push(txt(24, 64, 'It looks into open space under the couch, 49 in from the back mark.', 'fill:#5F5E5A'));
    o.push(rect(0, gc.y1, 0, gc.z1, 'fill="#D9B47A" stroke="#8a6a3a" stroke-width="2.4"'));
    o.push(rect(0, 7.25, 0, 7.75, 'fill="url(#hubhat)" stroke="#6b6b66" stroke-width="1.6"')); o.push(ctr(0, 7.25, 0, 7.75, ['wheel well', '(notch)']));
    o.push(rect(0, gc.y1, gc.z1, gc.z1 + gc.t, 'fill="#E7D3A8" stroke="#8a6a3a" stroke-width="2"')); o.push(txt(PX(.4), PZ(gc.z1 + gc.t) - 6, 'the top plate (the board sits on it, 12 1/2 up). The sides are 3/4 in plywood: screws here go in 5/8 in at most.', 'font-size:10.5px;fill:#5a3a10'));
    // the parts
    const part = (y0, y1, z0, z1, lines, real, col) => { o.push(rect(y0, y1, z0, z1, `fill="${col}" fill-opacity=".95" stroke="${INK}" stroke-width="${real ? 2.4 : 1.6}"${real ? '' : ' stroke-dasharray="5 3"'}`)); o.push(ctr(y0, y1, z0, z1, lines)); };
    part(12.6, 19.85, 1.5, 11.15, ['TS-30', 'transfer switch', '7 1/4 x 9 5/8', '4 3/4 deep', 'on end'], true, '#DCEBFA');
    part(7.45, 12.4, 1.5, 8.5, ['AC panel', '5 x 7, turned', 'on end', '3 deep'], true, '#EDEDED');
    part(.5, 6.5, 8.05, 11.55, ['10-way fuse block', '6 x 3 1/2', '2 deep'], true, '#EDEDED');
    for (let y = 0; y <= 20; y += 5) o.push(`<line x1="${PX(y)}" y1="${Z0}" x2="${PX(y)}" y2="${Z0 + 6}" stroke="${INK}"/>` + txt(PX(y) - 5, Z0 + 20, String(y)));
    o.push(txt(PX(3), Z0 + 38, 'inches out from the driver wall (left) toward the aisle (right)', 'fill:#5F5E5A'));
    for (let z = 0; z <= 10; z += 5) o.push(`<line x1="${X0 - 6}" y1="${PZ(z)}" x2="${X0}" y2="${PZ(z)}" stroke="${INK}"/>` + txt(X0 - 30, PZ(z) + 4, String(z)));
    ['Why here: your words, the parts are on the left side of the box. They stick out about 4 3/4 in (the TS-30), so 6 in west of', 'this face (43 to 49 in along) is kept clear. It is right beside the board: the inverter is at the west edge of the plate, so its', 'AC out goes over the plate edge to the TS-30 (a few inches), and the shore charger’s AC in comes from the AC panel the same way.', 'The face is nearly full (the TS-30 and the AC panel side by side take 12 3/4 of the 12 3/4 in in front of the notch): the AC panel and the fuse', 'block are accepted at the sizes drawn (user, 2026-11-30: no need to measure). The shore inlet (9 in along, 15 3/4 up) is about', '35 in away. The 12 V circuits leave from the fuse block and the 120 V ones from the AC panel, up past the plate edge to the', 'free band above S2 (13 3/4 to 19 1/2 up).'].forEach((t, i) => o.push(txt(24, Z0 + 62 + i * 15, t, 'font-size:11px')));
  }
  // ---------------------------------------------------------------- view 2: the inner face of the gear box's east side, seen from the battery side
  { const X0 = 60, Z0 = 1040, PX = y => X0 + s * y, PZ = z => Z0 - s * z;
    const rect = (y0, y1, z0, z1, a) => `<rect x="${PX(y0)}" y="${PZ(z1)}" width="${s * (y1 - y0)}" height="${s * (z1 - z0)}" ${a}/>`;
    const ctr = (y0, y1, z0, z1, lines, st = '') => lines.map((t, i) => `<text x="${PX((y0 + y1) / 2)}" y="${PZ((z0 + z1) / 2) + 4 + (i - (lines.length - 1) / 2) * 13}" text-anchor="middle" style="font-size:11px;font-weight:${i ? 400 : 700};fill:${INK};${st}">${esc(t)}</text>`).join('');
    const gc = pl.gcab || { y1: 20, z1: 11.75, h: 17, t: .75 };
    o.push(txt(24, 590, 'EF4 · The DC parts stay by the battery: the inner face of the gear box’s east side (at 73 1/4 in), seen from the battery side', 'font-weight:700;font-size:13px'));
    o.push(txt(24, 608, `Driver wall on the left, aisle on the right. ${gc.y1} in out and ${gc.z1} in up. Only the corner above the wheel well and the strip in front of the battery are free: the battery is 1/4 in off this face.`, 'fill:#5F5E5A'));
    o.push(rect(0, gc.y1, 0, gc.z1, 'fill="#F3E6CC" stroke="#8a6a3a" stroke-width="2.2"'));
    o.push(rect(0, 7.25, 0, 7.75, 'fill="url(#hubhat)" stroke="#6b6b66" stroke-width="1.6"')); o.push(ctr(0, 7.25, 0, 7.75, ['wheel well', '(notch)']));
    o.push(rect(7, 17, 0, 9.5, 'fill="#E4E4E0" fill-opacity=".92" stroke="#6b6b66" stroke-width="1.6" stroke-dasharray="6 4"')); o.push(ctr(7, 17, 0, 9.5, ['battery', '1/4 in off the face']));
    o.push(rect(0, gc.y1, gc.z1, gc.z1 + gc.t, 'fill="#E7D3A8" stroke="#8a6a3a" stroke-width="2"')); o.push(txt(PX(.4), PZ(gc.z1 + gc.t) - 6, 'the top plate, seen edge on (the gear is on it, above this drawing)', 'font-size:10.5px;fill:#5a3a10'));
    const part = (y0, y1, z0, z1, lines, col) => { o.push(rect(y0, y1, z0, z1, `fill="${col}" fill-opacity=".9" stroke="${INK}" stroke-width="1.6" stroke-dasharray="5 3"`)); o.push(ctr(y0, y1, z0, z1, lines)); };
    part(.75, 6.25, 8.2, 10.7, ['Class T holder', '5 1/2 x 2 1/2 (typical)'], '#EDEDED');
    part(17.2, 19.8, 2.5, 7.5, ['500 A', 'shunt', '3 x 5', 'on end'], '#EDEDED');
    o.push(rect(7, 17, 9.5, gc.z1, 'fill="none" stroke="#2E7D32" stroke-width="2" stroke-dasharray="8 4"')); o.push(ctr(7, 17, 9.5, gc.z1, ['2 1/4 in over the battery:', 'the lugs and the cables']));
    for (let y = 0; y <= 20; y += 5) o.push(`<line x1="${PX(y)}" y1="${Z0}" x2="${PX(y)}" y2="${Z0 + 6}" stroke="${INK}"/>` + txt(PX(y) - 5, Z0 + 20, String(y)));
    o.push(txt(PX(5), Z0 + 38, 'inches out from the driver wall', 'fill:#5F5E5A'));
    for (let z = 0; z <= 10; z += 5) o.push(`<line x1="54" y1="${PZ(z)}" x2="60" y2="${PZ(z)}" stroke="${INK}"/>` + txt(24, PZ(z) + 4, String(z)));
    const side = ['Why not one big board here:', 'the face is only 20 x 11 3/4 in and the battery', 'stands 1/4 in off it, so only the corner above', 'the wheel well (7 1/4 x 4, the Class T holder)', 'and the strip in front of the battery (the shunt,', 'on end) are free. The Class T stays within 7 in', 'of the battery post. The bus bars are on the plate', 'above, the TS-30, the AC panel and the fuse', 'block on the west face (EF3).', '', 'Both parts here are my choice of place and typical', 'sizes: the box is new (2026-11-30) and the old', 'closet panel they were on is now behind its side.'];
    side.forEach((t, i) => o.push(txt(640, 665 + i * 15, t, i === 0 ? 'font-weight:700' : 'font-size:11px')));
    o.push(txt(24, 1108, 'Dashed parts use typical sizes (my choice of place too). The TS-30 is from its listing; the AC panel and the fuse block (EF3) are accepted at the sizes drawn.', 'font-size:10.5px;fill:#5F5E5A'));
  }
  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Hub board space: a bigger board on the driver wall under the couch, and the closet end panel with its free zones"><style>text{font-family:-apple-system,"Segoe UI",sans-serif}</style>${o.join('')}</svg>`;
}

const TRAY_PARTS = [
  { k: 'inv', n: 'BELTTT inverter 2000 W', short: ['BELTTT', 'inverter', '2000 W'], x0: 49.0, x1: 57.0, z0: 3.5, z1: 17.3, h: 3.9, c: 0xFFB45A, col: '#FFD9A8' },
  { k: 'dc', n: 'LiTime 60 A DC-DC charger', short: ['LiTime 60 A DC-DC', '(turned end for end:', 'input on the right)'], x0: 60.6, x1: 71.8, z0: 2.3, z1: 8.9, h: 4.5, c: 0x4F8FE0, col: '#CFE3FA' },
  { k: 'ch', n: 'VEVOR 80 A shore charger', short: ['VEVOR 80 A', 'shore charger'], x0: 62.9, x1: 73.2, z0: 11.2, z1: 18.8, h: 4, c: 0x4CAF6A, col: '#D5EFD9' },
  { k: 'rb', n: 'red (+) bus bar', short: ['red', 'bus'], x0: 57.7, x1: 59.9, z0: 3.6, z1: 8.4, h: 1.6, c: 0xD93025, col: '#F6C9C9' },
  { k: 'bb', n: 'black (\u2212) bus bar', short: ['black', 'bus'], x0: 57.8, x1: 59.6, z0: 14.4, z1: 18.7, h: 1.6, c: 0x2B2B2B, col: '#CFCFD9' },
  { k: 'br', n: '100 A breaker (the DC-DC\u2019s input)', short: ['100 A', 'brkr'], x0: 71.8, x1: 74.0, z0: 1.5, z1: 4.0, h: 3, c: 0x9C4FD0, col: '#E6D2F2' }];
// ---------------------------------------------------------------- section 1c: the user's real board (photo IMG_0143) on the gear box's top plate, seen from above
function trayTopSVG(pl, esc) {
  const g = pl.gear, gc = pl.gcab || { x0: 49, x1: 74, y1: 20, t: .75, leftParts: 4.75, leftClear: 6 }, s = 19, X0 = 70, Y0 = 118, W = 1070, H = 900, o = [];
  const PX = x => X0 + s * (x - 31), PY = y => Y0 + s * y;
  const rect = (x0, x1, y0, y1, a) => `<rect x="${PX(x0)}" y="${PY(y0)}" width="${s * (x1 - x0)}" height="${s * (y1 - y0)}" ${a}/>`;
  const txt = (x, y, t, st = '') => `<text x="${x}" y="${y}" style="font-size:11.5px;fill:#1b1a17;${st}">${esc(t)}</text>`;
  const ctr = (x0, x1, y0, y1, lines, st = '') => lines.map((t, i) => `<text x="${PX((x0 + x1) / 2)}" y="${PY((y0 + y1) / 2) + 4 + (i - (lines.length - 1) / 2) * 13}" text-anchor="middle" style="font-size:11px;font-weight:${i ? 400 : 700};fill:#1b1a17;${st}">${esc(t)}</text>`).join('');
  o.push(`<defs><pattern id="trhat" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#9a9a94" stroke-width="2"/></pattern><marker id="trar" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0 0 L9 4.5 L0 9 Z" fill="#1b1a17"/></marker></defs>`);
  o.push(txt(24, 28, 'EF5 · 1c. Your real board on the gear box’s top plate, seen from above (rear doors on the left, the driver wall at the top, the aisle at the bottom)', 'font-weight:700;font-size:13px'));
  o.push(txt(24, 46, 'Positions come from your photo, scaled with the inverter and the shore charger as rulers: good to about 2 in. The dashed grey box is the battery under the plate.', 'fill:#5F5E5A'));
  o.push(rect(31, 78, 0, 26.5, 'fill="#F3EFE4" stroke="none"'));
  o.push(`<line x1="${PX(31)}" y1="${PY(0)}" x2="${PX(78)}" y2="${PY(0)}" stroke="#1b1a17" stroke-width="3"/>`); o.push(txt(PX(31) + 4, PY(0) - 6, 'driver wall', 'font-weight:700'));
  o.push(rect(42, 76, 0, 7, 'fill="url(#trhat)" stroke="#6b6b66" stroke-width="1.5"'));
  o.push(rect(52, 73, 7, 17, 'fill="#E4E4E0" fill-opacity=".9" stroke="#6b6b66" stroke-width="1.6" stroke-dasharray="6 4"'));
  o.push(txt(PX(53), PY(16.2), 'battery under the plate', 'font-size:10px;fill:#5a5a55'));
  o.push(rect(74, 76.4, 0, 26, 'fill="#8a5a2b"')); o.push(txt(PX(72), PY(26) + 16, 'closet', 'font-size:10.5px;fill:#6b3a00'));
  o.push(rect(gc.x0, gc.x1, 0, gc.y1, 'fill="#E7D3A8" fill-opacity=".6" stroke="#8a6a3a" stroke-width="2.2" stroke-dasharray="7 4"'));
  o.push(rect(gc.x0, gc.x0 + gc.t, 0, gc.y1, 'fill="#8a5a2b"')); o.push(rect(gc.x1 - gc.t, gc.x1, 0, gc.y1, 'fill="#8a5a2b"'));
  o.push(txt(PX(gc.x0 + .25), PY(gc.y1) + 14, 'the top plate (3/4 in plywood on two sides): ' + (gc.x1 - gc.x0).toFixed(1) + ' x ' + gc.y1.toFixed(1) + ' in, ' + gc.x0.toFixed(1) + ' to ' + gc.x1.toFixed(1) + ' along, 0 to ' + gc.y1.toFixed(1) + ' out', 'font-size:10.5px;font-weight:700;fill:#6b3a00'));
  // the parts, mapped from the photo (van x = 50.1 + board x, van y = 2.8 + board y)
  TRAY_PARTS.forEach(q => { o.push(rect(q.x0, q.x1, q.z0, q.z1, `fill="${q.col}" fill-opacity=".93" stroke="#1b1a17" stroke-width="2"`)); o.push(ctr(q.x0, q.x1, q.z0, q.z1, q.short)); });
  // the parts on the west face (they stick out toward the rear doors) and the clear zone beside them
  o.push(rect(gc.x0 - gc.leftClear, gc.x0, 0, gc.y1, 'fill="#B3261E" fill-opacity=".05" stroke="#B3261E" stroke-width="2" stroke-dasharray="8 4"')); o.push(txt(PX(gc.x0 - gc.leftClear) + 3, PY(gc.y1) - 5, 'kept clear 6 in', 'font-size:10px;font-weight:700;fill:#B3261E'));
  o.push(rect(gc.x0 - 4.75, gc.x0, 12.6, 19.85, 'fill="#DCEBFA" fill-opacity=".95" stroke="#1b1a17" stroke-width="2"')); o.push(ctr(gc.x0 - 4.75, gc.x0, 12.6, 19.85, ['TS-30']));
  o.push(rect(gc.x0 - 3, gc.x0, 7.45, 12.4, 'fill="#EDEDED" fill-opacity=".95" stroke="#1b1a17" stroke-width="1.6" stroke-dasharray="5 3"')); o.push(ctr(gc.x0 - 3, gc.x0, 7.45, 12.4, ['AC', 'panel']));
  o.push(rect(gc.x0 - 2, gc.x0, .5, 6.5, 'fill="#EDEDED" fill-opacity=".95" stroke="#1b1a17" stroke-width="1.6" stroke-dasharray="5 3"')); o.push(ctr(gc.x0 - 2, gc.x0, .5, 6.5, ['fuse', 'blk']));
  // the Class T holder on the east side's inner face (under the plate, above the wheel well), the shunt in front of the battery
  o.push(rect(71.25, 73.25, .75, 6.25, 'fill="#EDEDED" fill-opacity=".9" stroke="#1b1a17" stroke-width="1.6" stroke-dasharray="4 3"'));
  o.push(rect(71.25, 73.25, 17.2, 19.8, 'fill="#EDEDED" fill-opacity=".9" stroke="#1b1a17" stroke-width="1.6" stroke-dasharray="4 3"'));
  o.push(txt(PX(53), PY(21.6), 'under the plate on the east side’s inner face: the Class T holder (at 1 to 6 out) and the shunt (at 17 to 20 out)', 'font-size:10px'));
  for (let x = 35; x <= 75; x += 5) o.push(`<line x1="${PX(x)}" y1="${PY(26.5)}" x2="${PX(x)}" y2="${PY(26.5) + 5}" stroke="#1b1a17"/>` + txt(PX(x) - 7, PY(26.5) + 36, String(x)));
  o.push(txt(PX(46), PY(26.5) + 54, 'inches along the wall from the back mark', 'fill:#5F5E5A'));
  const notes = [
    'What this shows',
    '1. Your arrangement fits the plate: about 24 x 17 1/2 in (the photo’s board with the parts hanging over its edges) on the 25 x 20 in top plate,',
    '    with about 1/2 in at the east end and 2 1/2 in at the front. Mount the parts on the plate itself.',
    '2. The red bus bar sits over the battery, so the battery cables are a few inches long, as the plan wanted (the plate is 2 1/4 in over the battery top).',
    '3. Not on the plate: the Class T fuse and the shunt (on the east side’s inner face, by the battery, so the Class T stays within 7 in of the post);',
    '    the TS-30, the AC panel and the fuse block (on the box’s west face, sticking out 4 3/4 in toward the rear doors: keep 6 in clear there).',
    '4. Everything that runs to the plate keeps a slack loop of about 6 in at each unit (the box does not move): the two battery cables, the starter battery cable',
    '    (with its 100 A breaker), the shore AC to the shore charger, the inverter AC out, the 12 V feed (WR13) and the remote cable.',
    '    The inverter is at the west edge of the plate, so its AC out goes over the edge to the TS-30 a few inches away.',
    '5. To check: the board size (measure it), the real size of the DC-DC (the plan had 16 x 9, the photo looks closer to 11 x 6 1/2),',
    '    the cable (the photo shows 1/0 where the plan has 2/0), and the real size of the Class T holder and the shunt (typical sizes). The AC panel and the fuse block are accepted at the sizes drawn.'];
  notes.forEach((t, i) => o.push(txt(24, 690 + i * 16, t, i === 0 ? 'font-weight:700;font-size:13px' : 'font-size:11.5px')));
  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Your real board on the gear box top plate, seen from above"><style>text{font-family:-apple-system,"Segoe UI",sans-serif}</style>${o.join('')}</svg>`;
}
module.exports = { hubSVG, trayTopSVG, TRAY_PARTS };
