/* The 3D interior, drawn from the plan's own sizes (D is filled in by interior.js).
   Units are inches. X runs from the back (the rear doors are at -6) to the cab (154); Y is up; Z runs across from the driver wall (0) to the passenger wall (68). */
(function () {
  const P = D.P, L = D.L, VW = P.vanW, WEND = P.cab;
  const canvas = document.getElementById('c');
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.outputEncoding = THREE.sRGBEncoding;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xc8d8e8);
  const camera = new THREE.PerspectiveCamera(72, 16 / 9, .5, 700);

  let seed = 20240607; const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const rgb = (c, f) => { const r = Math.min(255, Math.max(0, Math.round(((c >> 16) & 255) * f))), g = Math.min(255, Math.max(0, Math.round(((c >> 8) & 255) * f))), b = Math.min(255, Math.max(0, Math.round((c & 255) * f))); return `rgb(${r},${g},${b})`; };
  function canvasTex(w, h, fn) { const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; return t; }
  function noise(g, w, h, amp) { const id = g.getImageData(0, 0, w, h), d = id.data; for (let i = 0; i < d.length; i += 4) { const n = (rnd() - .5) * amp; d[i] += n; d[i + 1] += n; d[i + 2] += n; } g.putImageData(id, 0, 0); }
  // light stained wood: grain runs one way (vertical = along v)
  function woodTex(base, vertical) {
    return canvasTex(512, 512, (g, w, h) => {
      g.fillStyle = rgb(base, 1); g.fillRect(0, 0, w, h);
      for (let i = 0; i < 300; i++) {
        g.strokeStyle = rgb(base, .8 + rnd() * .34); g.globalAlpha = .12 + rnd() * .3; g.lineWidth = .5 + rnd() * 2.2; g.beginPath();
        const o = rnd() * (vertical ? w : h), a = () => (rnd() - .5) * 14;
        if (vertical) { g.moveTo(o, -4); g.bezierCurveTo(o + a(), h * .3, o + a(), h * .66, o + a(), h + 4); } else { g.moveTo(-4, o); g.bezierCurveTo(w * .3, o + a(), w * .66, o + a(), w + 4, o + a()); }
        g.stroke();
      }
      g.globalAlpha = 1;
      for (let k = 0; k < 5; k++) { const x = rnd() * w, y = rnd() * h; const gr = g.createRadialGradient(x, y, 1, x, y, 14 + rnd() * 10); gr.addColorStop(0, rgb(base, .72)); gr.addColorStop(1, rgb(base, 1)); g.globalAlpha = .35; g.fillStyle = gr; g.beginPath(); g.ellipse(x, y, vertical ? 7 : 20, vertical ? 20 : 7, 0, 0, 7); g.fill(); }
      g.globalAlpha = 1; noise(g, w, h, 9);
    });
  }
  // floor planks 7 in wide, grain along x (u); one tile = 48 in
  function plankTex(base) {
    return canvasTex(512, 512, (g, w, h) => {
      const pw = 512 * 7 / 48; let y = 0, k = 0;
      while (y < h) { const f = .86 + rnd() * .26; g.fillStyle = rgb(base, f); g.fillRect(0, y, w, pw + 1);
        for (let i = 0; i < 26; i++) { g.strokeStyle = rgb(base, f * (.82 + rnd() * .3)); g.globalAlpha = .25; g.lineWidth = .6 + rnd() * 1.4; g.beginPath(); const yy = y + rnd() * pw; g.moveTo(0, yy); g.bezierCurveTo(w * .3, yy + rnd() * 3 - 1.5, w * .6, yy + rnd() * 3 - 1.5, w, yy); g.stroke(); }
        g.globalAlpha = 1; const j = rnd() * w; g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(j, y, 1.4, pw);
        g.fillStyle = 'rgba(0,0,0,.45)'; g.fillRect(0, y, w, 1.2); y += pw; k++; }
      noise(g, w, h, 8);
    });
  }
  function stoneTex(base) { return canvasTex(256, 256, (g, w, h) => { g.fillStyle = rgb(base, 1); g.fillRect(0, 0, w, h); for (let i = 0; i < 1600; i++) { g.fillStyle = rgb(base, .8 + rnd() * .45); g.globalAlpha = .4; g.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 2.5, 1 + rnd() * 2.5); } g.globalAlpha = 1; noise(g, w, h, 7); }); }
  function fabricTex(base) { return canvasTex(128, 128, (g, w, h) => { g.fillStyle = rgb(base, 1); g.fillRect(0, 0, w, h); for (let i = 0; i < 128; i += 2) { g.fillStyle = 'rgba(255,255,255,.06)'; g.fillRect(i, 0, 1, h); g.fillStyle = 'rgba(0,0,0,.05)'; g.fillRect(0, i, w, 1); } noise(g, w, h, 12); }); }
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const STAIN = 0xd9bb8a;
  const MT = {
    wall: std({ map: woodTex(STAIN, true), roughness: .72 }),
    wood: std({ map: woodTex(STAIN - 0x0a0a0a, true), roughness: .62 }),
    woodH: std({ map: woodTex(STAIN - 0x0a0a0a, false), roughness: .62 }),
    ply: std({ map: woodTex(0xbfc2c6, false), roughness: .8 }),               // the ceiling plywood under the planks: light grey
    cedar: std({ map: woodTex(0xddc397, false), roughness: .66 }),            // the ceiling planks: a light wood color
    floor: std({ map: plankTex(0x8c8378), roughness: .55 }),
    counter: std({ map: stoneTex(0x80838a), roughness: .38, metalness: .05 }),
    fabric: std({ map: fabricTex(0xc9bfae), roughness: .95 }),
    pillow: std({ map: fabricTex(0x8fa596), roughness: .95 }),
    pillow2: std({ map: fabricTex(0xb78f6b), roughness: .95 }),
    white: std({ color: 0xeceeef, roughness: .45 }),
    sheet: std({ color: 0xf1f3f2, roughness: .35 }),                          // the PVC paneling sheet in the stall
    fridge: std({ color: 0xe3e6e9, roughness: .34, metalness: .12 }),
    black: std({ color: 0x1d1f22, roughness: .55 }),
    greyFront: std({ color: 0x8b8e93, roughness: .38, metalness: .3 }),
    glass: std({ color: 0x131a22, roughness: .1, metalness: .6 }),
    winGlass: std({ color: 0xa9bccb, roughness: .05, metalness: .15, transparent: true, opacity: .32 }),
    steel: std({ color: 0xc4c9cf, roughness: .35, metalness: .45 }),
    dark: std({ color: 0x35302a, roughness: .9 }),
    gap: std({ color: 0x7a6040, roughness: 1 }),
    seat: std({ color: 0x2b2d31, roughness: .9 }),
    curtain: std({ color: 0xece7da, roughness: .95, side: THREE.DoubleSide }),
    jar: std({ color: 0xcfe3ea, roughness: .08, metalness: .1, transparent: true, opacity: .55 }),
    lid: std({ color: 0xc9a24d, roughness: .4, metalness: .7 }),
    glow: new THREE.MeshBasicMaterial({ color: 0xffe2a8 }),
    glowSoft: new THREE.MeshBasicMaterial({ color: 0xffd08a }),
    sky: new THREE.MeshBasicMaterial({ map: canvasTex(8, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#8fb6e0'); gr.addColorStop(.5, '#dbe9f6'); gr.addColorStop(.58, '#e9efe6'); gr.addColorStop(.6, '#8fa27c'); gr.addColorStop(1, '#6f8160'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }) }),
    ground: std({ color: 0x7d8a6e, roughness: 1 }),
  };
  // THE LOOKS (user, 2026-11-14: 'Show me the dark modern look in 3D', one of three looks offered): the lower cabinets (couch base, gear box, dinette benches, fridge base, the counter run) have their own materials, so a look can colour them apart from the wood uppers; the plan keeps its colours
  MT.low = std({ map: MT.wood.map, roughness: .62 }); MT.lowH = std({ map: MT.woodH.map, roughness: .62 });
  const wallMats = [], ptLights = []; let hemiL = null, sunL = null;
  const add = m => { scene.add(m); return m; };
  // box between coordinates, with UVs scaled so one texture tile is T inches
  function bx(x0, x1, y0, y1, z0, z1, mat, T, o) {
    o = o || {}; const w = x1 - x0, h = y1 - y0, d = z1 - z0, g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv, T0 = T || 36;
    const sc = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
    for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; uv.setXY(i, uv.getX(i) * sc[f][0] / T0, uv.getY(i) * sc[f][1] / T0); }
    const m = new THREE.Mesh(g, mat); m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    m.castShadow = o.cast !== false; m.receiveShadow = o.recv !== false; return add(m);
  }
  // a quad from four points (counter-clockwise from the room side does not matter: double sided)
  function surf(pts, mat, T, o) {
    o = o || {}; const g = new THREE.BufferGeometry(), A = pts[0], B = pts[1], C = pts[2], Dd = pts[3], ab = A.distanceTo(B) / T, bc = B.distanceTo(C) / T;
    g.setAttribute('position', new THREE.Float32BufferAttribute([A, B, C, A, C, Dd].flatMap(p => [p.x, p.y, p.z]), 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, ab, 0, ab, bc, 0, 0, ab, bc, 0, bc], 2)); g.computeVertexNormals();
    const sm = mat.clone ? Object.assign(mat.clone(), { side: THREE.DoubleSide }) : mat; if (mat === MT.wall) wallMats.push(sm); const m = new THREE.Mesh(g, sm); m.receiveShadow = true; m.castShadow = o.cast !== false; return add(m);
  }
  const V = (x, y, z) => new THREE.Vector3(x, y, z);

  /* ---------- the roof: ceiling arc, plywood, slats ---------- */
  const rz = y => { const a = D.roofY, s = D.roofS; const i = Math.max(0, Math.min(a.length - 1, y / s)), i0 = Math.floor(i), i1 = Math.min(a.length - 1, i0 + 1); return a[i0] + (a[i1] - a[i0]) * (i - i0); };
  const bare = z => rz(z), fin = z => rz(z) - L.lining, plyU = z => rz(z) - (P.blkOn ? P.blkT : 0) - P.plyT;   // the plywood is under the 1/2 in furring strips
  const XB = -6, XE = WEND;
  { // plywood underside plane in 2 in strips (shows through the gaps between the slats)
    for (let z = 0; z < VW; z += 2) { const z1 = Math.min(VW, z + 2); surf([V(XB, plyU(z), z), V(XE, plyU(z), z), V(XE, plyU(z1), z1), V(XB, plyU(z1), z1)], MT.ply, 36); }
    D.L.slatY.forEach((sy, k) => {
      const zc = sy + P.slatW / 2, yb = fin(zc), yt = plyU(zc), sl = (fin(zc + 1) - fin(zc - 1)) / 2, cuts = [];
      [L.fan, L.ac].forEach((c, ci) => { const off = ci ? 3.125 : 0; if (zc + P.slatW / 2 > c.y - c.w / 2 && zc - P.slatW / 2 < c.y + c.w / 2) cuts.push([c.x - c.w / 2 - 6, c.x + c.w / 2 - 6]); });
      (D.L.slatBlk[k] || []).forEach(b => cuts.push([b[0] - 6, b[1] - 6]));   // the slat stops at the wall cabinets and the closet, which reach the plywood
      L.lights.forEach(l => { if (l.k === k) cuts.push([l.x - P.lightGap / 2 - 6, l.x + P.lightGap / 2 - 6]); });   // the slat is cut away at each light: the puck clips into the plywood alone
      cuts.sort((a, b) => a[0] - b[0]); let x = XB; const segs = [];
      cuts.forEach(c => { if (c[0] > x) segs.push([x, c[0]]); x = Math.max(x, c[1]); }); if (x < XE) segs.push([x, XE]);
      segs.forEach(s => { const m = bx(s[0], s[1], -P.slatT / 2, P.slatT / 2, -P.slatW / 2, P.slatW / 2, MT.cedar, 30); m.position.set((s[0] + s[1]) / 2, (yb + yt) / 2, zc); m.rotation.x = -Math.atan(sl); });
    });
  }
  // fan trim ring and A/C indoor panel in their cutouts
  { const f = L.fan, a = L.ac, yf = fin(f.y), ya = fin(a.y);
    bx(f.x - 6 - 8, f.x - 6 + 8, yf - .7, yf, f.y - 8, f.y + 8, MT.white, 20); bx(f.x - 6 - 5.5, f.x - 6 + 5.5, yf - .9, yf - .65, f.y - 5.5, f.y + 5.5, MT.black, 20);
    bx(a.x - 6 - 7.5, a.x - 6 + 7.5, ya - .8, ya, a.y - 5.5, a.y + 5.5, MT.white, 20); for (let i = 0; i < 6; i++) bx(a.x - 6 - 6, a.x - 6 + 6, ya - 1, ya - .78, a.y - 4 + i * 1.5, a.y - 3.3 + i * 1.5, MT.black, 20);
  }
  /* ---------- floor, walls, ends ---------- */
  bx(XB, WEND + 70, -1, 0, 0, VW, MT.floor, 48, { cast: false });
  const hw = bare(0) - L.lining;                 // finished ceiling height at the walls
  if (L.win) { // driver wall with the side window cut out of it (the hole is the cutout: the slider's frame outline)
    const w = L.win, sh = new THREE.Shape(), hole = new THREE.Path();
    sh.moveTo(XB, 0); sh.lineTo(XE, 0); sh.lineTo(XE, hw); sh.lineTo(XB, hw); sh.lineTo(XB, 0);
    hole.moveTo(w.cx0, w.cz0); hole.lineTo(w.cx1, w.cz0); hole.lineTo(w.cx1, w.cz1); hole.lineTo(w.cx0, w.cz1); hole.lineTo(w.cx0, w.cz0); sh.holes.push(hole);
    const g = new THREE.ShapeGeometry(sh), pos = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getX(i) / 48, pos.getY(i) / 48);
    const wm = Object.assign(MT.wall.clone(), { side: THREE.DoubleSide }); wallMats.push(wm); const m = new THREE.Mesh(g, wm); m.castShadow = true; m.receiveShadow = true; add(m);
    // the reveal (the inside faces of the 1 1/2 in frame strips, 3 5/8 in of blocks plus the planks), the black slider frame and the glass behind them
    const RD = 4.5, FW = 1.1, FD = 1.4, zi = -RD - FD;
    bx(w.cx0, w.cx1, w.cz0 - .75, w.cz0, -RD, 0, MT.wood, 24); bx(w.cx0, w.cx1, w.cz1, w.cz1 + .75, -RD, 0, MT.wood, 24);
    bx(w.cx0 - .75, w.cx0, w.cz0 - .75, w.cz1 + .75, -RD, 0, MT.wood, 24); bx(w.cx1, w.cx1 + .75, w.cz0 - .75, w.cz1 + .75, -RD, 0, MT.wood, 24);
    bx(w.cx0, w.cx1, w.cz0, w.cz0 + FW, zi, -RD, MT.black, 20); bx(w.cx0, w.cx1, w.cz1 - FW, w.cz1, zi, -RD, MT.black, 20);
    bx(w.cx0, w.cx0 + FW, w.cz0, w.cz1, zi, -RD, MT.black, 20); bx(w.cx1 - FW, w.cx1, w.cz0, w.cz1, zi, -RD, MT.black, 20);
    bx(w.cx0 + FW, w.cx1 - FW, w.cz0 + FW, w.cz1 - FW, -RD - .9, -RD - .8, MT.winGlass, 20, { cast: false });
    bx(w.div - .7, w.div + .7, w.cz0 + FW, w.cz1 - FW, zi, -RD, MT.black, 20);            // the divider between the fixed glass and the slider
    bx(w.div + 1.2, w.div + 3.2, (w.cz0 + w.cz1) / 2 - 2.5, (w.cz0 + w.cz1) / 2 + 2.5, -RD + .02, -RD + .5, MT.black, 12);   // the latch on the slider
    // outside, seen through the window: the sky and the ground on the driver side
    bx(XB, WEND + 60, -2, -1, -400, -RD - FD, MT.ground, 48, { cast: false });
    const skyD = new THREE.Mesh(new THREE.PlaneGeometry(500, 300), MT.sky); skyD.position.set(130, 80, -170); add(skyD);
  } else surf([V(XB, 0, 0), V(XE, 0, 0), V(XE, hw, 0), V(XB, hw, 0)], MT.wall, 48);   // driver wall
  { // passenger wall with the sliding door opening and the nook recess cut out
    const sh = new THREE.Shape(); sh.moveTo(XB, 0); sh.lineTo(P.doorX, 0); sh.lineTo(P.doorX, P.slideH); sh.lineTo(WEND, P.slideH); sh.lineTo(WEND, hw); sh.lineTo(XB, hw); sh.lineTo(XB, 0);
    const nk = D.nook; const hole = new THREE.Path(); hole.moveTo(nk[0], P.counterH); hole.lineTo(nk[1], P.counterH); hole.lineTo(nk[1], P.counterH + P.nookH); hole.lineTo(nk[0], P.counterH + P.nookH); hole.lineTo(nk[0], P.counterH); sh.holes.push(hole);
    { const sx0 = L.snx[0], sx1 = L.snx[1], sy0 = P.snookTop - P.snookH, sy1 = P.snookTop, h2 = new THREE.Path(); h2.moveTo(sx0, sy0); h2.lineTo(sx1, sy0); h2.lineTo(sx1, sy1); h2.lineTo(sx0, sy1); h2.lineTo(sx0, sy0); sh.holes.push(h2); }
    const g = new THREE.ShapeGeometry(sh), pos = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getX(i) / 48, pos.getY(i) / 48);
    const wm = Object.assign(MT.wall.clone(), { side: THREE.DoubleSide }); wallMats.push(wm); const m = new THREE.Mesh(g, wm); m.position.z = VW; m.castShadow = true; m.receiveShadow = true; add(m);
  }
  // sheet joints every 48 in
  for (let x = XB + 48; x < WEND; x += 48) { bx(x - .04, x + .04, 0, hw - .1, -.02, .02, MT.gap, 8, { cast: false }); if (x < P.doorX - 1 || x > WEND) bx(x - .04, x + .04, 0, hw - .1, VW - .02, VW + .02, MT.gap, 8, { cast: false }); }
  // outside, seen through the sliding door and the windshield
  bx(P.doorX - 2, WEND + 60, -2, -1, VW, VW + 400, MT.ground, 48, { cast: false });
  const skyS = new THREE.Mesh(new THREE.PlaneGeometry(500, 300), MT.sky); skyS.position.set(130, 80, VW + 170); skyS.rotation.y = Math.PI; add(skyS);
  const skyF = new THREE.Mesh(new THREE.PlaneGeometry(260, 160), MT.sky); skyF.position.set(WEND + 90, 70, 34); skyF.rotation.y = -Math.PI / 2; add(skyF);
  // rear doors: two white leaves with small dark windows
  bx(XB - .6, XB, 0, hw, 0, VW / 2 - .15, MT.white, 40); bx(XB - .6, XB, 0, hw, VW / 2 + .15, VW, MT.white, 40);
  bx(XB, XB + .1, 44, 66, 8, 28, MT.glass, 20, { cast: false }); bx(XB, XB + .1, 44, 66, 40, 60, MT.glass, 20, { cast: false });
  // the cab beyond the open end: seat backs and a dark floor and roof so it does not look empty
  bx(WEND, WEND + 62, -1, -.5, 0, VW, MT.seat, 40, { cast: false });
  bx(WEND, WEND + 62, 0, 80, -1, 0, MT.seat, 40, { cast: false }); bx(WEND, WEND + 62, 0, 80, VW, VW + 1, MT.seat, 40, { cast: false }); bx(WEND, WEND + 62, 78, 80, 0, VW, MT.seat, 40, { cast: false }); bx(WEND, WEND + .5, 52, 80, 0, VW, MT.seat, 40, { cast: false });
  /* ---------- soft LED strip around the ceiling edge ---------- */
  { const y = hw - .5, e = .9;
    // the driver side run: on the top front of the wall cabinets when they go up to the ceiling (user, 2026-11-28), else along the wall top
    if (P.cabToCeil) L.cabs.forEach(c => { const yf = plyU(P.cabDepth) - 1.6; bx(c[0] + .3, c[1] - .3, yf, yf + .5, P.cabDepth, P.cabDepth + .35, MT.glowSoft, 8, { cast: false }); }); else bx(XB + .2, WEND, y, y + .35, e, e + .55, MT.glowSoft, 8, { cast: false });
    bx(XB + .2, WEND, y, y + .35, VW - e - .55, VW - e, MT.glowSoft, 8, { cast: false }); bx(XB + e, XB + e + .55, y, y + .35, e, VW - e, MT.glowSoft, 8, { cast: false }); }

  /* ---------- driver side: couch, closet, dinette, wall cabinets ---------- */
  const handle = (x, y, z, len, vertical, face) => { const h = bx(x - (vertical ? .22 : len / 2), x + (vertical ? .22 : len / 2), y - (vertical ? len / 2 : .22), y + (vertical ? len / 2 : .22), z, z + .55 * face, MT.black, 4, { cast: false }); return h; };
  // wall cabinets (front faces the aisle at z = depth); doors with gaps and pulls
  // a box that goes all the way up to the plywood ceiling (user, 2026-11-28 and 29: the wall cabinets and the closet): its top follows the curve of the roof, so the front is taller than the back; the shape is drawn across (z) and up (y) and extruded along the wall
  const ceilBox = (x0, x1, yBot, depth, mat) => {
    const sh = new THREE.Shape(); sh.moveTo(0, yBot); sh.lineTo(-depth, yBot);
    for (let z = depth; z >= -.001; z -= 1) sh.lineTo(-z, plyU(Math.max(0, z)) - .03);
    sh.lineTo(0, plyU(0) - .03); sh.lineTo(0, yBot);
    const g = new THREE.ExtrudeGeometry(sh, { depth: x1 - x0, bevelEnabled: false }); g.rotateY(Math.PI / 2); g.translate(x0, 0, 0);
    const uv = g.attributes.uv; for (let k = 0; k < uv.count; k++) uv.setXY(k, uv.getX(k) / 36, uv.getY(k) / 36);
    const m = new THREE.Mesh(g, mat); m.castShadow = true; m.receiveShadow = true; return add(m);
  };
  L.cabs.forEach((c, i) => { if (P.cabToCeil) ceilBox(c[0], c[1], L.cabBots[i], P.cabDepth, MT.wood); else bx(c[0], c[1], L.cabBots[i], hw - .05, 0, P.cabDepth, MT.wood, 36); });
  L.doors.forEach(d => { const dz = P.cabDepth, y0 = d.z0, y1 = d.z1; bx(d.x0 - .2, d.x1 + .2, y0 - .2, y1 + .2, dz - .05, dz + .12, MT.gap, 8, { cast: false }); bx(d.x0, d.x1, y0, y1, dz + .1, dz + .75, MT.woodH, 36); handle((d.x0 + d.x1) / 2, y0 + 1.6, dz + .75, 4, false, 1); });
  // couch: the deck (with its leaf, legs and cushions) is lidG and the frame (back rail on the back legs, front rail and posts) is frameG; they are one piece and lift out together.
  // (old note) the base is the frame and the gear box is separate.
  const G = L.gear, SH = G && G.sh, DU = P.platform - .75, DT = P.platform, HY = P.bedD - .75, HZ = P.bedD, LWd = P.bedBack;
  let newC = true;   // the NEW COUCH IDEA (user, 2026-11-11: the leaf folds down over the front of the couch instead of lying back under the seat cushion; the gear shelf no longer pulls out, it is reached from the top): a proposal, not yet in the plan; the page has a button to switch it off
  const LHn = Math.min(LWd, DT - .75 - .25);   // the hanging leaf: hinged on the underside, so it can be at most the height of its hinge above the floor, less 1/4 in
  const lidG = new THREE.Group(), frameG = new THREE.Group(); scene.add(lidG, frameG);
  let deckOld = null;
  const into = (g, m) => { scene.remove(m); g.add(m); return m; };
  const bxIn = (g, ...a) => into(g, bx(...a));
  const X0c = P.bedX0, X1c = L.c0;     // the couch runs from its rear end to the closet (plan x: 5 to 74)
  const screwsG = new THREE.Group(); scene.add(screwsG);      // the heads of the back legs' wall screws: they are taken out first when the couch comes out
  if (L.gcab) {
    // THE GEAR BOX (a top plate on two sides, free-standing, 25 wide x 20 deep x 17 high with the gear; user, 2026-11-30) and the removable couch frame: a ladder that stands on its own (back and front rails the full length, an end rail at each end, two cross rails),
    // on three back legs (screwed to the wall), three front posts and a cleat on the closet's side panel; the box does not hold it up
    const cb = L.gcab, cm = L.cmod, BH = 3.5, rz0 = DU - BH;
    deckOld = bxIn(lidG, X0c, X1c, DU, DT, 0, P.bedD, MT.low, 36);          // the deck lid
    bxIn(frameG, X0c, X1c, rz0, DU, 0, cm.railT, MT.low, 36);                    // the back rail (2x4), full length, on the back legs
    bxIn(frameG, X0c, X1c, rz0, DU, cm.fy - cm.railT, cm.fy, MT.low, 36);        // the front rail (2x4), full length, standing behind the hinge strip (the deck's front rim)
    const FOOTH = 1.25, FOOTBASE = .5;      // the 3/8-16 heavy-duty leveling feet of the posts and back legs (user, 2026-12-03): a base about 1 3/8 in across and 1/2 in thick, a 3/8 in stud, 1 1/4 in tall at mid travel (3/4 to 1 3/4 in)
    cm.endX.forEach(x => bxIn(frameG, x, x + cm.railT, rz0, DU, cm.railT, cm.fy - cm.railT, MT.low, 36));         // an end rail at each end (2x4; the east one rests on the cleat)
    cm.ledges.forEach(ld => bxIn(frameG, ld.x0, ld.x1, ld.z0, ld.z1, ld.y0, ld.y1, MT.lowH, 36));   // the four lid ledges: front and west flat under the deck, back and east on edge against the 2x4 rails' faces (their z0/z1 come from L.cmod.ledges): the loose lid rests on them
    cm.crossX.forEach(x => bxIn(frameG, x, x + cm.railT, rz0, DU, cm.railT, cm.fy - cm.railT, MT.low, 36));       // the two cross rails (2x4)
    cm.posts.forEach(px => { const ym = (cm.postY[0] + cm.postY[1]) / 2; bxIn(frameG, px, px + 1.5, FOOTH, rz0, cm.postY[0], cm.postY[1], MT.low, 36); bxIn(frameG, px + .5625, px + .9375, FOOTBASE, FOOTH, ym - .1875, ym + .1875, MT.steel, 6); bxIn(frameG, px + .0625, px + 1.4375, 0, FOOTBASE, ym - .6875, ym + .6875, MT.black, 6); });   // the posts with their screw-out feet
    bx(cm.cleat.x0, cm.cleat.x1, cm.cleat.z0, cm.cleat.z1, cm.cleat.y0, cm.cleat.y1, MT.woodH, 36);   // the cleat on the closet's side panel
    if (cm.bb) {      // the backboard (user, 2026-11-30: half moon): a half disc of 3/4 in plywood standing on the deck at the rear end of the couch, flat edge down; it lifts out with the frame (it is glued to the deck)
      const b = cm.bb, sh = new THREE.Shape(); sh.moveTo(-b.r, 0); sh.absarc(0, 0, b.r, Math.PI, 0, true); sh.lineTo(-b.r, 0);
      const g = new THREE.ExtrudeGeometry(sh, { depth: b.x1 - b.x0, bevelEnabled: false, curveSegments: 40 }); g.rotateY(-Math.PI / 2);
      const m = new THREE.Mesh(g, MT.lowH); m.position.set(b.x1, b.z0, b.cy); m.castShadow = m.receiveShadow = true; into(frameG, add(m));
      b.plateY.forEach(py => bxIn(frameG, b.x0 - .12, b.x0, b.plateZ0, b.plateZ0 + b.plateL, py - b.plateW / 2, py + b.plateW / 2, MT.steel, 6));   // the two steel mending plates on its rear face
    }
    // the gear box: two sides (notched at the back bottom over the wheel well) and the top plate
    const nY = 7.25, nZ = 7.75, W = cb.t;
    [cb.x0, cb.x1 - W].forEach(x => { bx(x, x + W, nZ, cb.z1, 0, cb.y1, MT.low, 36); bx(x, x + W, 0, nZ, nY, cb.y1, MT.low, 36); });
    L.cblk.forEach(b => {      // the three back legs (user, 2026-12-01): legs of the couch base like the front posts (screw-out feet), screwed through the planks into the furring rails S1 and S2; they lift out with the base once the screws are out
      const ym = (b.y0 + b.y1) / 2; bxIn(frameG, b.x0, b.x1, FOOTH, rz0, b.y0, b.y1, MT.low, 36); bxIn(frameG, (b.x0 + b.x1) / 2 - .1875, (b.x0 + b.x1) / 2 + .1875, FOOTBASE, FOOTH, ym - .1875, ym + .1875, MT.steel, 6); bxIn(frameG, (b.x0 + b.x1) / 2 - .6875, (b.x0 + b.x1) / 2 + .6875, 0, FOOTBASE, ym - .6875, ym + .6875, MT.black, 6);
      cm.legScrewZ.forEach(z => [-.4, .4].forEach(dx => { const h = bx(b.x + dx - .18, b.x + dx + .18, z - .18, z + .18, b.y1, b.y1 + .1, MT.black, 4, { cast: false }); scene.remove(h); screwsG.add(h); }));
    });
  } else if (G) {
    bx(X0c, X1c, DU, DT, 0, P.bedD, MT.low, 36);                            // the deck
    bx(X0c, X1c, DU - 3.5, DU, 0, .75, MT.low, 36);                         // the back rail
    bx(X0c, X1c, DU - 3.5, DU, P.bedD - P.hsW - .75, P.bedD - P.hsW, MT.low, 36);   // the front rail
  } else bx(X0c, X1c, 0, P.platform, 0, P.bedD, MT.low, 36);
  // the leaf: hinged on the top faces of the deck's front edge; folded back on the deck face down by day (x), flipped over the edge level with the deck at night
  const leafG = new THREE.Group(); leafG.position.set(0, DT, HZ); lidG.add(leafG);
  { const m = bx(.3, P.bedLen - .3, DT, P.platform, HZ - LWd, HZ - .3, MT.lowH, 36); scene.remove(m); m.position.sub(leafG.position); leafG.add(m); }
  const legs = (() => { const k = (P.bedLen - 3.25) / 3, xs = [1, 1 + k, 1 + 2 * k, P.bedLen - 2.25];
    return xs.map(lx => { const g = new THREE.Group(); g.position.set(lx + .625, .375, -(LWd - 3)); leafG.add(g);
      const bar = new THREE.Mesh(new THREE.BoxGeometry(1.25, .6875, P.legBar), MT.woodH); bar.position.set(0, 0, P.legBar / 2); bar.castShadow = true; g.add(bar);
      const FL = Math.max(2, DT - .625 - P.legBar + .2), foot = new THREE.Mesh(new THREE.CylinderGeometry(.5, .5, FL, 14), MT.black); foot.rotation.x = Math.PI / 2; foot.position.set(0, 0, P.legBar + FL / 2); foot.visible = false; g.add(foot);
      return { g, foot }; }); })();
  // THE NEW COUCH IDEA: the deck with a loose lid over the gear that just sits in its opening (lifted up and off after the seat cushion is lifted), and a leaf that hangs down over the front of the couch (hinged on its underside) and swings up level for the bed
  const deckN = new THREE.Group(); lidG.add(deckN); const hatchG = new THREE.Group();
  { const lid = G ? G.lid : { x0: 50, x1: 72.5, y0: 1.5, y1: 21.5 }, hx0 = lid.x0, hx1 = lid.x1, hz0 = lid.y0, hz1 = lid.y1;   // the hole for the gear lid, over the box top plate: 50 to 72 1/2 along, 1 1/2 to 21 1/2 out (the plan's L.gear.lid)
    const fyd = P.bedD - P.hsW;      // the plywood stops here; the hardwood hinge strip is the deck's front rim (user, 2026-11-30), the opening for the lid reaches it
    [[X0c, hx0, 0, fyd], [hx1, X1c, 0, fyd], [hx0, hx1, 0, hz0], [hx0, hx1, hz1, fyd]].forEach(r => bxIn(deckN, r[0], r[1], DU, DT, r[2], r[3], MT.low, 36));   // the deck plywood with the hole for the lid in the middle
    bxIn(deckN, X0c, X1c, DU, DT, fyd, P.bedD, MT.lowH, 36);                                   // the hinge strip
    if (L.cmod) { L.cmod.hinges.forEach(hx => bxIn(deckN, hx - L.cmod.hingeL / 2, hx + L.cmod.hingeL / 2, DU - .12, DU, fyd, P.bedD, MT.black, 6)); }   // the five hinge halves under the strip
    hatchG.position.set(0, DT, hz0); hatchG.userData.z0 = hz0; deckN.add(hatchG);
    { const m = bx(hx0 + .06, hx1 - .06, DU, DT, hz0 + .06, hz1 - .06, MT.lowH, 36); scene.remove(m); m.position.sub(hatchG.position); hatchG.add(m);
      const fs = lid.fs || { x0: (hx0 + hx1) / 2 - 2.5, x1: (hx0 + hx1) / 2 + 2.5, y0: hz1 - 3.4, y1: hz1 - 1.9 }, f = bx(fs.x0, fs.x1, DT, DT + .06, fs.y0, fs.y1, MT.black, 4, { cast: false }); scene.remove(f); f.position.sub(hatchG.position); hatchG.add(f); } }      // the finger slot in the lid: 1 1/2 x 5 in (a dark mark on its top, it goes with the lid)
  const leafN = new THREE.Group(); leafN.position.set(0, DT - .75, HZ); lidG.add(leafN);
  const XBc = P.bedX0;      // the couch's rear end: the leaf, its legs and the cushions run from XB to XBc + bedLen (they were drawn 5 in too far toward the rear doors since the nook moved the couch's rear end to 5)
  { const m = bx(XBc + .3, XBc + P.bedLen - .3, DT - .75, DT, HZ, HZ + LHn, MT.lowH, 36); scene.remove(m); m.position.sub(leafN.position); leafN.add(m); }
  if (L.vent) { const v = L.vent, mk = (x0, x1, y0, y1, z0, z1, mat) => { const m = bx(x0, x1, y0, y1, z0, z1, mat, 6, { cast: false }); scene.remove(m); m.position.sub(new THREE.Vector3(0, DT - .75, HZ)); leafN.add(m); };      // the vent grille in the leaf: the opening (dark) on the face that hangs toward the aisle (the top face of the level leaf), set back from inside, with five louvers; leaf coordinates: z is down from the hinge line
    mk(v.x0, v.x1, DT - .75 + .746, DT - .75 + .752, HZ + v.r0, HZ + v.r1, MT.black);
    for (let k = 0; k < 5; k++) { const z = HZ + v.r0 + (k + .5) * v.h / 5; mk(v.x0 + .15, v.x1 - .15, DT - .75 + .752, DT - .75 + .78, z - .12, z + .12, MT.steel); } }
  // the four pine legs (user, 2026-12-01: they lie FLAT on the back of the leaf along the free edge on locking brackets and drop by gravity once the leaf is level; one cord per leg to a knob at the east end): leaf coordinates here are x along the wall, y up from the leaf's back face (the sleeping face is y = .75), z along the leaf's width from the hinge line to the free edge
  const LGPIN = .45, LGT = 11 / 16, LGW = 1.25, PADR = .375, CORD = L.cord, LEGSP = L.legs;
  const legsN = LEGSP.map((l, i) => { const zc = LHn - l.u, g = new THREE.Group(); g.position.set(l.x, -LGPIN, zc); leafN.add(g);
    const barL = .4 + P.legBar, bar = new THREE.Mesh(new THREE.BoxGeometry(LGT, barL, LGW), MT.woodH); bar.position.set(0, (.4 - P.legBar) / 2, 0); bar.castShadow = true; g.add(bar);
    const shd = new THREE.Mesh(new THREE.CylinderGeometry(.25, .25, .2, 6), MT.steel); shd.position.set(0, -P.legBar - .1, 0); g.add(shd);          // the ready-made leveling foot (wood-screw stem inside the leg): hex shoulder .2, stud, base .25 thick and 3/4 in across; 1.05 out in all
    const stud = new THREE.Mesh(new THREE.CylinderGeometry(.125, .125, l.foot - .45, 10), MT.steel); stud.position.set(0, -P.legBar - .2 - (l.foot - .45) / 2, 0); g.add(stud);
    const pad = new THREE.Mesh(new THREE.CylinderGeometry(PADR, PADR, .25, 16), MT.black); pad.position.set(0, -P.legBar - l.foot + .125, 0); g.add(pad);
    const plate = new THREE.Mesh(new THREE.BoxGeometry(2.4, .0625, 1.9), MT.steel); plate.position.set(l.x, -.03, zc); leafN.add(plate);          // the bracket's base plate on the leaf's back face (1/16 in sheet)
    [-.7175, .7175].forEach(dz => { const ear = new THREE.Mesh(new THREE.BoxGeometry(1.5, .7, .125), MT.steel); ear.position.set(l.x - l.dir * .15, -.41, zc + dz); leafN.add(ear); });   // its two ears, the pin through them
    return { g, l, zc, eye: CORD.eyes[CORD.eyeOf[i]] }; });
  const cordZ = LHn - CORD.corrU, cordY = -.26, cordMat = new THREE.LineBasicMaterial({ color: 0xd93025 });
  const cordLines = legsN.map((c, i) => { const geo = new THREE.BufferGeometry().setFromPoints([0, 1, 2, 3, 4].map(() => new THREE.Vector3())), ln = new THREE.Line(geo, cordMat); leafN.add(ln); return { ln, geo }; });
  CORD.eyes.forEach(x => { const e = new THREE.Mesh(new THREE.SphereGeometry(.16, 8, 6), MT.steel); e.position.set(x, cordY, cordZ); leafN.add(e); });
  const knobN = new THREE.Mesh(new THREE.SphereGeometry(.7, 12, 8), MT.wood || MT.woodH); leafN.add(knobN);
  { const cl = new THREE.Mesh(new THREE.BoxGeometry(2.4, .5, 1), MT.steel); cl.position.set(CORD.ccl, -.3, cordZ + .6); leafN.add(cl); }   // the cam cleat
  function placeLegs(th0) {   // th0: 0 lying flat .. pi/2 hmm: here p is how far the legs have dropped (0 folded, 1 upright)
    const q = th0 * th0, sMean = [];
    legsN.forEach((c, i) => {
      const ph = c.l.dir * (Math.PI / 2) * (1 - q); c.g.rotation.z = ph;
      const len = P.legBar + .15, ax = c.l.x + Math.sin(ph) * len, ay = -LGPIN - Math.cos(ph) * len, az = c.zc + (c.l.u < CORD.corrU ? -.42 : .42);
      const e = new THREE.Vector3(c.eye, cordY, cordZ + (i - 1.5) * .1);
      c.attach = new THREE.Vector3(ax, ay, az); c.e = e;
    });
    const g0 = legsN.map(c => { const len = P.legBar + .15; return new THREE.Vector3(c.l.x, -LGPIN - len, c.zc + (c.l.u < CORD.corrU ? -.42 : .42)).distanceTo(c.e); });
    let s = 0; legsN.forEach((c, i) => { s += g0[i] - c.attach.distanceTo(c.e); }); s /= legsN.length;
    const J = new THREE.Vector3(CORD.j0 - s, cordY, cordZ);
    knobN.position.copy(J);
    legsN.forEach((c, i) => { const X = new THREE.Vector3(CORD.x, cordY, cordZ + (i - 1.5) * .1), pts = [c.attach, c.e, X, J]; cordLines[i].geo.setFromPoints(pts.concat([J])); cordLines[i].geo.attributes.position.needsUpdate = true; });
  }
  // the cushions: they come off for the night, and go back in their night places (the seat cushion on the deck, the back cushion lying on the leaf)
  const seatMat = MT.fabric.clone(), backMat = MT.fabric.clone(); seatMat.transparent = backMat.transparent = true;
  const seatG = new THREE.Group(), backG = new THREE.Group(), pilG = new THREE.Group(); lidG.add(seatG, backG, pilG);
  const yb = P.platform + P.mattress;
  const CX0 = XBc + (L.cmod && L.cmod.bb ? .85 : .3);      // the cushions end against the backboard's face
  bxIn(seatG, CX0, XBc + P.bedLen - .3, P.platform, yb, .6, P.bedD - .3, seatMat, 24);
  { const m = bx(CX0, XBc + P.bedLen - .3, yb, yb + P.bedBack, .3, .3 + P.mattress, backMat, 24); scene.remove(m); m.position.sub(new THREE.Vector3(0, yb, .3)); backG.add(m); backG.position.set(0, yb, .3); }
  [[15, 18, MT.pillow, .3], [60, 17, MT.pillow2, -.25]].forEach(p => { const m = bx(p[0] - 8, p[0] + 8, yb, yb + 15, 8, 12.5, p[2], 12); m.position.set(p[0], yb + 7.7, 9.2); m.rotation.set(-.18, p[3], .0); into(pilG, m); });
  const ease3 = t => t * t * (3 - 2 * t), cl3 = v => Math.max(0, Math.min(1, v));
  // the bed makes up in four moves: the cushions come off, the leaf flips over the front edge, the legs fold down, the cushions go back (seat on the deck, back lying on the leaf: 26 + 20 = 46 in wide)
  const BEDCAPS = [[.2, '1. The seat cushion and the back cushion come off.'], [.62, '2. The leaf flips forward over the deck\'s front edge, level with the deck.'], [.82, '3. The four legs fold down out of their slots in the leaf and their feet screw out to the floor.'], [1.01, '4. The seat cushion goes back on the deck and the back cushion lies on the leaf: a 46 in wide bed.']];
  const BEDCAPS_N = [[.5, '1. The leaf, hanging down over the front of the couch, swings up on its hinge until it is level with the deck. The seat cushion stays where it is.'], [.72, '2. With the leaf level the four legs, which lie flat on its back, drop by gravity to upright when the cord is let go from the east end (they were folded up by pulling it).'], [1.01, '3. The back cushion comes off the wall and lies on the leaf: the bed is 26 + ' + (Math.round(LHn * 4) / 4) + ' in wide, ' + (P.bedBack - LHn > .05 ? 'and the ' + P.bedBack + ' in back cushion hangs over the leaf\'s edge by ' + (Math.round((P.bedBack - LHn) * 4) / 4) + ' in.' : 'the back cushion lies on it edge to edge.')]];
  const lerp3 = (a, b, t) => a + (b - a) * t;
  function applyBedN(s) {
    const ph = (Math.PI / 2) * (1 - ease3(cl3(s / .5))), psi = (Math.PI / 2) * ease3(cl3((s - .45) / .25)), t = ease3(cl3((s - .72) / .28));
    leafN.position.set(0, DT - .75, HZ); leafN.rotation.x = ph; placeLegs(psi / (Math.PI / 2));
    seatMat.opacity = backMat.opacity = 1; seatG.visible = backG.visible = true; seatG.position.y = 0; pilG.visible = s < .72; pilG.position.y = 0;
    backG.position.set(0, lerp3(yb, DT + 5.05, t) + 18 * Math.sin(Math.PI * t), lerp3(.3, HZ + .2, t)); backG.rotation.x = (Math.PI / 2) * t;
    const cap = document.getElementById('bcap'); if (cap) cap.textContent = (BEDCAPS_N.find(c => s < c[0]) || BEDCAPS_N[BEDCAPS_N.length - 1])[1];
    const bs = document.getElementById('bs'); if (bs && +bs.value !== Math.round(s * 100)) bs.value = Math.round(s * 100);
    draw();
  }
  const GEARCAPS = [[.3, '1. Lift the seat cushion off the deck.'], [.8, '2. The lid in the deck, over the gear, just sits in its opening: lift it straight up and off and set it aside.'], [1.01, '3. The inverter, the DC-DC charger and the shore charger are in reach from the top: the shelf stays where it is, and the front of the couch stays closed.']];
  function applyGear(s) {
    if (newC) { applyBedN(0); } const c = cl3(s / .3), th = (Math.PI * 100 / 180) * ease3(cl3((s - .3) / .45));
    seatG.visible = true; seatMat.opacity = 1 - c; seatG.visible = c < .99; seatG.position.y = 12 * c; hatchG.position.y = DT + 20 * ease3(cl3((s - .3) / .45)); hatchG.rotation.x = -.35 * ease3(cl3((s - .3) / .45)); pilG.visible = c < .01;
    const cap = document.getElementById('gcap'); if (cap) cap.textContent = (GEARCAPS.find(x => s < x[0]) || GEARCAPS[GEARCAPS.length - 1])[1];
    const gs = document.getElementById('gs'); if (gs && +gs.value !== Math.round(s * 100)) gs.value = Math.round(s * 100);
    draw();
  }
  function setNew(on) {
    newC = true;   // the hanging leaf is the plan's couch now (user, 2026-11-29); the old fold-back couch in this file is never shown
    if (deckOld) deckOld.visible = !newC; deckN.visible = newC; leafG.visible = !newC; leafN.visible = newC; hatchG.rotation.x = 0; hatchG.position.y = DT;
    ['railbar', 'cap'].forEach(i => { const e = document.getElementById(i); if (e) e.style.display = newC ? 'none' : ''; }); ['gearbar', 'gcap'].forEach(i => { const e = document.getElementById(i); if (e) e.style.display = newC ? '' : 'none'; });
    const nb = document.getElementById('newc'); if (nb) { nb.setAttribute('aria-pressed', String(newC)); nb.textContent = newC ? 'New couch idea: ON' : 'New couch idea: off (the plan as it is)'; }
    if (G) applyStep(0); applyBed(0); if (newC) applyGear(0); draw();
  }
  function applyBed(s) {
    if (newC) return applyBedN(s);
    const c1 = cl3(s / .2), c2 = cl3((s - .8) / .2), ph = Math.PI * ease3(cl3((s - .2) / .45)), psi = (Math.PI / 2) * ease3(cl3((s - .6) / .22)), night = s >= .8, op = night ? c2 : 1 - c1;
    leafG.position.set(0, DT, HZ); leafG.rotation.x = ph; legs.forEach(l => { l.g.rotation.x = -psi; l.foot.visible = psi > 1.3; });
    seatMat.opacity = backMat.opacity = Math.max(0, op); seatG.visible = backG.visible = op > .01; pilG.visible = s < .14; pilG.position.y = 10 * c1;
    seatG.position.y = night ? -.75 : 10 * c1;
    if (night) { backG.position.set(0, DT + 5.05, HZ + .2); backG.rotation.x = Math.PI / 2; } else { backG.position.set(0, yb + 10 * c1, .3); backG.rotation.x = 0; }
    const cap = document.getElementById('bcap'); if (cap) cap.textContent = (BEDCAPS.find(c => s < c[0]) || BEDCAPS[BEDCAPS.length - 1])[1];
    const bs = document.getElementById('bs'); if (bs && +bs.value !== Math.round(s * 100)) bs.value = Math.round(s * 100);
    draw();
  }
  // the couch/bed frame, deck included, lifts straight up and out in one piece; the cabinet, the shelf and the battery stay
  const LIFTCAPS = [[.06, '1. Unscrew the three back legs from the wall: four #8 x 3 in screws in each (the black heads), into the furring rails S1 and S2.'], [.18, '2. The seat cushion and the back cushion come off.'], [.4, '3. The collars on the two hinge rods are loosened and slid off, the long rod is pulled out toward the rear doors and the short rod out toward the closet, and the leaf, hanging over the front, lifts off its hinges: about 33 lb with its legs.'], [.55, '4. The leaf is carried out of the rear doors and the loose lid over the gear lifts off.'], [1.01, '5. Two people lift the whole couch base (the frame, the deck and the half-moon backboard, about 45 lb): one hand in the handhold under the backboard (not drawn), the other in the opening the lid left. Straight up off the two dowels in the cleat, then out end first through the rear doors. The gear box, the gear and the battery stay; setting it down is the same in reverse and it stands on its three back legs (screwed back to the wall), the three posts and the cleat on the closet.']];
  function applyLift(s) {
    applyBed(0); screwsG.visible = s < .05; const c = cl3((s - .06) / .12), lf = ease3(cl3((s - .18) / .22)), lo = ease3(cl3((s - .4) / .15)), lid = ease3(cl3((s - .4) / .15)), up = ease3(cl3((s - .55) / .45));
    seatMat.opacity = backMat.opacity = 1 - c; seatG.visible = backG.visible = c < .99; pilG.visible = c < .01;
    lidG.position.y = frameG.position.y = 34 * up;
    leafN.position.y = DT - .75 + 30 * lf - 34 * up; leafN.position.x = -90 * lo; leafG.position.y = DT + 30 * lf - 34 * up; leafG.position.x = -90 * lo;      // the leaf lifts off its hinges, is carried out of the way (it stays put in the world while the frame lifts)
    hatchG.position.y = DT + 12 * lid; hatchG.position.z = hatchG.userData.z0 + 26 * lid;      // the gear lid lifts off and is set aside toward the aisle, so the board under it shows (it rides up with the deck afterwards)
    const cap = document.getElementById('lcap'); if (cap) cap.textContent = (LIFTCAPS.find(x => s < x[0]) || LIFTCAPS[LIFTCAPS.length - 1])[1];
    const ls = document.getElementById('ls'); if (ls && +ls.value !== Math.round(s * 100)) ls.value = Math.round(s * 100);
    draw();
  }
  /* ---------- under the couch: wheel well, battery and the gear box ---------- */
  const shG = new THREE.Group(); scene.add(shG);
  const toG = (g, m) => { scene.remove(m); g.add(m); return m; };
  const bxg = (g, ...a) => toG(g, bx(...a));
  const ink = o => std(Object.assign({ roughness: .5 }, o));
  const MU = { rail: ink({ color: 0x8d8f94, metalness: .55, roughness: .4 }), dc: ink({ color: 0x3a4a5e, metalness: .5 }), inv: ink({ color: 0x2c2f33, metalness: .4 }), chg: ink({ color: 0x4a5547, metalness: .3 }), batt: ink({ color: 0x20364f, roughness: .7 }), well: ink({ color: 0x77736b, roughness: .85 }), led: new THREE.MeshBasicMaterial({ color: 0x5be37d }), red: ink({ color: 0xb02a2a }) };
  if (G) {
    // the wheel well: the profile extruded 7 in out from the wall
    { const sp = new THREE.Shape(); [[42, 0], [76, 0], [76, 2], [66.75, 7.5], [51.25, 7.5], [42, 2]].forEach((p, i) => i ? sp.lineTo(p[0], p[1]) : sp.moveTo(p[0], p[1])); sp.closePath();
      const m = new THREE.Mesh(new THREE.ExtrudeGeometry(sp, { depth: 7, bevelEnabled: false }), MU.well); m.castShadow = true; m.receiveShadow = true; add(m); }
    if (L.chairs) { const c = L.chairs; bx(c.x0, c.x1, c.z0, c.z1, c.d0, c.d1, std({ color: 0x4f7c5a, roughness: .8 }), 12); bx(c.x0 + .5, c.x1 - .5, c.z0 + 2.6, c.z0 + 2.9, c.d0 + .5, c.d1 - .5, MT.black, 6, { cast: false }); }
    if (P.battOn) { bx(L.batt[0], L.batt[1], 0, 9.5, 7, 17, MU.batt, 20); [[L.batt[0] + 3, MU.red], [L.batt[0] + 5.5, MU.black]].forEach(p => { const c = new THREE.Mesh(new THREE.CylinderGeometry(.5, .5, .7, 14), p[1]); c.position.set(p[0], 9.85, 15.8); add(c); }); }
    // the top plate of the gear box carries the board (the box's sides are drawn with the couch frame, above)
    bxg(shG, SH.x0, SH.x1, SH.z0, SH.z1, SH.y0, SH.y1, MT.lowH, 24);
    // the parts on the box's west (left) face: the TS-30, the AC panel and the fuse block (sketch: sizes from the plan's parts list)
    if (L.gcab) { const cb = L.gcab; bxg(shG, cb.x0 - 4.75, cb.x0, 3.5, 9.5, 4, 14, std({ color: 0x8a8f96, metalness: .5, roughness: .5 }), 12); bxg(shG, cb.x0 - 3.2, cb.x0, 2.5, 6, 15.5, 19, std({ color: 0x777c82, metalness: .5, roughness: .5 }), 12); }
    const U = u => [u.x0, u.x1, u.z0, u.z1, u.y0, u.y1];
    {   // YOUR REAL BOARD (the plan's gear data now: L.gear, from the photo IMG_0143): the inverter, the DC-DC charger, the shore charger, the two bus bars and the 100 A breaker, under the loose lid in the deck
      const BO = { inv: G.inv, dc: G.dc, ch: G.ch, rb: G.rb, bb: G.bb, br: G.br };
      const col = { inv: MU.inv, dc: MU.dc, ch: MU.chg, rb: std({ color: 0xc23b2a, metalness: .4, roughness: .5 }), bb: std({ color: 0x2a2a2a, metalness: .4, roughness: .5 }), br: std({ color: 0x7a3fb0, roughness: .5 }) };
      Object.keys(BO).forEach(k => { const q = BO[k]; bxg(shG, q.x0, q.x1, q.z0, q.z1, q.y0, q.y1, col[k], 12); });
      { const q = BO.inv, f = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, .12, 24), MT.black); f.rotation.x = Math.PI / 2; f.position.set((q.x0 + q.x1) / 2, (q.z0 + q.z1) / 2, q.y1 + .02); toG(shG, f); }
      { const q = BO.dc; for (let i = 0; i < 8; i++) bxg(shG, q.x0 + .6 + i * 1.3, q.x0 + .8 + i * 1.3, q.z1, q.z1 + .3, q.y0 + .4, q.y1 - .4, MT.black, 4, { cast: false }); }
      { const q = BO.ch; bxg(shG, q.x0 + .8, q.x0 + 1.6, q.z1, q.z1 + .05, q.y1 - 1, q.y1 - .6, MU.led, 4, { cast: false }); }
      { const q = BO.br; bxg(shG, (q.x0 + q.x1) / 2 - .3, (q.x0 + q.x1) / 2 + .3, q.z1, q.z1 + .7, (q.y0 + q.y1) / 2 - .5, (q.y0 + q.y1) / 2 + .5, MT.black, 4, { cast: false }); }
    }
    { const l = new THREE.PointLight(0xfff0d8, .35, 55, 2); l.position.set((SH.x0 + SH.x1) / 2, 13, 12); scene.add(l); }
  }
  const ease = t => t * t * (3 - 2 * t), cl = v => Math.max(0, Math.min(1, v));
  const CAPS = [[.001, 'The gear box has no front and no back (a top plate on two sides), so the battery under it and the gear on it are in view from the aisle, and nothing crosses the front under the couch.'], [.999, 'Lifting the couch base off shows the whole box from above: every unit and terminal is open.'], [1.01, 'The inverter, the DC-DC charger and the shore charger are all reachable; the battery stays on the floor under the plate.']];
  function applyStep(s) {
    if (!G) return;
    shG.position.z = 0;      // the shelf is fixed (no pull-out)
    const cap = document.getElementById('cap'); if (cap) cap.textContent = (CAPS.find(c => s < c[0]) || CAPS[CAPS.length - 1])[1];
    const rs = document.getElementById('rs'); if (rs && +rs.value !== Math.round(s * 100)) rs.value = Math.round(s * 100);
    draw();
  }
  // closet
  const cEnd = L.c1 - (L.walls.some(w => w.id === 'W1') ? P.fwT : 0);   // the closet's cab-side panel is the wall the rear bench leans on
  if (L.closetUp) ceilBox(L.c0, cEnd, 0, P.closetD, MT.wood); else bx(L.c0, cEnd, 0, L.ceilF, 0, P.closetD, MT.wood, 36);
  { // one door above, drawers under the hanging clothes (fronts the width of the closet, a horizontal pull each)
    const dr = [[L.split, L.cloDoorTop]]; L.cloDr.forEach(d => dr.push([d.z0, d.z1]));
    dr.forEach((r, i) => { bx(L.c0 + .1, L.c1 - .1, r[0] - .15, r[1] + .15, P.closetD - .05, P.closetD + .1, MT.gap, 8, { cast: false }); bx(L.c0 + .3, L.c1 - .3, r[0], r[1], P.closetD + .08, P.closetD + .75, MT.wood, 36); if (i) handle((L.c0 + L.c1) / 2 - .15, (r[0] + r[1]) / 2 + 1.4, P.closetD + .75, 5, false, 1); else handle(L.c1 - 2.2, r[0] + 8, P.closetD + .75, 5, true, 1); });
  }
  // dinette benches, table
  [L.bA, L.bB].forEach((b, i) => { bx(b[0], b[1], 0, P.seatH - 3.2, 0, P.benchD, MT.low, 36); bx(b[0] + .2, b[1] - .2, P.seatH - 3.2, P.seatH, .4, P.benchD - .2, MT.fabric, 24); if (i) bx(b[1] - P.pillowT, b[1] - .2, P.seatH, P.backH, .2, P.benchD - .2, MT.fabric, 24); else bx(b[0] + .2, b[0] + P.pillowT, P.seatH, P.backH, .2, P.benchD - .2, MT.fabric, 24); });   // the backrests stand at the ends, against the walls
  // floor-to-ceiling walls: their tops follow the arched ceiling, so they are built of 2 in strips; the passenger ones stand .05 proud of the cabinet fronts so the faces do not flicker
  const colWall = (x0, x1, z0, z1) => { for (let z = z0; z < z1 - 1e-6; z += 2) { const e = Math.min(z1, z + 2); bx(x0, x1, 0, fin((z + e) / 2) - .05, z, e, MT.wall, 48); } };
  L.walls.forEach(w => w.side === 'd' ? colWall(w.x0, w.x1, 0, w.d) : colWall(w.x0, w.x1, VW - w.d - .05, VW));
  if (L.walls.some(w => w.id === 'W2')) bx(P.cab - .12, P.cab, 43.0, 49.5, 1.2, 3.2, MT.white, 4, { cast: false });   // the dinette back wall box BX4: the plate over the light switch ED12 (48 up) and the slide dimmer ED22 (44 3/4 up)
  if (L.tableLen > 0) { bx(L.tbl[0], L.tbl[1], P.tableH - 1.4, P.tableH, 0, P.tableD, MT.woodH, 36); const lx = (L.tbl[0] + L.tbl[1]) / 2; const lg = new THREE.Mesh(new THREE.CylinderGeometry(.9, 1.1, P.tableH - 1.4, 16), MT.steel); lg.position.set(lx, (P.tableH - 1.4) / 2, P.tableD - 3); lg.castShadow = true; add(lg); }

  /* ---------- passenger side: stall, fridge, counter, sink, nook, TV ---------- */
  const zf = d => VW - d;                          // z of a face that is d in out from the passenger wall
  { // wet bath: curtain along the front of the stall, rod above
    const zc = zf(P.panD), ci = P.curIn, zr = zf(P.panD - ci), yR = hw - .7;   // the pan's front edge, and the curtain rail 1 1/2 in inside it
    // one curtain rail bent to a U (an L when the wall W5 closes the cab end) on the ceiling round the open sides, with two curtains on it, pulled aside to the two front corners so the stall shows
    { const rail = (x0, x1, z0, z1) => { const len = Math.hypot(x1 - x0, z1 - z0), r = new THREE.Mesh(new THREE.CylinderGeometry(.4, .4, len, 12), MT.steel); r.position.set((x0 + x1) / 2, yR, (z0 + z1) / 2); if (x1 !== x0) r.rotation.z = Math.PI / 2; else r.rotation.x = Math.PI / 2; add(r); };
      const cuw = L.curtain && L.curtain.wallEnd, rx1 = cuw ? L.curtain.x1 : P.panW - ci;   // with the wall W5 on the cab end the rail is an L and ends 1/2 in short of the wall
      rail(ci, rx1, zr, zr); rail(ci, ci, zr, VW); if (!cuw) rail(P.panW - ci, P.panW - ci, zr, VW);
      const gw = 7, ch = yR - 3.5;
      [ci + 1, rx1 - 1 - gw].forEach(cx => { const cur = new THREE.Mesh(new THREE.PlaneGeometry(gw, ch, 30, 1), MT.curtain); cur.position.set(cx + gw / 2, 2.6 + ch / 2, zr); const cp = cur.geometry.attributes.position; for (let i = 0; i < cp.count; i++) cp.setZ(i, Math.sin(cp.getX(i) * 2.6) * 1.4); cur.geometry.computeVertexNormals(); cur.castShadow = true; cur.receiveShadow = true; add(cur); }); }
    bx(0, P.panW, 0, 3, zc - .2, zc + .2, MT.white, 12);          // the pan's 3 in curb across the front
    bx(0, P.panW, 0, .8, zc, VW, MT.white, 24, { cast: false });   // the fixed pan
    const T0 = D.L.toilet;
    if (T0) { // the toilet: a Reliance Fold-To-Go set up sideways at the cab end, facing the rear, back against the wall to the fridge (four legs, a seat, a bag in the frame)
      const z0 = VW - T0.y1, z1 = VW - T0.y0, zm = (z0 + z1) / 2, H = T0.z1, xm = (T0.x0 + T0.x1) / 2, leg = 1.1;
      [[T0.x0, z0], [T0.x1 - leg, z0], [T0.x0, z1 - leg], [T0.x1 - leg, z1 - leg]].forEach(c => bx(c[0], c[0] + leg, .8, H - 1.6, c[1], c[1] + leg, MT.steel, 6));
      bx(T0.x0, T0.x1, .8 + (H - 1.6) * .4, .8 + (H - 1.6) * .4 + .4, z0, z1, MT.steel, 8, { cast: false });   // a cross brace
      bx(T0.x0, T0.x1, H - 1.6, H, z0, z1, MT.white, 24);                                                        // the seat
      const bowl = new THREE.Mesh(new THREE.CylinderGeometry(Math.min(4.8, (z1 - z0) / 2.6), Math.min(4.8, (z1 - z0) / 2.6), .2, 28), MT.dark); bowl.position.set(xm, H + .02, zm); add(bowl);
      const bag = new THREE.Mesh(new THREE.CylinderGeometry(Math.min(4.6, (z1 - z0) / 2.7), Math.min(3.6, (z1 - z0) / 3.6), H - 5, 20, 1, true), std({ color: 0x4a4d52, roughness: .8, side: THREE.DoubleSide })); bag.position.set(xm, H - 2.5 - (H - 5) / 2 + 2.5, zm); add(bag);   // the bag hanging in the frame
    }
    { // the PVC paneling: ONE sheet on the plywood wall (the nook and the valve opening cut out of it), the head on its arm, the valve on its small hinged door
      const LN = L.liner, t = LN ? LN.t : 0;
      if (LN) {
        const sh = new THREE.Shape(); sh.moveTo(LN.x0, LN.z0); sh.lineTo(LN.x1, LN.z0); sh.lineTo(LN.x1, LN.z1); sh.lineTo(LN.x0, LN.z1); sh.closePath();
        const hs = [[L.snx[0], L.snx[1], LN.nook.z0, LN.nook.z1]]; if (LN.door) hs.push([LN.door.x0, LN.door.x1, LN.door.z0, LN.door.z1]);
        hs.forEach(h => { const p = new THREE.Path(); p.moveTo(h[0], h[2]); p.lineTo(h[1], h[2]); p.lineTo(h[1], h[3]); p.lineTo(h[0], h[3]); p.closePath(); sh.holes.push(p); });
        const m = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: t, bevelEnabled: false }), MT.sheet); m.position.z = VW - t; m.castShadow = true; m.receiveShadow = true; add(m);
      }
      if (P.showerOn) {
        bx(P.headX - .3, P.headX + .3, P.headZ - .3, P.headZ + .3, VW - P.headOut, VW - t, MT.steel, 4, { cast: false });
        const hd = new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.6, .5, 24), MT.steel); hd.position.set(P.headX, P.headZ - .3, VW - P.headOut); add(hd);
        const dr = LN && LN.door, zb = dr ? VW - t - .125 : VW, zf0 = dr ? zb - .5 : VW;   // the door's back and front faces
        if (dr) { // a 1/2 in board overlapping the opening by 1/2 in on a foam gasket, four stainless screws at its corners, the hinge between it and the sheet on the cab side
          bx(dr.dx0, dr.dx1, dr.dz0, dr.dz1, zf0, zb, MT.sheet, 12);
          [[dr.dx0, dr.x0, dr.dz0, dr.dz1], [dr.x1, dr.dx1, dr.dz0, dr.dz1], [dr.x0, dr.x1, dr.dz0, dr.z0], [dr.x0, dr.x1, dr.z1, dr.dz1]].forEach(g => bx(g[0], g[1], g[2], g[3], zb, VW - t, MT.dark, 8, { cast: false }));   // the gasket under the overlap
          const hg = new THREE.Mesh(new THREE.CylinderGeometry(.11, .11, 6, 10), MT.steel); hg.position.set(dr.dx1 + .05, (dr.dz0 + dr.dz1) / 2, VW - t - .0625); add(hg);
          [[dr.dx0 + .25, dr.dz0 + .25], [dr.dx1 - .25, dr.dz0 + .25], [dr.dx0 + .25, dr.dz1 - .25], [dr.dx1 - .25, dr.dz1 - .25]].forEach(q => { const sc = new THREE.Mesh(new THREE.CylinderGeometry(.2, .2, .14, 12), MT.steel); sc.rotation.x = Math.PI / 2; sc.position.set(q[0], q[1], zf0 - .06); add(sc); });
        }
        const vv = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.5, .8, 20), MT.steel); vv.rotation.x = Math.PI / 2; vv.position.set(P.valveX, P.valveZ, zf0 - .4); add(vv);
        bx(P.valveX - .2, P.valveX + 1.5, P.valveZ - .2, P.valveZ + .2, zf0 - 1.3, zf0 - .9, MT.steel, 4, { cast: false });
      }
    }
    { // the shower nook: lined recess in the wall, towel bar, shelf, toilet paper and bottles
      const sx0 = L.snx[0], sx1 = L.snx[1], sy0 = P.snookTop - P.snookH, sy1 = P.snookTop, dd = 4.5, n = D.L.sn;
      bx(sx0, sx1, sy0, sy1, VW + dd - .1, VW + dd, MT.white, 12, { cast: false }); bx(sx0, sx1, sy1 - .05, sy1, VW, VW + dd, MT.white, 12); bx(sx0, sx0 + .4, sy0, sy1, VW - .1, VW + dd, MT.white, 12); bx(sx1 - .4, sx1, sy0, sy1, VW - .1, VW + dd, MT.white, 12);
      bx(sx0, sx1, sy0, sy0 + .5, VW - .1, VW + dd, MT.white, 12); if (P.snookLip > 0) bx(sx0, sx1, sy0, sy0 + P.snookLip, VW - P.snookLip * 0 - .35, VW - .05, MT.white, 12);
      if (n) {
        const cyl = (r, h, x, y, z, mat, o) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 20), mat); m.position.set(x, y, z); m.castShadow = true; add(m); return m; };
        if (n.barOn) {
        const bar = new THREE.Mesh(new THREE.CylinderGeometry(.4, .4, n.bar.x1 - n.bar.x0, 12), MT.steel); bar.rotation.z = Math.PI / 2; bar.position.set((n.bar.x0 + n.bar.x1) / 2, n.bar.z, VW + 2.2); add(bar);
        bx(n.bar.x0 - .1, n.bar.x0 + .3, n.bar.z - .6, n.bar.z + .6, VW + 1.4, VW + 3.0, MT.steel, 4, { cast: false }); bx(n.bar.x1 - .3, n.bar.x1 + .1, n.bar.z - .6, n.bar.z + .6, VW + 1.4, VW + 3.0, MT.steel, 4, { cast: false });
        bx(n.bar.x0 + .3, n.bar.x1 - .3, n.bar.z - 9, n.bar.z + .5, VW + 2.65, VW + 3.05, MT.pillow, 12);   // a hand towel folded in thirds, hung on the bar
        }
        bx(n.bay, n.x1, n.shelfTop - .75, n.shelfTop, VW - .1, VW + dd - .3, MT.wood, 20);
        n.rolls.forEach(r => cyl(2.25, 4.5, (r.x0 + r.x1) / 2, r.z0 + 2.25, VW + 2.4, MT.white));
        n.bottles.forEach((b, i) => { const r = (b.x1 - b.x0) / 2, cx = (b.x0 + b.x1) / 2; cyl(r, b.z1 - b.z0 - .9, cx, b.z0 + (b.z1 - b.z0 - .9) / 2, VW + 2.4, std({ color: [0x9ec9e8, 0xc7b3e0, 0xa9d3b4][i], roughness: .4 })); cyl(r * .55, .9, cx, b.z1 - .45, VW + 2.4, MT.white); });
        if (n.cord) { const cd = new THREE.Mesh(new THREE.CylinderGeometry(.14, .14, n.cord.x1 - n.cord.x0, 8), std({ color: 0x1f3f77, roughness: .8 })); cd.rotation.z = Math.PI / 2; cd.position.set((n.cord.x0 + n.cord.x1) / 2, n.cord.z, VW - .35); add(cd); [n.cord.x0, n.cord.x1].forEach(ex => { const e = new THREE.Mesh(new THREE.TorusGeometry(.22, .06, 6, 12), MT.steel); e.position.set(ex, n.cord.z, VW - .2); add(e); }); }   // the bungee cord across the open front, between two screw eyes
      }
    }
  }
  const fz = zf(2 + P.fridgeD);                     // fridge front
  bx(L.fr[0], L.fr[1], 0, 8.25, fz, VW - 1, MT.low, 36);
  bx(L.fr[0] + .15, L.fr[1] - .15, 8.25, 8.25 + P.fridgeH, fz, VW - 2, [MT.black, MT.black, MT.black, MT.black, MT.black, MT.greyFront], 24);
  bx(L.fr[1] - 2.6, L.fr[1] - 2, 8.25 + P.fridgeH - 30, 8.25 + P.fridgeH - 8, fz - .9, fz, MT.steel, 8, { cast: false });
  bx(L.fr[0] + .15, L.fr[1] - .15, 8.25 + P.fridgeH * .27, 8.25 + P.fridgeH * .275, fz - .02, fz + .03, MT.gap, 4, { cast: false });
  if (P.microOn) { const mz = zf(P.microIn + 12); bx(L.microX[0], L.microX[1], L.microZ[0] - .75, L.microZ[0], mz, VW - 1, MT.wood, 36); const m0 = L.microBody[0], m1 = L.microBody[1];   /* the microwave is 18.5 wide, as the plan says, centered in the full fridge bay */ bx(m0, m1, L.microZ[0], L.microZ[1], mz, VW - P.microIn, [MT.black, MT.black, MT.black, MT.black, MT.black, MT.greyFront], 10); bx(m0 + 1.4, m1 - 5.4, L.microZ[0] + 1.4, L.microZ[1] - 1.4, mz - .15, mz + .02, MT.glass, 10, { cast: false }); bx(m1 - 4.4, m1 - 1, L.microZ[0] + 1.4, L.microZ[1] - 1.4, mz - .1, mz + .02, MT.black, 6, { cast: false }); }
  // counter cabinet: footprint extruded, countertop slab on top
  const cD = P.cabD, sD = P.sinkD, aS = L.angS, sS = L.sinkS, sE = L.sinkE, cS = L.cabS, cF = cS + (L.walls.some(w => w.id === 'W4') ? P.fwT : 0);   // the cabinet body starts at the far face of the fridge-side wall
  const foot = [[cF, VW], [cF, zf(cD)], [aS, zf(cD)], [sS, zf(sD)], [sE, zf(sD)], [sE, VW]];
  function extrude(h, y0, mat, inset) { const sh = new THREE.Shape(); foot.forEach((p, i) => i ? sh.lineTo(p[0], -p[1]) : sh.moveTo(p[0], -p[1])); sh.closePath(); const g = new THREE.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); const uv = g.attributes.uv, pos = g.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (pos.getX(i) + pos.getY(i)) / 30, pos.getZ(i) / 30 + pos.getY(i) / 40); const m = new THREE.Mesh(g, mat); m.rotation.x = -Math.PI / 2; m.position.y = y0; m.castShadow = true; m.receiveShadow = true; return add(m); }
  extrude(P.counterH - 1.2, 0, MT.wood); extrude(1.2, P.counterH - 1.2, MT.counter);
  { // the counter's front: drawers on the flat part, doors on the rest
    const fzf = zf(cD), pf = .35;
    const fronts = (x0, x1, y0, y1, face, z, angled) => { const m = bx(x0, x1, y0, y1, 0, 1, MT.lowH, 36); m.scale.z = 1; return m; };
    bx(cS + .1, aS - .1, 0, 8.4, fzf - .06, fzf + .02, MT.gap, 8, { cast: false });
    (L.parts || []).filter(p => p.kind === 'drawer').forEach(p => { bx(p.x0 - .2, p.x1 + .2, p.z0 - .2, p.z1 + .2, fzf - .03, fzf + .05, MT.gap, 8, { cast: false }); bx(p.x0, p.x1, p.z0, p.z1, fzf - pf, fzf - .02, MT.lowH, 36); bx((p.x0 + p.x1) / 2 - 2.2, (p.x0 + p.x1) / 2 + 2.2, p.z1 - 1.3, p.z1 - .95, fzf - pf - .5, fzf - pf, MT.black, 4, { cast: false }); });
    // the cab-side column under the top drawer: the tall door with the trash can behind it
    const dm = cS + 14.75; bx(dm + .3, aS - .4, .6, 30.5, fzf - pf, fzf - .02, MT.low, 36); bx(dm + .1, aS - .2, .3, 30.7, fzf - .03, fzf + .05, MT.gap, 8, { cast: false }); bx(dm + 3.5, dm + 3.9, 24, 29, fzf - pf - .55, fzf - pf, MT.black, 4, { cast: false });
    // angled front with the paper towel recess
    const ax = (aS + sS) / 2, az = (zf(cD) + zf(sD)) / 2, ang = Math.atan2(zf(sD) - zf(cD), sS - aS), len = Math.hypot(sS - aS, zf(sD) - zf(cD));
    const ap = bx(-len / 2, len / 2, .4, P.counterH - 1.3, -.2, .2, MT.low, 36); ap.position.set(ax, (.4 + P.counterH - 1.3) / 2, az - .05); ap.rotation.y = -ang;
    const rc = bx(-5, 5, 29.75, 35.25, -.5, .5, MT.dark, 8, { cast: false }); rc.position.set(ax - 1, 32.5, az - .35); rc.rotation.y = -ang;
    // sink cabinet doors
    const sz = zf(sD); [[sS + .2, (sS + sE) / 2 - .1], [(sS + sE) / 2 + .1, sE - .8]].forEach((r, i) => { bx(r[0], r[1], .6, P.counterH - 1.4, sz - pf, sz - .02, MT.low, 36); handle(i ? r[0] + 2 : r[1] - 2, P.counterH - 6, sz - pf - .55, 4, true, 0); });
    bx(sE - .8, sE, 0, P.counterH, sz, VW, MT.low, 36);
    // sink and faucet
    const sx = (sS + sE) / 2 - .4, szz = zf(sD / 2 + .2); bx(sx - 8, sx + 8, P.counterH + .02, P.counterH + .1, szz - 6, szz + 6, MT.steel, 8, { cast: false }); bx(sx - 6.8, sx + 6.8, P.counterH + .11, P.counterH + .15, szz - 5, szz + 5, MT.dark, 8, { cast: false });
    const fa = new THREE.Mesh(new THREE.CylinderGeometry(.5, .6, 7, 12), MT.steel); fa.position.set(sx, P.counterH + 3.6, zf(2.6)); fa.castShadow = true; add(fa);
    const sp = bx(sx - .35, sx + .35, P.counterH + 6.4, P.counterH + 7.1, zf(2.6) - 5.5, zf(2.6) + .4, MT.steel, 4);
  }
  // TV, jar nook, towel
  if (P.tvOn) { bx(76.5, 103.5, P.counterH + 16, P.counterH + 31.4, VW - 2.6, VW - .6, MT.black, 20); bx(77.2, 102.8, P.counterH + 16.7, P.counterH + 30.7, VW - 2.65, VW - 2.55, MT.glass, 20, { cast: false }); }
  { const nk = D.nook, y0 = P.counterH, y1 = P.counterH + P.nookH, dd = 4.5;
    bx(nk[0], nk[1], y0, y1, VW + dd - .1, VW + dd, MT.dark, 10, { cast: false });
    bx(nk[0], nk[1], y1 - .05, y1, VW, VW + dd, MT.wood, 20); bx(nk[0], nk[1], y0, y0 + .6, VW - .1, VW + dd, MT.wood, 20); bx(nk[0], nk[0] + .5, y0, y1, VW - .1, VW + dd, MT.wood, 20); bx(nk[1] - .5, nk[1], y0, y1, VW - .1, VW + dd, MT.wood, 20);
    if (P.nookOn) { const sy = D.nookZ; bx(nk[0] + .4, nk[1] - .4, sy, sy + .75, VW - .2, VW + dd - .4, MT.wood, 20);
      [[y0 + .6], [sy + .75]].forEach(r => { const n = D.jars; for (let j = 0; j < n; j++) { const cx = D.nookX[0] + .75 + P.jarW * (j + .5); const jar = new THREE.Mesh(new THREE.CylinderGeometry(1.55, 1.55, 6.4, 18), MT.jar); jar.position.set(cx, r[0] + 3.2, VW + 2.4); jar.castShadow = false; add(jar); const lid = new THREE.Mesh(new THREE.CylinderGeometry(1.62, 1.62, .6, 18), MT.lid); lid.position.set(cx, r[0] + 6.7, VW + 2.4); add(lid); } }); }
  }
  if (L.hook) { bx(L.hook.x - 3.8, L.hook.x + 3.8, L.hook.z0, L.hook.z0 + 10, VW - .7, VW - .5, std({ color: 0xd8d4c8, roughness: 1 }), 10); bx(L.hook.x - 3.8, L.hook.x + 3.8, L.hook.z0 + 6.5, L.hook.z0 + 7.3, VW - .75, VW - .45, std({ color: 0x4f7c8a, roughness: 1 }), 10); }
  bx(123 - .8, 123, 0, 0.01, 0, 0.01, MT.dark, 4, { cast: false });

  /* ---------- lights ---------- */
  hemiL = new THREE.HemisphereLight(0xe8f0f8, 0x7a6850, .38); scene.add(hemiL);
  const sun = new THREE.DirectionalLight(0xfff1dc, 1.0); sunL = sun; sun.position.set(150, 130, VW + 120); sun.target.position.set(110, 0, 30); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -160, right: 160, top: 160, bottom: -160, near: 20, far: 520 }); sun.shadow.bias = -.0006; scene.add(sun, sun.target);
  const pl = (x, y, z, c, i, dist, shadow) => { const l = new THREE.PointLight(c, i, dist, 2); l.position.set(x, y, z); if (shadow) { l.castShadow = true; l.shadow.mapSize.set(512, 512); l.shadow.bias = -.002; } scene.add(l); ptLights.push([l, i]); return l; };
  L.lights.forEach(l => {   // each puck sits in the plywood (flange 2 3/4 across, about 1/8 in proud of its underside), behind the slat faces, in the gap cut in the slat
    const yp = plyU(l.y), sl = (plyU(l.y + 1) - plyU(l.y - 1)) / 2, d = new THREE.Mesh(new THREE.CylinderGeometry(P.lightD / 2, P.lightD / 2, .15, 28), MT.glow);
    d.position.set(l.x - 6, yp - .07, l.y); d.rotation.x = -Math.atan(sl); add(d); pl(l.x - 6, fin(l.y) - 4, l.y, 0xffe1b0, .85, 200, true); });
  D.cabLights.forEach((x, i) => { const cz = D.cabLightsZ[i], d = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.05, .3, 18), MT.glow); d.position.set(x, cz - .2, P.cabDepth / 2); add(d); pl(x, cz - 3, P.cabDepth / 2 + 3, 0xffd9a0, .5, 90, false); });
  [[20, 1.5], [95, 1.5], [20, VW - 1.5], [95, VW - 1.5]].forEach(p => pl(p[0], hw - 3, p[1], 0xffcf90, .28, 130, false)); pl(-3, hw - 3, VW / 2, 0xffcf90, .25, 100, false);

  /* ---------- camera, viewpoints, controls ---------- */
  const VIEWS = {
    rear: { n: 'From the rear doors', p: [-2.5, 62, 35], t: [150, 48, 36] },
    cab: { n: 'From the cab end', p: [148, 61, 34], t: [-6, 48, 33] },
    kitchen: { n: 'Kitchen', p: [134, 62, 36], t: [86, 42, 62] },
    dinette: { n: 'Dinette', p: [114, 60, 44], t: [122, 38, 6] },
    window: { n: 'Side window', p: [125, 50, 46], t: [121, 49, 0], fov: 62 },
    couch: { n: 'Couch', p: [34, 60, 43], t: [38, 40, 4] },
    shower: { n: 'Shower and fridge', p: [90, 63, 33], t: [38, 36, 60] },
    closet: { n: 'Closet', p: [83, 34, 45], t: [82, 30, 0], fov: 95 },
    bath: { n: 'Wet bath', p: [8, 56, 30], t: [24, 36, 68] },
    valve: { n: 'Shower valve door', p: [17, 44, 36], t: [29.5, 37, 68], fov: 50 },
    fridge: { n: 'Fridge and microwave', p: [47, 50, 20], t: [47, 46, 68] },
    rail: { n: 'Gear box', p: [12, 36, 39], t: [58, 14, 24], fov: 66 },
    under: { n: 'Under the couch', p: [26, 6, 46], t: [24, 9, 4], fov: 80 },
    bed: { n: 'Couch and bed', p: [-2, 46, 40], t: [44, 14, 14], fov: 70 },
    parts: { n: 'Parts: the couch base lifted out', p: [36, 73, 41], t: [38, 28, 8], fov: 74 },
    vent: { n: 'Vent in the leaf', p: [38, 22, 44], t: [60, 14, 26], fov: 60 },
    post: { n: 'Front corner leg (east post)', p: [60, 9, 38], t: [72, 7, 24], fov: 58 },
    backboard: { n: 'Backboard (half moon)', p: [-2, 42, 44], t: [12, 28, 10], fov: 70 },
    lid: { n: 'Gear lid in the deck', p: [36, 66, 52], t: [36, 22, 10], fov: 62 },
    legs: { n: 'Leaf legs, from the east end (bed made up)', p: [76, 12, 34], t: [48, 8, 38], fov: 74 },
  };
  let yaw = 0, pitch = 0, fov = 72, cur = 'rear';
  let liftOn = false;
  function setView(k) { if (k === 'legs' && typeof applyBed === 'function') applyBed(1); if (typeof applyLift === 'function' && G && L.gcab) { if (k === 'parts') { applyLift(.82); liftOn = true; } else if (k === 'post') { applyLift(.55); liftOn = true; } else if (liftOn) { applyLift(0); liftOn = false; } } cur = k; const v = VIEWS[k], p = V(...v.p), t = V(...v.t), d = t.clone().sub(p); camera.position.copy(p); yaw = Math.atan2(d.z, d.x); pitch = Math.atan2(d.y, Math.hypot(d.x, d.z)); fov = v.fov || 72; draw(); document.querySelectorAll('[data-v]').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === k)); }
  function draw() { camera.fov = fov; camera.rotation.order = 'YXZ'; camera.rotation.set(pitch, -yaw - Math.PI / 2, 0); camera.updateProjectionMatrix(); renderer.render(scene, camera); }
  function size() { const w = canvas.parentElement.clientWidth, h = Math.round(w * 9 / 16); renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h, false); canvas.style.width = w + 'px'; canvas.style.height = h + 'px'; camera.aspect = 16 / 9; draw(); }
  let drag = null; canvas.addEventListener('pointerdown', e => { drag = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => { if (!drag) return; yaw -= (e.clientX - drag[0]) * .0045 * (fov / 72); pitch = Math.max(-1.2, Math.min(1.2, pitch + (e.clientY - drag[1]) * .0045 * (fov / 72))); drag = [e.clientX, e.clientY]; draw(); });
  canvas.addEventListener('pointerup', () => { drag = null; }); canvas.addEventListener('pointercancel', () => { drag = null; });
  canvas.addEventListener('wheel', e => { e.preventDefault(); fov = Math.max(35, Math.min(95, fov + e.deltaY * .04)); draw(); }, { passive: false });
  const bar = document.getElementById('views'); Object.keys(VIEWS).forEach(k => { const b = document.createElement('button'); b.textContent = VIEWS[k].n; b.dataset.v = k; b.onclick = () => setView(k); bar.appendChild(b); });
  const mv = (dx) => { const f = V(Math.cos(yaw), 0, Math.sin(yaw)); camera.position.addScaledVector(f, dx); camera.position.x = Math.max(-4, Math.min(152, camera.position.x)); camera.position.z = Math.max(4, Math.min(VW - 4, camera.position.z)); draw(); };
  document.getElementById('fwd').onclick = () => mv(14); document.getElementById('back').onclick = () => mv(-14);
  { const rs = document.getElementById('rs'), pb = document.getElementById('rplay'); let playing = false, ps = 0;
    if (!G) { const b = document.getElementById('railbar'); if (b) b.style.display = 'none'; }
    else if (rs && pb) {      // the pull-out slider is gone (the gear box is fixed)
      rs.oninput = () => { ps = rs.value / 100; applyStep(ps); };
      pb.onclick = () => { if (playing) { playing = false; pb.textContent = 'Play'; return; } if (ps >= 1) ps = 0; playing = true; pb.textContent = 'Pause'; setView('rail'); const from = ps, t0 = performance.now(), dur = 9000 * (1 - from);
        (function tick(now) { if (!playing) return; ps = Math.min(1, from + (1 - from) * ((now - t0) / dur)); applyStep(ps); if (ps >= 1) { playing = false; pb.textContent = 'Play again'; return; } requestAnimationFrame(tick); })(t0); };
    } }
  // the same Play and slider pair for the bed and for lifting the couch out
  const player = (sl, pb, fn, view, secs) => { const rs = document.getElementById(sl), b = document.getElementById(pb); let playing = false, ps = 0; if (!rs || !b) return;
    rs.oninput = () => { ps = rs.value / 100; fn(ps); };
    b.onclick = () => { if (playing) { playing = false; b.textContent = 'Play'; return; } if (ps >= 1) ps = 0; playing = true; b.textContent = 'Pause'; setView(view); const from = ps, t0 = performance.now(), dur = secs * 1000 * (1 - from);
      (function tick(now) { if (!playing) return; ps = Math.min(1, from + (1 - from) * ((now - t0) / dur)); fn(ps); if (ps >= 1) { playing = false; b.textContent = 'Play again'; return; } requestAnimationFrame(tick); })(t0); }; };
  player('bs', 'bplay', applyBed, 'bed', 10); player('ls', 'lplay', applyLift, 'bed', 9); player('gs', 'gplay', applyGear, 'rail', 7);
  /* ---------- looks: the colours (the plan's own, or the dark modern proposal) ---------- */
  const NAT = { low: MT.wood.map, lowH: MT.woodH.map, wall: MT.wall.map, counter: MT.counter.map, floor: MT.floor.map, fabric: MT.fabric.map, pillow: MT.pillow.map, pillow2: MT.pillow2.map, fridge: [MT.fridge.color.getHex(), MT.fridge.metalness, MT.fridge.roughness], gap: MT.gap.color.getHex(), sheet: MT.sheet.color.getHex() };
  let DK = null;
  function setLook(name) {
    const dark = name === 'dark';
    if (dark && !DK) DK = { low: woodTex(0x373a40, true), lowH: woodTex(0x373a40, false), wall: woodTex(0x585b61, true), counter: stoneTex(0x1f2124), floor: plankTex(0x6b645b), fabric: fabricTex(0x4a4d53), pillow: fabricTex(0xc08a3e), pillow2: fabricTex(0x9c5a3c) };
    const T = dark ? DK : NAT, tex = (m, t) => { m.map = t; m.needsUpdate = true; };
    tex(MT.low, T.low); tex(MT.lowH, T.lowH); tex(MT.wall, T.wall); wallMats.forEach(m => tex(m, T.wall)); tex(MT.counter, T.counter); tex(MT.floor, T.floor); tex(MT.fabric, T.fabric); tex(seatMat, T.fabric); tex(backMat, T.fabric); tex(MT.pillow, T.pillow); tex(MT.pillow2, T.pillow2);
    MT.counter.roughness = dark ? .3 : .38;
    const f = dark ? [0x2e3136, .5, .3] : NAT.fridge; MT.fridge.color.setHex(f[0]); MT.fridge.metalness = f[1]; MT.fridge.roughness = f[2];
    MT.gap.color.setHex(dark ? 0x131417 : NAT.gap); MT.sheet.color.setHex(dark ? 0x42464d : NAT.sheet);
    if (hemiL) hemiL.intensity = dark ? .2 : .38; if (sunL) sunL.intensity = dark ? .6 : 1.0;
    ptLights.forEach(a => { a[0].intensity = a[1] * (dark ? 1.8 : 1); });
    document.querySelectorAll('[data-look]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.look === name)));
    const lc = document.getElementById('lookcap'); if (lc) lc.textContent = dark ? 'Dark modern: charcoal lower cabinets and counter, the wall cabinets, closet, table and ceiling in wood, a dark floor and walls, black pulls, a darker fridge, warm 2700 K lights brought up. A proposal: the plan keeps its colours.' : 'The plan\'s own colours: light wood everywhere, a grey counter, oatmeal fabric.';
    draw();
  }
  document.querySelectorAll('[data-look]').forEach(b => { b.onclick = () => setLook(b.dataset.look); });
  window.__look = setLook;
  { const nb = document.getElementById('newc'); if (nb) nb.onclick = () => setNew(!newC); }
  window.addEventListener('resize', size); window.__setView = setView; window.__cam = (pp, tt, ff) => { const p = V(...pp), t = V(...tt), d = t.clone().sub(p); camera.position.copy(p); yaw = Math.atan2(d.z, d.x); pitch = Math.atan2(d.y, Math.hypot(d.x, d.z)); fov = ff || 72; draw(); }; window.__step = applyStep; window.__bed = applyBed; window.__lift = applyLift; window.__gear = applyGear; window.__newc = setNew; setNew(true); window.__ready = true;
  size(); applyStep(0); setView((location.hash || '').slice(1) in VIEWS ? location.hash.slice(1) : 'rear');
})();
