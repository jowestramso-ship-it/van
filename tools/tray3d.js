/* Builds ../tray3d.html: a 3D picture of the gear box (user, 2026-11-30: a top plate on two sides, 25 wide x 20 deep x 17 high with the gear, the battery under it, its east side against the closet's
   outside wall) with the user's real board on its top plate (section 1c of the electric page), the Class T holder and the shunt on the inner face of its east side, and the TS-30, the AC panel and the fuse
   block on its west face. It is its own small page next to the interior 3D view (interior.js, interior_scene.js, interior.html). The file keeps its old name tray3d.html (the page was the pull-out tray).
   The page loads three.js r128 from cdnjs. Units are inches: X along the wall from the back mark, Y up, Z out from the driver wall.
   Run:  node tools/tray3d.js     (with SC set it also writes SC/three3d/tray3d_local.html, which loads a local three.js for stills, and SC/tray3d/index.html for the artifact) */
const fs = require('fs');
const { TRAY_PARTS } = require('./elhub.js');
const CDN = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';

const css = `
:root { --bg: #f6f4ee; --fg: #23211c; --mut: #5f5e5a; --card: #fff; --line: #d3d1c7; --acc: #185FA5; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: #1d1f23; --fg: #ecebe6; --mut: #a8a79f; --card: #272a30; --line: #3d4047; --acc: #7db4ff; color-scheme: dark; } }
:root[data-theme="dark"] { --bg: #1d1f23; --fg: #ecebe6; --mut: #a8a79f; --card: #272a30; --line: #3d4047; --acc: #7db4ff; color-scheme: dark; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 15px/1.5 -apple-system, "Segoe UI", system-ui, sans-serif; }
.wrap { max-width: 1180px; margin: 0 auto; padding-block: 16px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
h1 { font-size: 24px; margin: 4px 0 2px; } .lead { color: var(--mut); margin: 4px 0 12px; max-width: 70ch; }
.bar { display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center; margin: 8px 0; }
.bar button { font: inherit; padding: 6px 12px; border: 1px solid var(--line); border-radius: 8px; background: var(--card); color: var(--fg); cursor: pointer; }
.bar button.on { border-color: var(--acc); color: var(--acc); font-weight: 600; }
.bar label { display: inline-flex; gap: 6px; align-items: center; }
.stage { position: relative; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; background: #e9eef3; touch-action: none; }
.stage canvas { display: block; width: 100%; height: 100%; }
.lbl { position: absolute; transform: translate(-50%, -100%); padding: 0 5px; font-size: 11px; line-height: 1.3; font-weight: 600; background: rgba(255,255,255,.92); color: #1b1a17; border: 1px solid #555; border-radius: 6px; white-space: nowrap; pointer-events: none; }
.lbl.fixed { border-color: #B45309; } .lbl.wall { border-color: #185FA5; } .lbl.tray { border-color: #2E7D32; }
.key { display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 13px; color: var(--mut); margin: 8px 0; }
.sw { display: inline-block; width: 12px; height: 12px; border-radius: 3px; vertical-align: -1px; margin-right: 5px; border: 1px solid #555; }
.note { font-size: 13.5px; color: var(--mut); max-width: 80ch; }
`;

const body = `<div class="wrap">
  <h1>The gear box in 3D</h1>
  <p class="lead">The plan's gear box with your real board on its top plate, as in section 1c of the electrical page: a plywood top plate on two sides, 25 wide x 20 deep x 17 high with the gear, the battery under it and the wheel well under its back. The TS-30, the AC panel and the fuse block are on its west face, the Class T holder and the shunt inside, on its east side. Drag to look around, pinch or scroll to zoom.</p>
  <div class="bar">
    <button data-v="aisle" type="button" class="on">From the aisle</button><button data-v="above" type="button">From above</button><button data-v="rear" type="button">From the rear doors</button><button data-v="close" type="button">Close up</button><button data-v="divider" type="button">The west face</button>
  </div>
  <div class="bar"><label><input type="checkbox" id="cDeck"> couch deck</label><label><input type="checkbox" id="cCab" checked> cables</label><label><input type="checkbox" id="cLab" checked> labels</label></div>
  <div class="stage" id="stage"><canvas id="c"></canvas><div id="labels"></div></div>
  <div class="key"><span><i class="sw" style="background:#e2c48a"></i>the gear box (a top plate on two sides) and what is on it</span><span><i class="sw" style="background:#cbd0d6"></i>the closet's side, which the box stands against</span><span><i class="sw" style="background:#6fa8dc"></i>the TS-30 and the other parts on the west face</span><span><i class="sw" style="background:#2f3a46"></i>the battery, on the floor under the plate</span></div>
  <p class="note">Positions of the parts on the plate are read from your photo (good to about 2 in). The Class T holder, shunt, AC panel and fuse block use typical sizes and my choice of place (the box is new); the TS-30 is from its listing. The box does not move, so the two battery cables only need a short service loop. The couch base stands over it and does not touch it (tick "couch deck" to see the deck 3 1/4 in over the tallest unit).</p>
</div>`;

const script = `
const PARTS = ${JSON.stringify(TRAY_PARTS.map(q => ({ k: q.k, n: q.n, x0: q.x0, x1: q.x1, z0: q.z0, z1: q.z1, h: q.h, c: q.c })))};
(function () {
  const stage = document.getElementById('stage'), canvas = document.getElementById('c'), labelsEl = document.getElementById('labels');
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9eef3);
  const camera = new THREE.PerspectiveCamera(38, 1.6, 1, 800);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x7c8590, .5)); const dl = new THREE.DirectionalLight(0xffffff, .5); dl.position.set(40, 90, 110); scene.add(dl);
  const mat = (c, o) => new THREE.MeshLambertMaterial(Object.assign({ color: c }, o || {}));
  function box(x0, x1, y0, y1, z0, z1, c, parent, o) {
    const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), m = new THREE.Mesh(g, mat(c, o));
    m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    m.add(new THREE.LineSegments(new THREE.EdgesGeometry(g), new THREE.LineBasicMaterial({ color: 0x22262b, transparent: true, opacity: .5 })));
    (parent || scene).add(m); return m;
  }
  function cyl(x, y0, y1, z, r, c, parent) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, y1 - y0, 16), mat(c)); m.position.set(x, (y0 + y1) / 2, z); (parent || scene).add(m); return m; }
  // the van around it
  box(14, 88, -.6, 0, -.6, 36, 0xc9c5bb); box(14, 88, 0, 28, -.6, 0, 0xe0d3b4);
  box(42, 76, 0, 7.5, 0, 7, 0x8b8f94);
  const battery = box(52, 73, 0, 9.5, 7, 17, 0x2f3a46);
  cyl(71.4, 9.5, 10.5, 9.5, .7, 0xd93025); cyl(71.4, 9.5, 10.5, 14.5, .7, 0x1b1b1b);
  box(74, 75.5, 0, 24, 0, 25, 0xcaa468, null, { transparent: true, opacity: .55 });                          // the closet's side (the box stands against it)
  const deck = box(5, 74, 20.25, 21, 0, 26, 0xb98f5a, null, { transparent: true, opacity: .4 }); deck.visible = false;     // the couch deck, 3 1/4 in over the tallest unit
  // the gear box (it does not move): two 3/4 in sides under the top plate; each side is notched at its back bottom corner for the wheel well
  const tray = new THREE.Group(); scene.add(tray);
  [[49, 49.75], [73.25, 74]].forEach(r => { box(r[0], r[1], 0, 11.75, 7.25, 20, 0xcaa468, tray); box(r[0], r[1], 7.75, 11.75, 0, 7.25, 0xcaa468, tray); });
  box(49, 74, 11.75, 12.5, 0, 20, 0xe2c48a, tray);
  PARTS.forEach(q => box(q.x0, q.x1, 12.5, 12.5 + q.h, q.z0, q.z1, q.c, tray));
  // the Class T holder (above the wheel well) and the shunt (in front of the battery) on the inner face of the east side
  box(71.25, 73.25, 8.2, 10.7, .75, 6.25, 0x30343a); box(71.25, 73.25, 2.5, 7.5, 17.2, 19.8, 0xc9803f);
  // the TS-30, the AC panel and the fuse block on the box's west face (the outer face of the west side, x = 49, that looks toward the rear doors; the positions are those of section 1b, drawing EF3)
  box(44.25, 49, 1.5, 11.15, 12.6, 19.85, 0x6fa8dc); box(46, 49, 1.5, 8.5, 7.45, 12.4, 0xbfc5cc); box(47, 49, 8.05, 11.55, .5, 6.5, 0x2a2d33);
  // the two battery cables: battery post to the fixed part (Class T / shunt) to the bus bar on the tray, with the slack the tray needs
  const red = PARTS.find(q => q.k === 'rb'), blk = PARTS.find(q => q.k === 'bb');
  const cables = new THREE.Group(); scene.add(cables);
  const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const spec = [      // battery post, then the Class T holder (red) or the shunt (black), then up through a hole in the plate to the bus bar
    { col: 0xd93025, pts: [V3(71.4, 10.5, 9.5), V3(72.3, 10.2, 6.6), V3(72.3, 9.5, 3.5), V3(66, 11.0, 3.4), V3((red.x0 + red.x1) / 2, 11.6, 6), V3((red.x0 + red.x1) / 2, 14.3, 6)] },
    { col: 0x111111, pts: [V3(71.4, 10.5, 14.5), V3(72.3, 9.8, 17.0), V3(72.3, 6.0, 18.5), V3(66, 11.0, 17.4), V3((blk.x0 + blk.x1) / 2, 11.6, 16.6), V3((blk.x0 + blk.x1) / 2, 14.3, 16.6)] }];
  function buildCables() {
    while (cables.children.length) { const c = cables.children.pop(); c.geometry.dispose(); }
    spec.forEach(sp => cables.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(sp.pts), 90, .55, 8, false), mat(sp.col))));
  }
  let slide = 0, slideTarget = 0;
  // labels
  const LAB = [
    ['BELTTT inverter', 'tray', () => cen('inv', 1), true], ['LiTime DC-DC', 'tray', () => cen('dc', 1), true], ['shore charger (VEVOR)', 'tray', () => cen('ch', 1), true],
    ['red bus bar', 'tray', () => cen('rb', 1.6), true], ['black bus bar', 'tray', () => cen('bb', 1.6), true], ['100 A breaker', 'tray', () => cen('br', 1), true],
    ['battery (under the plate)', 'fixed', () => new THREE.Vector3(60, 4, 17.2), false], ['Class T holder', 'fixed', () => new THREE.Vector3(72.3, 9.5, 3.5), false], ['shunt', 'fixed', () => new THREE.Vector3(72.3, 6.0, 18.5), false],
    ['TS-30 transfer switch', 'wall', () => new THREE.Vector3(46.6, 12.9, 16.2), false], ['AC panel', 'wall', () => new THREE.Vector3(47.5, 8.8, 9.9), false], ['10-way fuse block', 'wall', () => new THREE.Vector3(48, 11.9, 3.5), false], ['gear box top plate', 'fixed', () => new THREE.Vector3(52, 12, 19), false],
    ['closet', 'fixed', () => new THREE.Vector3(75, 24.5, 12), false]
  ].map(a => { const d = document.createElement('div'); d.className = 'lbl ' + a[1]; d.textContent = a[0]; labelsEl.appendChild(d); return { el: d, get: a[2], mv: a[3] }; });
  function cen(k, up) { const q = PARTS.find(p => p.k === k); return new THREE.Vector3((q.x0 + q.x1) / 2, 12.5 + q.h + up, (q.z0 + q.z1) / 2); }
  // camera: orbit around a target
  const view = { yaw: 0, pitch: 38, dist: 100, tx: 56, ty: 9, tz: 13 }, goal = Object.assign({}, view);
  const PRESET = { aisle: { yaw: 0, pitch: 38, dist: 100, tx: 56, ty: 9, tz: 13 }, above: { yaw: 0, pitch: 84, dist: 100, tx: 56, ty: 6, tz: 13 }, rear: { yaw: -72, pitch: 28, dist: 100, tx: 56, ty: 9, tz: 13 }, close: { yaw: 14, pitch: 42, dist: 56, tx: 62, ty: 11, tz: 16 }, divider: { yaw: -68, pitch: 16, dist: 50, tx: 48, ty: 8, tz: 12 } };
  function setCam() {
    const yaw = view.yaw * Math.PI / 180, pit = view.pitch * Math.PI / 180;
    camera.position.set(view.tx + view.dist * Math.cos(pit) * Math.sin(yaw), view.ty + view.dist * Math.sin(pit), view.tz + view.dist * Math.cos(pit) * Math.cos(yaw));
    camera.lookAt(view.tx, view.ty, view.tz);
  }
  function resize() { const w = stage.clientWidth, h = Math.max(380, Math.min(680, Math.round(w * .62))); stage.style.height = h + 'px'; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
  let dirty = true;
  function frame() {
    let moving = false;
    if (Math.abs(slideTarget - slide) > .02) { slide += (slideTarget - slide) * .12; moving = true; } else if (slide !== slideTarget) { slide = slideTarget; moving = true; }
    if (moving) { tray.position.z = slide; buildCables(); }
    ['yaw', 'pitch', 'dist', 'tx', 'ty', 'tz'].forEach(k => { if (Math.abs(goal[k] - view[k]) > .01) { view[k] += (goal[k] - view[k]) * .18; moving = true; } else view[k] = goal[k]; });
    if (moving || dirty) {
      setCam(); renderer.render(scene, camera); dirty = false;
      const w = stage.clientWidth, h = stage.clientHeight, show = document.getElementById('cLab').checked;
      LAB.forEach(l => { const p = l.get(); if (l.mv) p.z += slide; p.project(camera); const ok = show && p.z < 1; l.el.style.display = ok ? '' : 'none'; if (ok) { l.el.style.left = ((p.x + 1) / 2 * w) + 'px'; l.el.style.top = ((1 - p.y) / 2 * h) + 'px'; } });
    }
    requestAnimationFrame(frame);
  }
  // controls
  let drag = null, pinch = null;
  const pts = new Map();
  stage.addEventListener('pointerdown', e => { stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); drag = [e.clientX, e.clientY]; });
  stage.addEventListener('pointermove', e => {
    if (!pts.has(e.pointerId)) return; const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const a = [...pts.values()], d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]); if (pinch) goal.dist = Math.max(25, Math.min(220, goal.dist * pinch / d)); pinch = d; return; }
    goal.yaw -= (e.clientX - prev[0]) * .4; goal.pitch = Math.max(4, Math.min(88, goal.pitch + (e.clientY - prev[1]) * .3)); view.yaw = goal.yaw; view.pitch = goal.pitch; dirty = true;
  });
  const up = e => { pts.delete(e.pointerId); pinch = null; };
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
  stage.addEventListener('wheel', e => { e.preventDefault(); goal.dist = Math.max(25, Math.min(220, goal.dist * (1 + Math.sign(e.deltaY) * .08))); }, { passive: false });
  document.querySelectorAll('[data-v]').forEach(b => b.addEventListener('click', () => { Object.assign(goal, PRESET[b.dataset.v]); document.querySelectorAll('[data-v]').forEach(x => x.classList.toggle('on', x === b)); }));
  document.getElementById('cDeck').addEventListener('change', e => { deck.visible = e.target.checked; dirty = true; });
  document.getElementById('cCab').addEventListener('change', e => { cables.visible = e.target.checked; dirty = true; });
  document.getElementById('cLab').addEventListener('change', () => { dirty = true; });
  window.addEventListener('resize', () => { resize(); dirty = true; });
  window.__tray = { set: o => { Object.assign(goal, o.view || {}); Object.assign(view, o.view || {}); if (o.slide != null) { slide = slideTarget = o.slide; tray.position.z = slide; } buildCables(); dirty = true; } };
  resize(); buildCables(); setCam(); frame();
})();`;

const page = three => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Gear Box in 3D</title><style>${css}</style></head><body>${body}<script src="${three}"></script><script>${script}</script></body></html>`;
fs.writeFileSync(__dirname + '/../tray3d.html', page(CDN));
console.log('tray3d.html', page(CDN).length);
if (process.env.SC) {
  fs.mkdirSync(process.env.SC + '/three3d', { recursive: true }); fs.mkdirSync(process.env.SC + '/tray3d', { recursive: true });
  fs.writeFileSync(process.env.SC + '/three3d/tray3d_local.html', page('node_modules/three/build/three.min.js'));
  fs.writeFileSync(process.env.SC + '/tray3d/index.html', `<meta name="claude:viewport-fit-sides" content="cover">\n<title>Gear Box in 3D</title>\n<style>${css}</style>\n${body}\n<script src="${CDN}"></script>\n<script>${script}</script>\n`);
}
