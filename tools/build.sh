#!/bin/sh
# Rebuild everything from the sources in this folder.
#   interactive.html  = ia_head.html, zoom.js and the four other ia_* files joined
#   sides.html        = first-draft.html (the first draft) patched step by step by gen2.py, which runs
#                       cur, plan, couch, leaf, ceiling, letters, toggle and zoom .py in that order
#   install.html      = the illustrated fan and A/C install steps (install.py)
#   window.html       = the illustrated side window install steps (window.py, uses install.py's helpers)
#   window-template.html = the side window measured from the owner's photos, with the cutout numbers (wtemplate.py)
#   wall-map.html     = the see-through wall marking map, read off interactive.html in a headless browser (wallmap.js; needs node + playwright, skipped if they are missing)
#   electric.html     = the electrical and lighting layout (electric.js, same method as wall-map.html)
#   interior.html     = the 3D view of the inside of the van, drawn from the plan's sizes (interior.js + interior_scene.js; needs node + playwright, skipped if missing)
#   tray3d.html, valve3d.html, leaf3d.html, legfold3d.html, bracket3d.html, cord3d.html, foot3d.html, legswing3d.html = the gear tray in 3D (tray3d.js), the shower valve behind its door in 3D (valve3d.js), the bed leaf with its hinges in 3D (leaf3d.js) the leaf's legs and their cord in 3D (legfold3d.js) one leg bracket in 3D (bracket3d.js) and the cord and knob in 3D (cord3d.js; legparts3d.js is the piece of page script that leaf3d.js and legfold3d.js share)
#   site/             = the copy for posting (make-site.py), with the build guide in site/build/ (tools/buildguide.py: one page per part of the build, in order, from sides.html, install.html, window.html, the plan table (tools/plan_rows.json), tools/build_steps.json and furring-cut-list.md)
set -e
cd "$(dirname "$0")"
# stop at once if a script that makes a page has a syntax error (a statement swallowed by a // comment once broke the 3D page without any message)
for f in interior_scene.js interior.js leaf3d.js legfold3d.js bracket3d.js cord3d.js foot3d.js legswing3d.js tray3d.js valve3d.js wallmap.js electric.js elhub.js elwires.js elcards.js wirecheat.js buildsteps.js; do
  if [ -f "$f" ] && ! node --check "$f" 2>/dev/null; then echo "syntax error in $f"; node --check "$f"; exit 1; fi
done
cat ia_head.html zoom.js ia_core.js ia_elev.js ia_plan.js ia_ui.js > ../interactive.html
node buildsteps.js 2>/dev/null || echo 'build_steps.json not rebuilt (node + playwright needed)'
python3 gen2.py
python3 furrlist.py
python3 install.py
python3 window.py
python3 wtemplate.py
node wallmap.js 2>/dev/null || echo 'wall-map.html not rebuilt (node + playwright needed)'
node electric.js 2>/dev/null || echo 'electric.html not rebuilt (node + playwright needed)'
# the 3D pages are ON HOLD while the file HOLD_3D is here (user, 2026-12-03: 'don't build or redo anymore 3d until i say'): delete it when the user lifts the hold
if [ -f HOLD_3D ]; then
  echo '3D pages NOT rebuilt: on hold (tools/HOLD_3D)'
else
  node interior.js 2>/dev/null || echo 'interior.html not rebuilt (node + playwright needed)'
  node tray3d.js >/dev/null 2>&1 || echo 'tray3d.html not rebuilt'
  node valve3d.js >/dev/null 2>&1 || echo 'valve3d.html not rebuilt'
  node leaf3d.js >/dev/null 2>&1 || echo 'leaf3d.html not rebuilt'
  node legfold3d.js >/dev/null 2>&1 || echo 'legfold3d.html not rebuilt'
  node bracket3d.js >/dev/null 2>&1 || echo 'bracket3d.html not rebuilt'
  node cord3d.js >/dev/null 2>&1 || echo 'cord3d.html not rebuilt'
  node foot3d.js >/dev/null 2>&1 || echo 'foot3d.html not rebuilt'
  node legswing3d.js >/dev/null 2>&1 || echo 'legswing3d.html not rebuilt'
fi
cd ..
python3 make-site.py
