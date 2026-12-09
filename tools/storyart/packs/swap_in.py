#!/usr/bin/env python3
"""Optional helper: wire one Wellspring Rare Pack concept into a copy of index.html (art only change + 3 tiny code hooks).

usage: python3 swap_in.py CONCEPT [INDEX_HTML]     CONCEPT = A | B | C   (default INDEX_HTML = ../../../index.html)

It is idempotent (refuses to run twice). It edits three places:
  1. adds   wellspring: [palette_b64, runs_b64],   as the first key of `const sportsWrapperArt = {`
  2. adds   function isWellspringRarePack(n)       just above `function cS(`
  3. cS(...) draws the wrapper for the Rare Pack   (drawSportsWrapper gets an optional art key)
"""
import sys, json, os
here = os.path.dirname(os.path.abspath(__file__))
concept = sys.argv[1].upper()
path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "..", "..", "..", "index.html")
enc = json.load(open(os.path.join(here, [f for f in os.listdir(here) if f.startswith("wellspring-rare-" + concept.lower()) and f.endswith(".enc.json")][0])))
s = open(path, encoding="utf-8").read()
assert "wellspring: [" not in s, "already applied"

a = "  const sportsWrapperArt = {\n"
assert s.count(a) == 1
s = s.replace(a, a + '    wellspring: ["%s", "%s"],\n' % tuple(enc))

b = "  function drawSportsWrapper(ctx, width, height, product) {\n    const brand = product.brand;\n    const art = sportsWrapperCanvas(brand);\n"
assert s.count(b) == 1
s = s.replace(b, "  function drawSportsWrapper(ctx, width, height, product, artKey) {\n    const brand = product.brand;\n    const art = sportsWrapperCanvas(artKey || brand);\n")

c = "  function cS(t, e, i, n) {\n    if (Object.hasOwn(sportsWrapperArt, n.brand)) {"
assert s.count(c) == 1
s = s.replace(c, '''  // The Wellspring Rare Pack has its own pixel wrapper (the Wildbound Booster keeps the drawn one).
  function isWellspringRarePack(n) {
    const p = B.packs[n.packId] || n;
    return p.id === "wildbound-wells-rare" || /wellspring rare/i.test(p.name || n.name || "");
  }

  function cS(t, e, i, n) {
    if (isWellspringRarePack(n) && Object.hasOwn(sportsWrapperArt, "wellspring")) {
      drawSportsWrapper(t, e, i, n, "wellspring");
      return;
    }
    if (Object.hasOwn(sportsWrapperArt, n.brand)) {''')
open(path, "w", encoding="utf-8").write(s)
print("applied concept", concept, "to", os.path.abspath(path))
