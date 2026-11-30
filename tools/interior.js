/* Builds ../interior.html: a 3D view of the inside of the van, drawn from the plan's own sizes (read from interactive.html in a headless browser).
   The page loads three.js from cdnjs; tools/interior_scene.js builds the scene.
   Run:  node tools/interior.js      (needs playwright + the bundled Chromium; build.sh runs it and skips it if they are missing)
   With SC set it also writes a copy that loads a local three.js (SC/three3d/node_modules/three/build/three.min.js), for stills. */
const {chromium} = require(process.env.NODE_PATH + '/playwright');
const fs = require('fs');

(async () => {
  const b = await chromium.launch({executablePath: '/opt/pw-browsers/chromium'});
  const page = await b.newPage({viewport: {width: 1400, height: 1000}});
  await page.goto('file://' + __dirname + '/../interactive.html'); await page.waitForTimeout(700);
  // THE NEW COUCH IDEA (user, 2026-11-11): the 3D shows the couch 3 1/4 in taller than the plan, so that the 20 in leaf can hang from its underside (deck top 21 in, seat base 21 3/4): the plan itself is NOT changed, so the layout is worked out again here with the taller seat base
  const NC = process.env.PLAN_COUCH ? {} : {platform: 21.75};   // PLAN_COUCH=1 (stills only: it writes nothing into the repo) draws the couch at the plan's own height
  const D = await page.evaluate((NC) => {
    const L = layout(Object.assign({}, (0, eval)('P'), NC));
    const P = L.P, f = v => Math.round(v * 1000) / 1000, o = {};
    Object.keys(P).forEach(k => { if (typeof P[k] === 'number' || typeof P[k] === 'boolean') o[k] = typeof P[k] === 'number' ? f(P[k]) : P[k]; });
    const roofY = []; for (let y = 0; y <= P.vanW + .001; y += 2) roofY.push(f(L.roofZ(Math.min(y, P.vanW))));
    const nk = NK(P);
    return {
      P: o, roofY, roofS: 2, nook: nk, nookX: L.nookX.map(f), nookZ: f(L.nookZ), jars: JN(P),
      cabLights: [P.bedLen / 2, (L.bA[0] + L.bA[1]) / 2 + 6, (L.bB[0] + L.bB[1]) / 2 - 6].map(f), cabLightsZ: [P.cabBotC, P.cabBot, P.cabBot],
      L: {
        cabs: L.cabs, doors: L.doors.map(d => ({x0: f(d.x0), x1: f(d.x1), z0: f(d.z0), z1: f(d.z1)})), cabBots: L.cabBots.map(f), c0: L.c0, c1: L.c1, bA: L.bA, bB: L.bB, tbl: L.tbl.map(f), tableLen: f(L.tableLen),
        fr: L.fr, microX: L.microX.map(f), microBody: L.microBody.map(f), microZ: L.microZ.map(f), cabS: L.cabS, angS: L.angS, sinkS: L.sinkS, sinkE: L.sinkE,
        parts: L.parts.map(p => ({id: p.id, kind: p.kind, x0: f(p.x0), x1: f(p.x1), z0: f(p.z0), z1: f(p.z1)})),
        lights: L.lights.map(l => ({x: f(l.x), y: f(l.y), k: l.k})), ceilF: f(L.ceilF), cabTopWall: f(L.cabTopWall), cabTopF: f(L.cabTopF), closetUp: L.closetUp, closetTopF: f(L.closetTopF), cloDoorTop: f(L.cloDoorTop), slatBlk: L.slatY.map((_, k) => L.slatBlocks(k).map(r => r.map(f))), lining: f(L.lining), slatY: L.slatY.map(f),
        fan: {x: L.fan.x, y: L.fan.y, w: L.fan.w}, ac: {x: L.ac.x, y: L.ac.y, w: L.ac.w},
        hook: L.hook ? {x: f(L.hook.x), z: f(L.hook.z), z0: f(L.hook.z0)} : null,
        split: f(L.split), cloDr: L.cloDr.map(d => ({z0: f(d.z0), z1: f(d.z1)})), hangBot: f(L.hangBot),
        toilet: L.toilet, sn: L.sn, snx: L.snx.map(f), curtain: L.curtain, liner: L.liner ? JSON.parse(JSON.stringify(L.liner, (k, v) => typeof v === 'number' ? f(v) : v)) : null, gcab: L.gcab, cblk: L.cblk, cmod: L.cmod, batt: L.batt.map(f), win: L.win ? JSON.parse(JSON.stringify(L.win, (k, v) => typeof v === 'number' ? f(v) : v)) : null, chairs: L.chairs ? { x0: f(L.chairs.x0), x1: f(L.chairs.x1), d0: f(L.chairs.d0), d1: f(L.chairs.d1), z0: f(L.chairs.z0), z1: f(L.chairs.z1) } : null, gear: L.gear ? JSON.parse(JSON.stringify(L.gear, (k, v) => typeof v === 'number' ? f(v) : v)) : null,
        walls: L.walls.map(w => ({id: w.id, side: w.side, x0: f(w.x0), x1: f(w.x1), d: f(w.d)})),
      },
    };
  }, NC);
  await b.close();
  const scene = fs.readFileSync(__dirname + '/interior_scene.js', 'utf8');
  const css = `:root{color-scheme:light dark;--bg:#fbfaf7;--card:#fff;--ink:#26241f;--mute:#6a665c;--line:#d9d5ca;--acc:#185FA5}
  @media (prefers-color-scheme:dark){:root{--bg:#1b1a17;--card:#242320;--ink:#ece9e0;--mute:#aaa598;--line:#3d3b34;--acc:#6fb1ee}}
  *{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 -apple-system,"Segoe UI",system-ui,sans-serif}
  .wrap{max-width:1180px;margin:0 auto;padding-block:16px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
  h1{font-size:24px;margin:6px 0 2px}.lead{color:var(--mute);margin:0 0 10px;font-size:15px}
  .stage{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#222;line-height:0}
  canvas{display:block;touch-action:none;cursor:grab;max-width:100%}
  .bar{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
  button{font:inherit;font-size:14px;padding:6px 12px;border:1px solid var(--line);border-radius:18px;background:var(--card);color:var(--ink);cursor:pointer}
  button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
  .note{color:var(--mute);font-size:14px;margin:8px 0}.sl{display:flex;gap:10px;align-items:center;font-size:14px;flex:1 1 320px}.sl input{flex:1;min-width:120px}`;
  const body = `<div class="wrap"><h1>Inside the van, in 3D</h1>
  <p class="lead">A 3D model built from the plan's own sizes: the walls and the cabinets in a light wood stain, the countertop medium grey, a light grey plywood ceiling under light wood planks. Drag to look around, scroll or pinch to zoom, and use the buttons to jump to a viewpoint or to step along the van. Under the couch, the inverter and the two chargers sit on one pull-out shelf over the battery: the shelf is the sliding top of a gear cabinet (two floor-mounted panels, the battery on the floor under it): press Play (or drag the slider) to see it slide out into the aisle. The couch above is a removable frame on three wall blocks with its deck on top, lifting out in one piece. In the wet bath the back wall is one solid PVC sheet with the nook cut out of it, and the shower valve is on a small hinged door in it (four screws, the hinge on the cab side); the curtains hang on one U-shaped rail and are drawn pulled aside.</p>
  <div class="stage"><canvas id="c" width="1280" height="720"></canvas></div>
  <div class="bar" id="views"></div>
  <div class="bar" id="looks"><button data-look="natural" type="button" aria-pressed="true">Look: the plan's colours</button><button data-look="dark" type="button" aria-pressed="false">Look: dark modern</button></div>
  <p class="note" id="lookcap"></p>
  <div class="bar"><button id="back" type="button">Step back</button><button id="fwd" type="button">Step forward</button></div>
  <div class="bar" id="railbar"><button id="rplay" type="button">Play</button><label class="sl">The gear shelf sliding out of its cabinet <input type="range" id="rs" min="0" max="100" value="0"></label></div>
  <p class="note" id="cap"></p>
  <p class="note"><b>The new couch idea (a proposal, not yet in the plan).</b> The couch is 3 1/4 in taller here than in the plan (deck top 21 in, seat top 26 in), so that the 20 in leaf can hang down over the front of the couch from a hinge under the deck and swing up for the bed; the gear shelf no longer pulls out, it is reached through a loose lid in the deck that you lift off. The plan, the diagrams and the other pages still show the couch as it was.</p>
  <div class="bar" id="gearbar"><button id="gplay" type="button">Play</button><label class="sl">Opening the gear lid in the deck <input type="range" id="gs" min="0" max="100" value="0"></label></div>
  <p class="note" id="gcap"></p>
  <div class="bar" id="bedbar"><button id="bplay" type="button">Play</button><label class="sl">The couch becomes a bed <input type="range" id="bs" min="0" max="100" value="0"></label></div>
  <p class="note" id="bcap"></p>
  <div class="bar" id="liftbar"><button id="lplay" type="button">Play</button><label class="sl">The leaf, then the couch frame, lift out of the van <input type="range" id="ls" min="0" max="100" value="0"></label></div>
  <p class="note" id="lcap"></p>
  <p class="note">This is a rendering of a model, not a photograph. The positions and sizes come from the plan. The finishes are placeholders where you have not chosen: the fabric (oatmeal), the floor (a mid grey-brown plank), the fridge (white), the pulls (black), and the cab seen through the open end. The sliding door is drawn open with daylight coming in.</p></div>`;
  const mk = three => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Van interior in 3D</title><style>${css}</style></head><body>${body}<script src="${three}"></script><script>const D=${JSON.stringify(D)};</script><script>${scene}</script></body></html>`;
  if (process.env.PLAN_COUCH) { fs.writeFileSync(process.env.SC + '/three3d/interior_plan.html', mk('node_modules/three/build/three.min.js')); console.log('plan-height couch written to the scratchpad only'); await b.close(); return; }
  fs.writeFileSync(__dirname + '/../interior.html', mk('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js'));
  if (process.env.SC) {
    fs.writeFileSync(process.env.SC + '/three3d/interior_local.html', mk('node_modules/three/build/three.min.js'));
    fs.mkdirSync(process.env.SC + '/in3d', {recursive: true});
    fs.writeFileSync(process.env.SC + '/in3d/index.html', `<meta name="claude:viewport-fit-sides" content="cover">\n<title>Van Interior 3D</title>\n<style>${css}</style>\n${body}\n<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>\n<script>const D=${JSON.stringify(D)};</script>\n<script>${scene}</script>\n`);
  }
  console.log('interior.html written, data', JSON.stringify(D).length, 'bytes');
})();
