# Wildbound rebalance: final spec

This makes every creature's Wilds base stats follow its rarity, so the order is Common < Uncommon < Rare < Story Guardian / Ancient < Crownmorrow < God, with a sensible order inside each tier. It is seven edits to `index.html` (five rarity and stat edits, then two small battle edits in the last section, Battle balance), a verify script, and the final ranking of all 306 creatures that the result must match.

## Before you start

- Work on a new `claude/...` branch cut from `origin/main` (f27d07e). Edit only `index.html`. **Do not merge to main.**
- Every find-string below occurs exactly once in `index.html`. Line numbers are approximate.
- Do the edits in order. Copy each block exactly (two-space indents).

## Edit 1. Lumen Reach rarity (19 rows in `waveCreatures`, about lines 53829-53917)

In each row only the fifth value (the rarity) changes. Replace each line of the first block with the line at the same position in the second block; the rest of the row stays as it is.

**Find**
```js
["Mossbridge", "Stone", "Grove", 5, "R", "briar"
["Aerocorn", "Grove", "Gale", 3, "U", "briar"
["Spinferno", "Ember", "", 2, "C", "cinder"
["Ventrawl", "Ember", "Tide", 3, "C", "cinder"
["Hexfolio", "Dusk", "", 3, "U", "dusk"
["Inkognito", "Dusk", "", 3, "C", "dusk"
["Pyrelope", "Ember", "Grove", 4, "U", "dusk"
["Tuftremor", "Gale", "Stone", 2, "C", "tidal"
["Opalump", "Stone", "", 2, "C", "cinder"
["Zephloop", "Gale", "", 1, "C", "tidal"
["Craghelm", "Stone", "", 3, "C", "dusk"
["Fluefoot", "Ember", "Gale", 3, "U", "cinder"
["Bellowblaze", "Gale", "", 3, "C", "cinder"
["Amphorage", "Tide", "", 3, "C", "tidal"
["Flarefrill", "Ember", "", 3, "U", "cinder"
["Bloomhang", "Grove", "", 2, "C", "briar"
["Jellicone", "Tide", "", 2, "C", "tidal"
["Orchveil", "Grove", "", 3, "U", "briar"
["Scarpwing", "Gale", "Stone", 3, "U", "tidal"
```

**Replace with**
```js
["Mossbridge", "Stone", "Grove", 5, "U", "briar"
["Aerocorn", "Grove", "Gale", 3, "C", "briar"
["Spinferno", "Ember", "", 2, "U", "cinder"
["Ventrawl", "Ember", "Tide", 3, "U", "cinder"
["Hexfolio", "Dusk", "", 3, "R", "dusk"
["Inkognito", "Dusk", "", 3, "U", "dusk"
["Pyrelope", "Ember", "Grove", 4, "R", "dusk"
["Tuftremor", "Gale", "Stone", 2, "U", "tidal"
["Opalump", "Stone", "", 2, "U", "cinder"
["Zephloop", "Gale", "", 1, "U", "tidal"
["Craghelm", "Stone", "", 3, "U", "dusk"
["Fluefoot", "Ember", "Gale", 3, "R", "cinder"
["Bellowblaze", "Gale", "", 3, "U", "cinder"
["Amphorage", "Tide", "", 3, "U", "tidal"
["Flarefrill", "Ember", "", 3, "C", "cinder"
["Bloomhang", "Grove", "", 2, "U", "briar"
["Jellicone", "Tide", "", 2, "U", "tidal"
["Orchveil", "Grove", "", 3, "R", "briar"
["Scarpwing", "Gale", "Stone", 3, "C", "tidal"
```

## Edit 2. Original creature rarity (`rareCreatures` and `uncommonCreatures`, about lines 53940-53941)

Any id in neither set is Common.

**Find**
```js
  const rareCreatures = new Set([5, 22, 23, 24, 30, 35, 43, 47, 54, 60, 62, 75, 86, 92, 94, 96, 114, 116, 118, 123, 131, 137, 147, 150]);
  const uncommonCreatures = new Set([3, 7, 8, 13, 21, 25, 38, 39, 40, 48, 49, 50, 58, 61, 67, 70, 72, 73, 81, 84, 89, 91, 99, 100, 102, 110, 112, 117, 119, 121, 130, 133, 135, 142, 143, 146]);
```

**Replace with**
```js
  const rareCreatures = new Set([5, 23, 24, 30, 43, 47, 50, 54, 62, 75, 86, 91, 92, 94, 114, 116, 118, 119, 121, 123, 131, 137, 147, 150]);
  const uncommonCreatures = new Set([7, 8, 13, 21, 22, 25, 32, 35, 36, 38, 39, 40, 48, 55, 58, 60, 61, 67, 89, 96, 99, 100, 102, 105, 107, 110, 112, 117, 122, 130, 134, 140, 142, 143]);
```

## Edit 3. Lumen Reach standout bonuses (about line 54866)

The three Elite Rares (Starshroud, Solclipse, Frightkite) share one standout bonus (12%). Glazefin (6%) and Mawvine (4%) keep a smaller one; Starswell, Coalhowl and Mossbridge have none, so their `STAT_ADJUST` multipliers stay close to 1.

**Find**
```js
  // Extra lift per standout (sized so each lands where it should: the aces Elite, the rest just short of it).
  const WAVE_STARS341 = { Mawvine: 21, Solclipse: 6, Starswell: 15, Starshroud: 17, Mossbridge: 14, Coalhowl: 6, Frightkite: 4, Glazefin: 17 };
```

**Replace with**
```js
  // Extra lift per standout, in percent (added to Power, Defense and Speed, and scaling Wilds HP).
  const WAVE_STARS341 = { Mawvine: 4, Solclipse: 12, Starshroud: 12, Frightkite: 12, Glazefin: 6 };
```

## Edit 4. Base stats: replace `wildsBaseStats` (about lines 54831-54862)

Replace the whole function below with the new block, which also adds the tier bands, the helper functions and the per-creature multiplier table just above it. What it does:

- **Tier bands** (`BASE_FIT`): Commons 300-372, Uncommons 360-430, Rares from 420 up; Ancients by might: 400-440, 425-465, 470-505. A total outside its band is pulled back toward it, keeping only the slope share of the excess. Only Power, Defense and Speed are scaled; HP is never touched.
- **Ancients:** +34 Power, +34 Defense, +20 Speed first, then the band for their might; then the `STAT_ADJUST` entries under Ancients put the 19 Ancients in one fixed order (best first), keeping their totals between 406 and 501 (median 462).
- **Story creatures:** +5 to every stat; Story Guardians +30; then the `STAT_ADJUST` entries under Story put the 24 Story creatures in one fixed order (best first), keeping their totals between 337 and 406.
- **Type-balance tier moves:** Bellowblaze, Gyreling, Amphorage and Gustspire (Common to Uncommon), Hailhart (Uncommon to Rare), and Graveling, Gemgob, Flarefrill and Lavalope (Uncommon to Common) keep their current totals (through `STAT_ADJUST` entries where the tier band would change them) and sit in their new tier by total; every other creature keeps its relative order. Lavalope is later moved down to the middle of the Common tier, at the Common median. Bloomhang, Jellicone and Parafinch (Common to Uncommon), Geodimp, Blazesnout and Lunarkettle (Uncommon to Common) and Orchveil (Uncommon to Rare) are moved the same way, and Scarpwing (Uncommon to Common) so the Tidal Veil pack has more Commons than Uncommons.
- **Gods:** Wilds HP = card HP + 40, Power 122-134, Defense 116-128 and Speed 120-132 (plus family bias); then the `STAT_ADJUST` entries under Gods put the six gods in one fixed order (best first), keeping their totals between 624 and 653 (God Wilds HP always stays at least their card HP and above every non-god). **Crownmorrow:** 208 / 124 / 118 / 128.
- **Commons, Uncommons and Rares:** the `STAT_ADJUST` entries under Commons, Uncommons and Rares put all 143 Commons, 70 Uncommons and 37 Rares in one fixed order each (best first), keeping the tier totals between 296 and 380 (Commons), 352 and 441 (Uncommons) and 414 and 538 (Rares); a creature whose natural total is far from its place shares the change between Power/Defense/Speed and Wilds HP (so almost every multiplier is within 12% of 1 and none is more than about 20% away), and small HP trims keep equal totals in the right order (total, then HP, then id). The three Elite Rares are Starshroud, Solclipse and Frightkite. The verify script checks all six orders (Common, Uncommon, Rare, Story, Ancient, God).
- **`STAT_ADJUST`:** a final per-creature multiplier on Power, Defense and Speed for every tier, including Story creatures, Ancients and Gods. A pair `[multiplier, hpMultiplier]` also scales Wilds HP (never card HP).

**Find**
```js
  function wildsBaseStats(card) {
    if (card.name === "Crownmorrow") return { hp: 110, power: 64, defense: 62, speed: 77 };  // r257: strong, not unbeatable
    const roll = n => (card.id * n % 37) / 36;
    const bias = familyBias[card.family] || { power: 0, defense: 0, speed: 0 };
    const bulk = Math.round((Math.min(card.hp, 233) - 82) / 151 * 20);
    if (card.story) {
      const lift = card.guardian ? 12 : 5;
      return {
        hp: card.hp,
        power: 54 + Math.round(roll(29) * 36) + bias.power + lift,
        defense: 54 + Math.round(roll(41) * 36) + bias.defense + Math.round(bulk / 2) + lift,
        speed: 58 + Math.round(roll(53) * 36) + bias.speed - bulk + lift
      };
    }
    // r282: gods sit a little above Crownmorrow (110/64/62/77) before their HP softens past the knee.
    if (card.god) return {
      hp: 118 + Math.round(roll(19) * 12),
      power: 66 + Math.round(roll(29) * 10) + bias.power,
      defense: 64 + Math.round(roll(41) * 10) + bias.defense + Math.round(bulk / 4),
      speed: 70 + Math.round(roll(53) * 12) + bias.speed - Math.round(bulk / 3)
    };
    // Mightier-looking creatures hit harder and take hits better; dainty ones stay quick. Ancients carry their own might.
    const lift = (creatureMight[card.id - 1] || card.might || 2) - 1;
    const out = {
      hp: card.hp,
      power: 46 + Math.round(roll(29) * 34) + bias.power + lift * 6,
      defense: 46 + Math.round(roll(41) * 34) + bias.defense + Math.round(bulk / 2) + lift * 5,
      speed: 55 + Math.round(roll(53) * 40) + bias.speed - bulk + lift * 2
    };
    if (card.wave) waveLift341(card, out);
    return out;
  }
```

**Replace with**
```js
  // Tier bands: [floor, ceiling, slope]. A base-stat total outside its band is pulled back toward it: only "slope" of the
  // excess is kept (0 = hard clamp). Power, Defense and Speed are scaled together; HP is never touched.
  const BASE_FIT = Object.freeze({
    C: [300, 372, .2], U: [360, 430, .3], R: [420, 9999, .15],
    A2: [400, 440, .15], A3: [425, 465, .15], A4: [470, 505, .15]
  });
  const baseTier = card => card.story ? (card.guardian ? "G" : "S") : card.god ? "D" : card.ancient ? "A" : card.wave ? card.tier :
    rareCreatures.has(card.id) ? "R" : uncommonCreatures.has(card.id) ? "U" : "C";
  function fitBase(st, band) {
    if (!band) return st;
    const total = st.hp + st.power + st.defense + st.speed, [lo, hi, slope] = band;
    const want = total < lo ? lo - (lo - total) * slope : total > hi ? hi + (total - hi) * slope : total;
    if (Math.abs(want - total) < 1) return st;
    const k = (want - st.hp) / (total - st.hp);
    st.power = Math.round(st.power * k); st.defense = Math.round(st.defense * k); st.speed = Math.round(st.speed * k);
    return st;
  }
  // Per-creature multipliers on Power, Defense and Speed, applied after the band fit. A number is that multiplier;
  // [multiplier, hpMultiplier] also scales Wilds HP (never card HP).
  const STAT_ADJUST = Object.freeze({
    // Story (placed in a fixed order)
    Fenwraith: [1.125, 1.102], Pearlward: [1.12, 1.017], Dolmaroth: .984, Tempestrum: .984, Surgemare: 1.048,
    Beaconclaw: 1.039, Forgemaw: [.881, .961], Terravast: .88, Conchorus: 1.02, Augurion: 1.047, Dandeleon: 1.078,
    Ashgeist: 1.019, Origash: .942, Scorchswift: .912, Scythyst: 1.02, Somnelle: .902, Tallowyn: .985, Pebblewell: .992,
    // Rares (placed in a fixed order)
    Starshroud: 1.117, Solclipse: [.904, .996], Frightkite: .917, Riftstomp: 1.079, Marltusk: [1.119, 1.076],
    Elderbough: [1.118, 1.093], Murkmonarch: [1.12, 1.015], Coalhowl: .938, Glazefin: [1, .995], Starswell: .979,
    Umbrake: 1.005, Cloverjaw: [1.035, 1.005], Cyclonix: 1.079, Dawnbraise: [1.116, 1.077], Mawvine: [.994, .995],
    Flintfang: .979, Shadehorn: .953, Duskmantle: 1.006, Faultback: .93, Pyrelope: .979, Thunderail: [1, 1.005],
    Nimbull: 1.044, Hexfolio: 1.091, Spiraken: 1.039, Fluefoot: 1.066, Corallisk: [1, 1.031], Talusram: [1.041, .982],
    Staticrest: 1.036, Geodehog: [1.046, 1.008], Vineruff: 1.017, Brimhorn: [.882, .969], Abyssail: .883, Shoalhare: .985,
    Magmabuck: .901, Eclipseel: .969,
    Hailhart: 1.007,
    Orchveil: [.984, .983],
    // Uncommons (placed in a fixed order)
    Cairnarch: [1.03, 1.005], Floetusk: 1.016, Spireback: .994, Kilnmaw: .967, Striatum: 1.016,
    Masquerift: [1, .994], Hourwraith: 1.006, Clinkertusk: .96, Kilnback: .995, Pyrelith: [1.134, 1.131],
    Furnaceowl: [1.197, 1.191], Hushbriar: 1.055, Skiffsaw: [1.153, 1.149], Flintfrond: 1.018, Craghelm: 1.006,
    Orchardusk: .994, Snaploom: .994, Cryptquill: .971, Veilume: .93, Slagborer: .982, Cokebeetle: [1.119, 1.035],
    Surfstoat: 1.008, Granitortoise: [.88, .95], Zephloop: [1.125, 1.105], Geodeye: .984, Vespercoil: .994,
    Ventrawl: 1.006, Spinferno: [1.119, 1.025], Ashgnash: 1.006, Scaldart: 1.019, Inkognito: 1.023, Lichenback: 1.077,
    Bonsage: 1.027, Atollusk: .928, Siltwhale: [.874, .876], Sleetbeak: .983, Jetfeather: [.956, 1.036],
    Starwhorl: [1.02, .966], Barkrook: 1.016, Smolderjay: .978, Squallskip: .994, Penumbra: .994, Tuftremor: [1, 1.007],
    Tornadillo: .957, Leafwing: .993, Whiffwren: 1.006, Saltmuzzle: 1.019,
    Nightfawn: .98, Zephyrfoil: .994,
    Bellowblaze: [.888, .987], Amphorage: [.943, .987], Gyreling: [.97, 1.007], Gustspire: .982,
    Bloomhang: [.953, .969], Jellicone: [.976, .985], Parafinch: .955,
    // Commons (placed in a fixed order)
    Basaltbill: [1, .993], Kindlisk: [1.088, 1.022],
    Noctilace: [1.016, .965], Ammonara: .994, Sparkhog: .994, Reedrift: .994, Jestercoal: [1.009, 1.041],
    Flintmole: [1.018, .955], Gramoghost: [.992, 1.014], Altostrider: [1.017, .965],
    Hushdraft: [1.12, 1.053], Scoriaveil: 1.012, Kettlerage: .994, Sootmutt: 1.015, Lanternkit: 1.006,
    Hushowl: [.98, .993], Kelpurchin: .983, Gloambell: [.992, 1.025], Copperflit: [1.028, .96], Rootmuzzle: 1.007,
    Reefruff: [1, 1.007], Orbitail: 1.007, Aerocorn: .931, Jadewind: 1.023, Fanstride: 1.02, Pufferno: .945,
    Shellmanta: [1, .992], Tanglekit: .981, Firemantle: 1.019, Reedle: 1.006, Stratalon: 1.006, Brambleap: [1.009, 1.015],
    Windmantle: [1.022, .971], Sinderet: [.993, 1.034], Driftwing: [1.037, .96], Wickmoth: 1.006, Pickpouch: .947,
    Briaroll: .916, Napir: 1.081, Thornbill: [1.111, 1.009], Whirlpoolfin: 1.009, Stitchkin: [1.133, 1.128],
    Ghostorchid: 1.006, Squallop: 1.009, Murkfin: .923, Subble: [.932, .986], Dreamleech: 1.017, Hatchash: .921,
    Lilyspill: [.993, 1.008], Bloomulus: [.994, .961], Loftuft: .917, Drizzlick: .946, Cubreef: .932, Currenteel: .919,
    Foldette: 1.015, Selenodule: [1.08, .974], Sporefin: 1.01, Peppercussion: [1.196, 1.202], Fulgar: [1.038, .959],
    Pebblepot: [.953, 1.007], Flickerfoal: [1, .992], Shalebud: .994, Brinekit: [.993, 1.034], Sandstoat: [1.037, .968],
    Flaripple: .994, Ripplewisp: [1, 1.008], Muddiver: [.897, .993], Plimble: .939, Craglobster: [.883, .994],
    Puddlewink: 1.086, Calcira: [1, 1.008], Kilncrab: 1.037, Gloamgill: .968, Tessavine: [.992, 1.027],
    Budflare: [1.017, .95], Velnacre: .994, Gritkip: .993, Pumicel: [1, 1.009], Burrowbloom: .98, Figgle: .99,
    Lagoonling: 1.022, Pearlot: [.993, 1.018], Puffskip: [1.008, .966], Dewsnoot: .994, Glassgill: [1, 1.009],
    Coalcoot: 1.007, Ashweasel: 1.007, Glowtail: [1, 1.028], Mosskip: [1.024, .956], Dimmouse: .98,
    Puffkite: [1.01, .964], Bramblewhisk: 1.009, Whirligull: [1.009, .993], Podpilot: 1.007, Brookbloom: .994,
    Veilwyrm: 1.006, Kindleslug: [.971, 1.038], Rainclam: [1.024, .965], Capyfrond: 1.009, Siroccairn: 1.008,
    Twirlit: 1.019, Cairncat: 1.033, Mulchmole: 1.036, Dustrill: 1.075, Twilightoad: 1.095, Spriggle: .939,
    Sailshrew: .961, Minnowisp: 1.046, Wickspore: 1.049, Windweft: .955, Cloudkit: 1.006, Cumulark: .973,
    Torchskate: 1.029, Pollenpuff: .892, Acornotter: .974, Thimblefern: .901,
    Graveling: [.993, .993], Flarefrill: [.968, 1.019], Lavalope: [.932, .942],
    Geodimp: [1.007, 1.024], Lunarkettle: .976,
    Scarpwing: [1.075, 1.013],
    // Ancients (placed in a fixed order)
    Eurythrax: 1.048, Mangroth: [1, 1.006], Dolmourn: [1.048, 1.007], Pelagorn: 1.052, Odonyx: .98, Osseodon: .954,
    Brinofex: .946, Gnathrok: 1.005, Bathyrex: [.904, .993], Paleorch: 1.027, Solraptor: 1.023, Nyctovar: 1.015,
    Verdontus: [.884, .968], Aeralith: 1.005, Trilorb: 1.023, Volaskink: 1.034, Ammoray: [.88, .893],
    // Gods (placed in a fixed order)
    Thalassos: 1.026, Dryanthos: [1, 1.004], Erebos: [1, 1.004], Solenthos: .971,
  });
  function applyAdjust(card, st) {
    const adj = STAT_ADJUST[card.name];
    if (!adj) return st;
    const [k, hpK] = Array.isArray(adj) ? adj : [adj, 1];
    st.power = Math.round(st.power * k); st.defense = Math.round(st.defense * k); st.speed = Math.round(st.speed * k);
    if (hpK !== 1) st.hp = Math.round(st.hp * hpK);
    return st;
  }

  function wildsBaseStats(card) {
    if (card.name === "Crownmorrow") return { hp: 208, power: 124, defense: 118, speed: 128 };
    const roll = n => (card.id * n % 37) / 36;
    const bias = familyBias[card.family] || { power: 0, defense: 0, speed: 0 };
    const bulk = Math.round((Math.min(card.hp, 233) - 82) / 151 * 20);
    if (card.story) {
      const lift = card.guardian ? 30 : 5;
      return applyAdjust(card, {
        hp: card.hp,
        power: 54 + Math.round(roll(29) * 36) + bias.power + lift,
        defense: 54 + Math.round(roll(41) * 36) + bias.defense + Math.round(bulk / 2) + lift,
        speed: 58 + Math.round(roll(53) * 36) + bias.speed - bulk + lift
      });
    }
    // Gods are the top of the roster: above Crownmorrow, and their Wilds HP follows their card HP.
    if (card.god) return applyAdjust(card, {
      hp: card.hp + 40,
      power: 122 + Math.round(roll(29) * 12) + bias.power,
      defense: 116 + Math.round(roll(41) * 12) + bias.defense + Math.round(bulk / 4),
      speed: 120 + Math.round(roll(53) * 12) + bias.speed - Math.round(bulk / 3)
    });
    // Mightier-looking creatures hit harder and take hits better; dainty ones stay quick. Ancients carry their own might.
    const lift = (creatureMight[card.id - 1] || card.might || 2) - 1;
    const out = {
      hp: card.hp,
      power: 46 + Math.round(roll(29) * 34) + bias.power + lift * 6,
      defense: 46 + Math.round(roll(41) * 34) + bias.defense + Math.round(bulk / 2) + lift * 5,
      speed: 55 + Math.round(roll(53) * 40) + bias.speed - bulk + lift * 2
    };
    if (card.wave) waveLift341(card, out);
    const tier = baseTier(card);
    if (tier === "A") {
      out.power += 34; out.defense += 34; out.speed += 20;
      return applyAdjust(card, fitBase(out, BASE_FIT["A" + Math.min(4, Math.max(2, card.might))]));
    }
    return applyAdjust(card, fitBase(out, BASE_FIT[tier]));
  }
```

## Edit 5. Crownmorrow shrine boss (about lines 73081-73083, in `<script id="wilds-quest">`)

**Find**
```js
    // r257: the card itself is no longer overwhelming, so the shrine battle gets a boss boost (battle only).
    foe.maxHp = foe.hp = Math.round(foe.maxHp * 2);
    foe.stats = { ...foe.stats, maxHp: foe.maxHp, power: Math.round(foe.stats.power * 1.25), defense: Math.round(foe.stats.defense * 1.25) };
```

**Replace with**
```js
    // Crownmorrow's card is strong (base total 578), so the shrine boss is scaled down to keep the fight at today's strength (battle only).
    foe.maxHp = foe.hp = Math.round(foe.maxHp * 1.6);
    foe.stats = { ...foe.stats, maxHp: foe.maxHp, power: Math.round(foe.stats.power * .93), defense: Math.round(foe.stats.defense * .94), speed: Math.round(foe.stats.speed * .78) };
```

## Verify

Save the script below as `verify_rebalance.js` outside the repo and run `node verify_rebalance.js index.html`. It runs the game's own script in a stub window and checks the hierarchy. Run it after all seven edits, including the two Battle balance edits at the end of this spec. It must print **ALL CHECKS PASSED** (23 of 23). Do not change the script to make it pass.

```js
// Usage: node verify_rebalance.js path/to/index.html
// Runs the game's own <script id="wildbound"> in a stub window and checks the target hierarchy. Exit code 1 if anything fails.
const fs = require("fs"), vm = require("vm");
const html = fs.readFileSync(process.argv[2] || "index.html", "utf8");
const a = html.indexOf('<script id="wildbound">') + '<script id="wildbound">'.length, b = html.indexOf("<\/script>", a);
const tail = "\n;(function(){const W=window.Wildbound;window.__TM=W.typeMultiplier;window.__LM=W.wildsLevelMoves;window.__OUT=W.roster.map(c=>{const bs=W.wildsBaseStats(c);" +
  "return {id:c.id,name:c.name,cardHp:c.hp,might:W.mightOf(c.id),tier:c.story?(c.guardian?'G':'S'):c.god?'D':c.ancient?'A':c.id===151?'K':" +
  "c.wave?c.tier:(W.prints.find(p=>p.creatureId===c.id&&['C','U','R'].includes(p.tier))||{}).tier,hp:bs.hp,total:bs.hp+bs.power+bs.defense+bs.speed};});})();\n})();";
const src = html.slice(a, b).replace(/\}\)\(\);\s*$/, tail);
const noop = () => {};
const win = { __wavePreview: true, __cstWaveOpen: () => true, addEventListener: noop, setTimeout, location: { search: "" } };
win.window = win; win.document = new Proxy({}, { get: () => () => ({ style: {}, classList: { add: noop }, appendChild: noop, addEventListener: noop }) });
vm.createContext(win); vm.runInContext(src, win);
const d = win.__OUT;
// Battle balance: the full type chart after the edits (attacker -> defender; 1 when not listed), and the changed level moves.
const CHART = { Grove: { Tide: 2, Stone: 1.5, Ember: 0.5, Gale: 0.5 }, Ember: { Grove: 2, Dusk: 1.5, Tide: 0.5, Stone: 0.5 },
  Tide: { Ember: 2, Stone: 1.5, Grove: 0.5, Gale: 0.5 }, Stone: { Ember: 1.5, Gale: 2, Grove: 0.5, Tide: 0.5 },
  Gale: { Grove: 1.5, Tide: 2, Stone: 0.5, Dusk: 0.5 }, Dusk: { Stone: 1.5, Gale: 1.5, Grove: 0.5, Ember: 0.5 } };
const FAMS = Object.keys(CHART);
const chartOk = FAMS.every(x => FAMS.every(y => win.__TM(x, y) === (CHART[x][y] || 1)));
const lvMove = (fam, name) => (win.__LM[fam] || []).find(m => m[1] === name) || [];
const movesOk = lvMove("Gale", "Sky Dive")[2] === 90 && lvMove("Gale", "Tempest Fury")[3] === 95 && lvMove("Tide", "Leviathan Surge")[2] === 125;
const q = (a, p) => { a = [...a].sort((x, y) => x - y); const i = (a.length - 1) * p, f = Math.floor(i), c = Math.ceil(i); return a[f] + (a[c] - a[f]) * (i - f); };
const of = t => d.filter(c => c.tier === t), tot = t => of(t).map(c => c.total);
const med = t => q(tot(t), .5), mx = t => Math.max(...tot(t)), mn = t => Math.min(...tot(t));
const crown = d.find(c => c.tier === "K"), nonGod = d.filter(c => c.tier !== "D");
const nonGodExceptCrown = d.filter(c => c.tier !== "D" && c.tier !== "K");
console.log("tier  n   min  median  max");
for (const t of ["C", "U", "R", "S", "G", "A", "K", "D"]) console.log(t.padEnd(4), String(of(t).length).padStart(3), String(mn(t)).padStart(4), String(med(t)).padStart(7), String(mx(t)).padStart(5));
const rareSorted = of("R").sort((x, y) => y.total - x.total).slice(0, 3).map(c => c.name).sort().join();
// Final Common order, best first: Wilds total, then HP, then id.
const COMMON_ORDER = [
  "Riftwhistle", "Knucknoll", "Sandkeep", "Basaltbill", "Kindlisk", "Noctilace", "Ammonara", "Sparkhog", "Reedrift",
  "Jestercoal", "Flintmole", "Gramoghost", "Altostrider", "Kestrelace", "Hushdraft", "Scoriaveil", "Kettlerage",
  "Sootmutt", "Flarefrill", "Lanternkit", "Slatebat", "Skyllama", "Hushowl", "Geodimp", "Blazesnout", "Kelpurchin",
  "Gloambell", "Copperflit", "Rootmuzzle", "Reefruff", "Orbitail", "Aerocorn", "Jadewind", "Fanstride", "Pufferno",
  "Shellmanta", "Tanglekit", "Firemantle", "Reedle", "Stratalon", "Lunarkettle", "Brambleap", "Windmantle",
  "Crepusca", "Sinderet", "Driftwing", "Wickmoth", "Pickpouch", "Gemgob", "Briaroll", "Napir", "Thornbill",
  "Whirlpoolfin", "Stitchkin", "Ghostorchid", "Squallop", "Murkfin", "Subble", "Dreamleech", "Scarpwing", "Hatchash",
  "Lilyspill", "Bloomulus", "Loftuft", "Graveling", "Drizzlick", "Cubreef", "Currenteel", "Foldette", "Selenodule",
  "Lavalope", "Sporefin", "Peppercussion", "Fulgar", "Pebblepot", "Flickerfoal", "Shalebud", "Brinekit", "Sandstoat",
  "Flaripple", "Ripplewisp", "Muddiver", "Skimcurl", "Plimble", "Craglobster", "Vaporspool", "Puddlewink",
  "Trillrush", "Sailshear", "Calcira", "Kilncrab", "Petalbeak", "Gloamgill", "Tessavine", "Budflare", "Velnacre",
  "Gritkip", "Pumicel", "Burrowbloom", "Figgle", "Gulpip", "Shalepup", "Lagoonling", "Nocturnewt", "Pearlot",
  "Puffskip", "Tideweft", "Dewsnoot", "Stonereef", "Rillrake", "Glassgill", "Glideroo", "Coalcoot", "Ashweasel",
  "Glowtail", "Mosskip", "Dimmouse", "Puffkite", "Bramblewhisk", "Whirligull", "Podpilot", "Brookbloom", "Veilwyrm",
  "Kindleslug", "Rainclam", "Capyfrond", "Siroccairn", "Twirlit", "Cairncat", "Mulchmole", "Dustrill", "Twilightoad",
  "Spriggle", "Sailshrew", "Minnowisp", "Wickspore", "Windweft", "Cloudkit", "Cumulark", "Torchskate", "Pollenpuff",
  "Acornotter", "Mistmure", "Thimblefern",
];
const commonNow = of("C").sort((x, y) => y.total - x.total || y.hp - x.hp || x.id - y.id).map(c => c.name);
// Final Uncommon order, best first: Wilds total, then HP, then id.
const UNCOMMON_ORDER = [
  "Cairnarch", "Floetusk", "Mossbridge", "Spireback", "Kilnmaw", "Striatum", "Masquerift", "Hourwraith",
  "Clinkertusk", "Cragloom", "Kilnback", "Pyrelith", "Furnaceowl", "Hushbriar", "Skiffsaw", "Hiveknuckle",
  "Flintfrond", "Craghelm", "Orchardusk", "Snaploom", "Cryptquill", "Veilume", "Slagborer", "Cokebeetle", "Surfstoat",
  "Granitortoise", "Waxlynx", "Ravineback", "Zephloop", "Geodeye", "Vespercoil", "Ventrawl", "Spinferno",
  "Fernantler", "Ashgnash", "Scaldart", "Inkognito", "Lichenback", "Bonsage", "Atollusk", "Siltwhale", "Sleetbeak",
  "Jetfeather", "Starwhorl", "Barkrook", "Bellowblaze", "Smolderjay", "Amphorage", "Gyreling", "Squallskip",
  "Gustspire", "Penumbra", "Parafinch", "Mesaquill", "Bloomhang", "Opalump", "Tuftremor", "Jellicone", "Tornadillo",
  "Leafwing", "Charfox", "Inkwaltz", "Treelog", "Whiffwren", "Saltmuzzle", "Nightfawn", "Zephyrfoil",
];
const uncommonNow = of("U").sort((x, y) => y.total - x.total || y.hp - x.hp || x.id - y.id).map(c => c.name);
// Final Rare order, best first: Wilds total, then HP, then id.
const RARE_ORDER = [
  "Starshroud", "Solclipse", "Frightkite", "Riftstomp", "Marltusk", "Elderbough", "Murkmonarch", "Coalhowl",
  "Glazefin", "Starswell", "Umbrake", "Cloverjaw", "Cyclonix", "Dawnbraise", "Mawvine", "Flintfang", "Shadehorn",
  "Duskmantle", "Faultback", "Pyrelope", "Thunderail", "Nimbull", "Hexfolio", "Haloshiver", "Spiraken", "Roskarn",
  "Orchveil", "Fluefoot", "Corallisk", "Talusram", "Hailhart", "Staticrest", "Geodehog", "Vineruff", "Brimhorn",
  "Abyssail", "Shoalhare", "Magmabuck", "Eclipseel",
];
const rareNow = of("R").sort((x, y) => y.total - x.total || y.hp - x.hp || x.id - y.id).map(c => c.name);
// Final Story order, best first: Wilds total, then HP, then id.
const STORY_ORDER = [
  "Fenwraith", "Pearlward", "Dolmaroth", "Tempestrum", "Briarbore", "Surgemare", "Beaconclaw", "Forgemaw",
  "Terravast", "Conchorus", "Augurion", "Dandeleon", "Ashgeist", "Origash", "Crescendrake", "Scorchswift", "Razorfan",
  "Ambryx", "Spindrel", "Scythyst", "Somnelle", "Tallowyn", "Pebblewell", "Thistleroll",
];
const storyNow = of("S").sort((x, y) => y.total - x.total || y.hp - x.hp || x.id - y.id).map(c => c.name);
// Final Ancient order, best first: Wilds total, then HP, then id.
const ANCIENT_ORDER = [
  "Eurythrax", "Mangroth", "Dolmourn", "Pelagorn", "Odonyx", "Osseodon", "Brinofex", "Vesperyx", "Gnathrok",
  "Bathyrex", "Paleorch", "Solraptor", "Nyctovar", "Verdontus", "Aeralith", "Trilorb", "Volaskink", "Glyptarra",
  "Ammoray",
];
const ancientNow = of("A").sort((x, y) => y.total - x.total || y.hp - x.hp || x.id - y.id).map(c => c.name);
// Final God order, best first: Wilds total, then HP, then id.
const GOD_ORDER = [
  "Petranos", "Thalassos", "Dryanthos", "Erebos", "Solenthos", "Anemos",
];
const godNow = of("D").sort((x, y) => y.total - x.total || y.hp - x.hp || x.id - y.id).map(c => c.name);
// Type-balance tier moves: Bellowblaze, Gyreling, Amphorage and Gustspire are Uncommon; Hailhart is Rare; Graveling, Gemgob, Flarefrill and Lavalope are Common; Bloomhang, Jellicone and Parafinch are Uncommon; Geodimp, Blazesnout, Lunarkettle and Scarpwing are Common; Orchveil is Rare.
const TIER_MOVES = { Bellowblaze: "U", Gyreling: "U", Amphorage: "U", Gustspire: "U", Hailhart: "R", Graveling: "C", Gemgob: "C", Flarefrill: "C", Lavalope: "C", Bloomhang: "U", Jellicone: "U", Parafinch: "U", Geodimp: "C", Blazesnout: "C", Lunarkettle: "C", Orchveil: "R", Scarpwing: "C" };
const checks = [
  ["Commons all below Uncommon median", mx("C") < med("U")],
  ["Uncommons all below Rare median", mx("U") < med("R")],
  ["Uncommons all at/above Common median", mn("U") >= med("C")],
  ["Rares all above Uncommon 75th percentile", mn("R") >= q(tot("U"), .75)],
  ["Top 3 Rares are the Elites (Starshroud, Solclipse, Frightkite)", rareSorted === "Frightkite,Solclipse,Starshroud"],
  ["Guardians clearly above Rare median (+25)", mn("G") >= med("R") + 25],
  ["Formidable ancients (might 4) at/above the lowest Rare", of("A").filter(c => c.might >= 4).every(c => c.total >= mn("R"))],
  ["Calm ancients (might 1-2) between Uncommon median and Rare median+10", of("A").filter(c => c.might <= 2).every(c => c.total >= med("U") && c.total <= med("R") + 10)],
  ["Mid ancients (might 3) between Uncommon median and Rare 75th pct", of("A").filter(c => c.might === 3).every(c => c.total >= med("U") && c.total <= q(tot("R"), .75))],
  ["Guardians and ancients below Crownmorrow", mx("G") < crown.total && mx("A") < crown.total],
  ["Crownmorrow above every non-god", crown.total > Math.max(...nonGodExceptCrown.map(c => c.total))],
  ["Every god above Crownmorrow", of("D").every(c => c.total > crown.total)],
  ["God Wilds HP above every non-god and at least their card HP", of("D").every(c => c.hp > Math.max(...nonGod.map(x => x.hp)) && c.hp >= c.cardHp)],
  ["Story (non-guardian) all below guardians", mx("S") < mn("G")],
  ["Commons are in the final order (all " + COMMON_ORDER.length + ")", commonNow.length === COMMON_ORDER.length && commonNow.every((n, i) => n === COMMON_ORDER[i])],
  ["Uncommons are in the final order (all " + UNCOMMON_ORDER.length + ")", uncommonNow.length === UNCOMMON_ORDER.length && uncommonNow.every((n, i) => n === UNCOMMON_ORDER[i])],
  ["Rares are in the final order (all " + RARE_ORDER.length + ")", rareNow.length === RARE_ORDER.length && rareNow.every((n, i) => n === RARE_ORDER[i])],
  ["Story creatures are in the final order (all " + STORY_ORDER.length + ")", storyNow.length === STORY_ORDER.length && storyNow.every((n, i) => n === STORY_ORDER[i])],
  ["Ancients are in the final order (all " + ANCIENT_ORDER.length + ")", ancientNow.length === ANCIENT_ORDER.length && ancientNow.every((n, i) => n === ANCIENT_ORDER[i])],
  ["Gods are in the final order (all " + GOD_ORDER.length + ")", godNow.length === GOD_ORDER.length && godNow.every((n, i) => n === GOD_ORDER[i])],
  ["Type-balance tier moves have their final tiers (17 creatures)", Object.keys(TIER_MOVES).every(n => (d.find(c => c.name === n) || {}).tier === TIER_MOVES[n])],
  ["Battle balance: type chart (Dusk hits Stone 1.5x, Gale 1.5x, Tide 1x; every other matchup unchanged)", chartOk],
  ["Battle balance: level moves (Sky Dive 90 power, Tempest Fury 95% accuracy, Leviathan Surge 125 power)", movesOk],
];
let bad = 0;
for (const [name, ok] of checks) { console.log((ok ? "PASS " : "FAIL ") + name); if (!ok) bad++; }
console.log(bad ? bad + " check(s) FAILED" : "ALL CHECKS PASSED");
process.exit(bad ? 1 : 0);
```

Expected tier summary (Wilds base totals):

| Tier | Count | Min | Median | Max |
|---|---|---|---|---|
| Common | 144 | 296 | 351 | 380 |
| Uncommon | 67 | 352 | 390 | 441 |
| Rare | 39 | 414 | 444 | 538 |
| Story | 24 | 337 | 360 | 406 |
| Story Guardian | 6 | 485 | 499.5 | 511 |
| Ancient | 19 | 406 | 462 | 501 |
| Crown | 1 | 578 | 578 | 578 |
| God | 6 | 624 | 639.5 | 653 |

## Before going live

1. Commit on the `claude/...` branch only, and report the branch name and the verify output to Russ. **Ask Russ before anything goes live; do not merge to main.**
2. Spot-check that the final master list below matches what the game computes (for example Eurythrax 501, Starshroud 538, Crownmorrow 578).
3. Check the new Rares' wrapper art. The Lumen Reach wrapper window shows the Super Rare art of one of its pack's Rares, and the Rares per pack have changed. If one has no Super Rare art yet, the existing art-not-ready handling should skip it; confirm all four packs render. Orchveil is a Lumen Reach creature that becomes a Rare in Briar Bloom, so check that Briar Bloom's wrapper still renders and that Orchveil has Super Rare art or is skipped.
4. Hailhart (an original creature, Uncommon to Rare) is not a Lumen Reach creature, so no pack wrapper window shows it and it needs no wrapper art. Original print numbers do not change with rarity; only the tier on the print and the booster slot pools change (see the pool counts below).

| Lumen Reach pack | Common / Uncommon / Rare creatures | Rares |
|---|---|---|
| Briar Bloom | 15 / 7 / 3 | Mawvine, Orchveil, Marltusk |
| Cinder Crest | 12 / 9 / 4 | Riftstomp, Solclipse, Coalhowl, Fluefoot |
| Dusk Choir | 13 / 7 / 5 | Hexfolio, Starshroud, Frightkite, Pyrelope, Umbrake |
| Tidal Veil | 12 / 10 / 3 | Starswell, Spiraken, Glazefin |

5. The Battle balance edits (Edits 6 and 7, at the end) change the shared type chart, so they also apply to card battles, the type chart page and the battle AI. Dusk now hits Gale 1.5x instead of 2x and Tide 1x instead of 1.5x, and newly hits Stone 1.5x. Check that the type chart page and the effectiveness messages read correctly.

Original booster slot pools (ids 1-150): Common 92, Uncommon 34, Rare 24. A creature's level-up Uncommon and Rare moves follow its tier.

## Final master list (all 306 creatures)

Ranked by Wilds base total (ties by HP, then id). HP is Wilds HP; Power, Defense, Speed and Total are the Wilds base stats the game must compute after the edits. Card HP does not change.

| Rank | # | Creature | Tier | Types | HP | Power | Defense | Speed | Total |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 187 | Petranos | God | Stone / Aurora | 270 | 133 | 136 | 114 | 653 |
| 2 | 183 | Thalassos | God | Tide / Aurora | 260 | 132 | 139 | 119 | 650 |
| 3 | 186 | Dryanthos | God | Grove / Aurora | 261 | 132 | 130 | 117 | 640 |
| 4 | 189 | Erebos | God | Dusk / Aurora | 256 | 130 | 124 | 129 | 639 |
| 5 | 182 | Solenthos | God | Ember / Aurora | 260 | 136 | 120 | 122 | 638 |
| 6 | 188 | Anemos | God | Gale / Aurora | 250 | 124 | 120 | 130 | 624 |
| 7 | 151 | Crownmorrow | Crown | Aurora | 208 | 124 | 118 | 128 | 578 |
| 8 | 233 | Starshroud | Rare | Dusk | 205 | 123 | 101 | 109 | 538 |
| 9 | 219 | Solclipse | Rare | Ember | 243 | 109 | 100 | 82 | 534 |
| 10 | 237 | Frightkite | Rare | Gale / Dusk | 243 | 103 | 101 | 83 | 530 |
| 11 | 217 | Riftstomp | Rare | Stone / Ember | 232 | 90 | 118 | 80 | 520 |
| 12 | 269 | Marltusk | Rare | Stone / Grove | 227 | 122 | 106 | 62 | 517 |
| 13 | 24 | Elderbough | Rare | Grove | 223 | 110 | 115 | 68 | 516 |
| 14 | 166 | Glazarch | Story Guardian | Ember | 186 | 98 | 121 | 106 | 511 |
| 15 | 181 | Coronath | Story Guardian | Dusk / Ember | 186 | 122 | 110 | 90 | 508 |
| 16 | 171 | Sphynox | Story Guardian | Stone / Dusk | 192 | 89 | 122 | 98 | 501 |
| 17 | 190 | Eurythrax | Ancient | Dusk / Tide | 146 | 143 | 122 | 90 | 501 |
| 18 | 150 | Murkmonarch | Rare | Dusk | 200 | 108 | 90 | 101 | 499 |
| 19 | 156 | Oakengale | Story Guardian | Grove / Gale | 184 | 94 | 131 | 89 | 498 |
| 20 | 301 | Mangroth | Ancient | Grove / Tide | 157 | 130 | 127 | 76 | 490 |
| 21 | 303 | Dolmourn | Ancient | Stone / Dusk | 153 | 125 | 145 | 66 | 489 |
| 22 | 161 | Lumiathan | Story Guardian | Tide / Dusk | 188 | 93 | 110 | 97 | 488 |
| 23 | 306 | Pelagorn | Ancient | Tide / Gale | 150 | 136 | 113 | 89 | 488 |
| 24 | 176 | Cirrobaleen | Story Guardian | Gale / Tide | 190 | 117 | 88 | 90 | 485 |
| 25 | 191 | Odonyx | Ancient | Grove / Gale | 132 | 121 | 127 | 94 | 474 |
| 26 | 184 | Osseodon | Ancient | Stone / Ember | 150 | 105 | 136 | 81 | 472 |
| 27 | 298 | Brinofex | Ancient | Ember / Tide | 148 | 121 | 97 | 105 | 471 |
| 28 | 258 | Coalhowl | Rare | Ember / Dusk | 210 | 88 | 98 | 74 | 470 |
| 29 | 300 | Vesperyx | Ancient | Ember / Dusk | 142 | 113 | 109 | 106 | 470 |
| 30 | 263 | Glazefin | Rare | Tide / Ember | 202 | 83 | 98 | 86 | 469 |
| 31 | 244 | Starswell | Rare | Tide | 215 | 85 | 95 | 71 | 466 |
| 32 | 264 | Umbrake | Rare | Dusk / Stone | 200 | 109 | 91 | 65 | 465 |
| 33 | 5 | Cloverjaw | Rare | Grove | 198 | 106 | 105 | 55 | 464 |
| 34 | 185 | Gnathrok | Ancient | Tide / Stone | 144 | 116 | 120 | 84 | 464 |
| 35 | 118 | Cyclonix | Rare | Gale | 202 | 92 | 104 | 65 | 463 |
| 36 | 305 | Bathyrex | Ancient | Dusk / Tide | 143 | 96 | 118 | 105 | 462 |
| 37 | 50 | Dawnbraise | Rare | Ember | 195 | 92 | 87 | 87 | 461 |
| 38 | 198 | Mawvine | Rare | Grove | 200 | 81 | 98 | 79 | 458 |
| 39 | 297 | Paleorch | Ancient | Dusk / Grove | 128 | 128 | 98 | 100 | 454 |
| 40 | 47 | Flintfang | Rare | Ember | 214 | 107 | 71 | 61 | 453 |
| 41 | 147 | Shadehorn | Rare | Dusk / Stone | 202 | 80 | 98 | 72 | 452 |
| 42 | 131 | Duskmantle | Rare | Dusk / Gale | 190 | 101 | 77 | 82 | 450 |
| 43 | 94 | Faultback | Rare | Stone | 213 | 91 | 86 | 59 | 449 |
| 44 | 304 | Solraptor | Ancient | Ember / Gale | 112 | 114 | 120 | 99 | 445 |
| 45 | 260 | Pyrelope | Rare | Ember / Grove | 197 | 105 | 71 | 71 | 444 |
| 46 | 123 | Thunderail | Rare | Gale / Ember | 214 | 82 | 81 | 66 | 443 |
| 47 | 114 | Nimbull | Rare | Gale | 199 | 84 | 85 | 75 | 443 |
| 48 | 230 | Hexfolio | Rare | Dusk | 157 | 89 | 106 | 91 | 443 |
| 49 | 116 | Haloshiver | Rare | Gale | 186 | 100 | 88 | 68 | 442 |
| 50 | 254 | Spiraken | Rare | Tide / Stone | 176 | 78 | 96 | 92 | 442 |
| 51 | 220 | Cairnarch | Uncommon | Stone | 193 | 89 | 112 | 47 | 441 |
| 52 | 245 | Floetusk | Uncommon | Stone | 189 | 72 | 99 | 79 | 439 |
| 53 | 207 | Mossbridge | Uncommon | Stone / Grove | 204 | 81 | 95 | 58 | 438 |
| 54 | 284 | Spireback | Uncommon | Stone | 181 | 86 | 100 | 70 | 437 |
| 55 | 302 | Nyctovar | Ancient | Gale / Dusk | 106 | 111 | 108 | 112 | 437 |
| 56 | 86 | Roskarn | Rare | Stone | 207 | 88 | 97 | 44 | 436 |
| 57 | 210 | Orchveil | Rare | Grove | 170 | 84 | 98 | 83 | 435 |
| 58 | 286 | Kilnmaw | Uncommon | Ember | 199 | 74 | 88 | 72 | 433 |
| 59 | 89 | Striatum | Uncommon | Stone | 174 | 96 | 103 | 60 | 433 |
| 60 | 294 | Fluefoot | Rare | Ember / Gale | 146 | 106 | 104 | 77 | 433 |
| 61 | 62 | Corallisk | Rare | Tide | 166 | 87 | 95 | 84 | 432 |
| 62 | 92 | Talusram | Rare | Stone | 166 | 75 | 117 | 74 | 432 |
| 63 | 238 | Masquerift | Uncommon | Dusk | 160 | 87 | 89 | 96 | 432 |
| 64 | 195 | Verdontus | Ancient | Grove / Ember | 149 | 112 | 98 | 72 | 431 |
| 65 | 228 | Hourwraith | Uncommon | Stone | 168 | 93 | 102 | 66 | 429 |
| 66 | 119 | Hailhart | Rare | Gale | 182 | 71 | 95 | 80 | 428 |
| 67 | 35 | Clinkertusk | Uncommon | Ember | 205 | 85 | 86 | 51 | 427 |
| 68 | 241 | Cragloom | Uncommon | Stone / Dusk | 186 | 104 | 86 | 51 | 427 |
| 69 | 121 | Staticrest | Rare | Gale / Ember | 169 | 102 | 74 | 82 | 427 |
| 70 | 214 | Kilnback | Uncommon | Ember | 172 | 104 | 71 | 79 | 426 |
| 71 | 299 | Aeralith | Ancient | Stone / Gale | 116 | 112 | 120 | 78 | 426 |
| 72 | 48 | Pyrelith | Uncommon | Ember / Stone | 155 | 102 | 70 | 98 | 425 |
| 73 | 91 | Geodehog | Rare | Stone / Dusk | 134 | 92 | 128 | 71 | 425 |
| 74 | 23 | Vineruff | Rare | Grove / Gale | 168 | 68 | 97 | 91 | 424 |
| 75 | 40 | Furnaceowl | Uncommon | Ember | 156 | 101 | 81 | 86 | 424 |
| 76 | 196 | Trilorb | Ancient | Stone / Dusk | 104 | 115 | 108 | 97 | 424 |
| 77 | 30 | Brimhorn | Rare | Ember | 188 | 86 | 69 | 80 | 423 |
| 78 | 75 | Abyssail | Rare | Tide / Dusk | 206 | 87 | 72 | 57 | 422 |
| 79 | 257 | Hushbriar | Uncommon | Dusk / Grove | 168 | 89 | 96 | 68 | 421 |
| 80 | 54 | Shoalhare | Rare | Tide | 184 | 76 | 99 | 60 | 419 |
| 81 | 43 | Magmabuck | Rare | Ember | 183 | 89 | 77 | 68 | 417 |
| 82 | 193 | Volaskink | Ancient | Ember / Gale | 92 | 109 | 115 | 101 | 417 |
| 83 | 137 | Eclipseel | Rare | Dusk / Tide | 181 | 80 | 91 | 62 | 414 |
| 84 | 243 | Skiffsaw | Uncommon | Tide | 162 | 95 | 89 | 68 | 414 |
| 85 | 197 | Hiveknuckle | Uncommon | Grove | 181 | 83 | 90 | 59 | 413 |
| 86 | 265 | Flintfrond | Uncommon | Grove / Ember | 144 | 90 | 98 | 78 | 410 |
| 87 | 292 | Craghelm | Uncommon | Stone | 158 | 98 | 98 | 55 | 409 |
| 88 | 25 | Orchardusk | Uncommon | Grove / Dusk | 156 | 79 | 93 | 80 | 408 |
| 89 | 277 | Snaploom | Uncommon | Grove | 153 | 67 | 105 | 83 | 408 |
| 90 | 192 | Glyptarra | Ancient | Grove / Stone | 112 | 103 | 121 | 72 | 408 |
| 91 | 143 | Cryptquill | Uncommon | Dusk | 171 | 71 | 79 | 86 | 407 |
| 92 | 178 | Fenwraith | Story | Dusk | 119 | 95 | 77 | 115 | 406 |
| 93 | 194 | Ammoray | Ancient | Tide / Gale | 109 | 84 | 115 | 98 | 406 |
| 94 | 256 | Veilume | Uncommon | Tide / Dusk | 160 | 82 | 87 | 76 | 405 |
| 95 | 157 | Pearlward | Story | Tide | 118 | 71 | 114 | 102 | 405 |
| 96 | 225 | Slagborer | Uncommon | Stone / Ember | 173 | 83 | 92 | 55 | 403 |
| 97 | 38 | Cokebeetle | Uncommon | Ember | 149 | 106 | 66 | 81 | 402 |
| 98 | 154 | Dolmaroth | Story | Grove / Stone | 150 | 84 | 94 | 73 | 401 |
| 99 | 173 | Tempestrum | Story | Gale / Ember | 140 | 78 | 84 | 95 | 397 |
| 100 | 61 | Surfstoat | Uncommon | Tide | 154 | 89 | 87 | 66 | 396 |
| 101 | 96 | Granitortoise | Uncommon | Stone | 190 | 71 | 84 | 49 | 394 |
| 102 | 39 | Waxlynx | Uncommon | Ember | 152 | 88 | 64 | 89 | 393 |
| 103 | 99 | Ravineback | Uncommon | Stone | 139 | 83 | 97 | 74 | 393 |
| 104 | 283 | Zephloop | Uncommon | Gale | 105 | 96 | 86 | 106 | 393 |
| 105 | 250 | Geodeye | Uncommon | Stone / Gale | 171 | 98 | 78 | 45 | 392 |
| 106 | 134 | Vespercoil | Uncommon | Dusk | 158 | 65 | 76 | 93 | 392 |
| 107 | 226 | Ventrawl | Uncommon | Ember / Tide | 151 | 78 | 75 | 88 | 392 |
| 108 | 218 | Spinferno | Uncommon | Ember | 122 | 109 | 82 | 78 | 391 |
| 109 | 22 | Fernantler | Uncommon | Grove | 160 | 73 | 87 | 70 | 390 |
| 110 | 266 | Ashgnash | Uncommon | Dusk / Ember | 152 | 87 | 90 | 61 | 390 |
| 111 | 271 | Scaldart | Uncommon | Tide / Ember | 164 | 81 | 82 | 62 | 389 |
| 112 | 234 | Inkognito | Uncommon | Dusk | 158 | 85 | 75 | 70 | 388 |
| 113 | 8 | Lichenback | Uncommon | Grove / Stone | 136 | 72 | 106 | 74 | 388 |
| 114 | 204 | Bonsage | Uncommon | Grove | 149 | 97 | 77 | 64 | 387 |
| 115 | 295 | Atollusk | Uncommon | Tide / Stone | 152 | 68 | 93 | 71 | 384 |
| 116 | 60 | Siltwhale | Uncommon | Tide | 177 | 59 | 77 | 70 | 383 |
| 117 | 67 | Sleetbeak | Uncommon | Tide / Gale | 144 | 77 | 72 | 89 | 382 |
| 118 | 153 | Briarbore | Story | Grove | 138 | 93 | 91 | 60 | 382 |
| 119 | 90 | Riftwhistle | Common | Stone | 154 | 71 | 87 | 68 | 380 |
| 120 | 117 | Jetfeather | Uncommon | Gale | 143 | 77 | 76 | 84 | 380 |
| 121 | 140 | Starwhorl | Uncommon | Dusk | 143 | 92 | 65 | 80 | 380 |
| 122 | 7 | Barkrook | Uncommon | Grove | 157 | 76 | 97 | 49 | 379 |
| 123 | 274 | Knucknoll | Common | Stone | 156 | 81 | 87 | 55 | 379 |
| 124 | 212 | Bellowblaze | Uncommon | Gale | 154 | 59 | 83 | 83 | 379 |
| 125 | 32 | Smolderjay | Uncommon | Ember / Gale | 154 | 69 | 70 | 84 | 377 |
| 126 | 248 | Amphorage | Uncommon | Tide | 151 | 74 | 91 | 60 | 376 |
| 127 | 253 | Sandkeep | Common | Stone | 162 | 72 | 85 | 56 | 375 |
| 128 | 107 | Gyreling | Uncommon | Gale | 146 | 83 | 74 | 72 | 375 |
| 129 | 110 | Squallskip | Uncommon | Gale | 140 | 64 | 86 | 85 | 375 |
| 130 | 55 | Gustspire | Uncommon | Tide | 135 | 63 | 95 | 82 | 375 |
| 131 | 159 | Surgemare | Story | Tide / Gale | 120 | 88 | 77 | 90 | 375 |
| 132 | 130 | Penumbra | Uncommon | Dusk | 155 | 94 | 61 | 64 | 374 |
| 133 | 79 | Basaltbill | Common | Stone | 152 | 89 | 88 | 45 | 374 |
| 134 | 278 | Kindlisk | Common | Ember | 137 | 106 | 60 | 71 | 374 |
| 135 | 268 | Noctilace | Common | Grove / Dusk | 136 | 56 | 98 | 84 | 374 |
| 136 | 97 | Ammonara | Common | Stone | 152 | 60 | 85 | 76 | 373 |
| 137 | 122 | Parafinch | Uncommon | Gale | 149 | 74 | 61 | 89 | 373 |
| 138 | 100 | Mesaquill | Uncommon | Stone / Gale | 147 | 75 | 101 | 50 | 373 |
| 139 | 45 | Sparkhog | Common | Ember | 142 | 76 | 83 | 72 | 373 |
| 140 | 293 | Reedrift | Common | Gale / Grove | 138 | 73 | 74 | 88 | 373 |
| 141 | 215 | Jestercoal | Common | Ember | 127 | 85 | 62 | 99 | 373 |
| 142 | 80 | Flintmole | Common | Stone | 126 | 87 | 95 | 65 | 373 |
| 143 | 201 | Bloomhang | Uncommon | Grove | 125 | 72 | 89 | 87 | 373 |
| 144 | 232 | Gramoghost | Common | Dusk | 140 | 96 | 63 | 73 | 372 |
| 145 | 125 | Altostrider | Common | Gale | 139 | 92 | 75 | 66 | 372 |
| 146 | 282 | Opalump | Uncommon | Stone | 139 | 62 | 88 | 83 | 372 |
| 147 | 113 | Kestrelace | Common | Gale | 135 | 75 | 63 | 99 | 372 |
| 148 | 158 | Beaconclaw | Story | Tide / Ember | 132 | 96 | 73 | 71 | 372 |
| 149 | 272 | Hushdraft | Common | Dusk / Gale | 119 | 77 | 77 | 99 | 372 |
| 150 | 88 | Scoriaveil | Common | Stone / Ember | 138 | 97 | 91 | 45 | 371 |
| 151 | 224 | Kettlerage | Common | Ember | 137 | 84 | 60 | 90 | 371 |
| 152 | 28 | Sootmutt | Common | Ember | 151 | 103 | 58 | 58 | 370 |
| 153 | 267 | Tuftremor | Uncommon | Gale / Stone | 136 | 64 | 85 | 85 | 370 |
| 154 | 249 | Jellicone | Uncommon | Tide | 134 | 63 | 93 | 80 | 370 |
| 155 | 216 | Flarefrill | Common | Ember | 159 | 76 | 67 | 67 | 369 |
| 156 | 112 | Tornadillo | Uncommon | Gale | 156 | 79 | 58 | 76 | 369 |
| 157 | 163 | Forgemaw | Story | Ember / Stone | 146 | 85 | 72 | 66 | 369 |
| 158 | 136 | Lanternkit | Common | Dusk / Grove | 121 | 79 | 77 | 92 | 369 |
| 159 | 168 | Terravast | Story | Stone / Grove | 160 | 77 | 72 | 59 | 368 |
| 160 | 83 | Slatebat | Common | Stone | 132 | 58 | 101 | 77 | 368 |
| 161 | 108 | Skyllama | Common | Gale | 129 | 73 | 74 | 92 | 368 |
| 162 | 133 | Hushowl | Common | Dusk | 149 | 72 | 71 | 75 | 367 |
| 163 | 13 | Leafwing | Uncommon | Grove | 147 | 65 | 82 | 73 | 367 |
| 164 | 270 | Geodimp | Common | Stone / Dusk | 130 | 83 | 78 | 76 | 367 |
| 165 | 41 | Blazesnout | Common | Ember | 139 | 73 | 70 | 84 | 366 |
| 166 | 53 | Kelpurchin | Common | Tide | 124 | 72 | 83 | 87 | 366 |
| 167 | 240 | Gloambell | Common | Dusk | 122 | 65 | 87 | 92 | 366 |
| 168 | 46 | Copperflit | Common | Ember | 121 | 66 | 85 | 94 | 366 |
| 169 | 3 | Rootmuzzle | Common | Grove | 154 | 70 | 81 | 59 | 364 |
| 170 | 290 | Reefruff | Common | Tide | 139 | 74 | 79 | 72 | 364 |
| 171 | 149 | Orbitail | Common | Dusk / Gale | 133 | 92 | 62 | 77 | 364 |
| 172 | 209 | Aerocorn | Common | Grove / Gale | 158 | 74 | 77 | 54 | 363 |
| 173 | 160 | Conchorus | Story | Tide | 142 | 78 | 80 | 63 | 363 |
| 174 | 235 | Jadewind | Common | Gale / Stone | 138 | 62 | 70 | 93 | 363 |
| 175 | 255 | Fanstride | Common | Gale / Tide | 123 | 86 | 75 | 79 | 363 |
| 176 | 223 | Pufferno | Common | Gale / Ember | 154 | 77 | 57 | 74 | 362 |
| 177 | 179 | Augurion | Story | Dusk / Gale | 124 | 80 | 76 | 82 | 362 |
| 178 | 71 | Shellmanta | Common | Tide / Gale | 122 | 77 | 82 | 81 | 362 |
| 179 | 174 | Dandeleon | Story | Gale / Grove | 104 | 77 | 94 | 87 | 362 |
| 180 | 18 | Tanglekit | Common | Grove | 134 | 55 | 94 | 78 | 361 |
| 181 | 44 | Firemantle | Common | Ember / Gale | 134 | 87 | 83 | 57 | 361 |
| 182 | 200 | Reedle | Common | Grove | 118 | 82 | 88 | 73 | 361 |
| 183 | 280 | Stratalon | Common | Stone | 145 | 82 | 86 | 47 | 360 |
| 184 | 146 | Lunarkettle | Common | Dusk | 138 | 77 | 83 | 62 | 360 |
| 185 | 36 | Charfox | Uncommon | Ember / Dusk | 133 | 70 | 81 | 76 | 360 |
| 186 | 285 | Brambleap | Common | Grove | 133 | 70 | 95 | 62 | 360 |
| 187 | 124 | Windmantle | Common | Gale / Dusk | 132 | 64 | 72 | 92 | 360 |
| 188 | 129 | Crepusca | Common | Dusk | 123 | 62 | 85 | 90 | 360 |
| 189 | 34 | Sinderet | Common | Ember | 121 | 84 | 72 | 83 | 360 |
| 190 | 104 | Driftwing | Common | Gale | 121 | 71 | 61 | 107 | 360 |
| 191 | 127 | Wickmoth | Common | Dusk / Ember | 107 | 77 | 77 | 99 | 360 |
| 192 | 296 | Inkwaltz | Uncommon | Dusk / Tide | 161 | 71 | 66 | 61 | 359 |
| 193 | 21 | Treelog | Uncommon | Grove | 153 | 75 | 79 | 52 | 359 |
| 194 | 239 | Pickpouch | Common | Dusk | 141 | 69 | 81 | 68 | 359 |
| 195 | 81 | Gemgob | Common | Stone | 140 | 79 | 98 | 42 | 359 |
| 196 | 202 | Briaroll | Common | Grove | 160 | 60 | 85 | 53 | 358 |
| 197 | 229 | Napir | Common | Dusk | 118 | 85 | 88 | 67 | 358 |
| 198 | 165 | Ashgeist | Story | Ember / Dusk | 110 | 83 | 89 | 76 | 358 |
| 199 | 11 | Thornbill | Common | Grove | 108 | 82 | 76 | 92 | 358 |
| 200 | 102 | Whiffwren | Uncommon | Gale | 134 | 93 | 59 | 71 | 357 |
| 201 | 64 | Whirlpoolfin | Common | Tide | 125 | 61 | 91 | 80 | 357 |
| 202 | 236 | Stitchkin | Common | Dusk | 106 | 102 | 76 | 73 | 357 |
| 203 | 58 | Saltmuzzle | Uncommon | Tide / Stone | 130 | 85 | 79 | 62 | 356 |
| 204 | 144 | Ghostorchid | Common | Dusk / Grove | 127 | 89 | 72 | 68 | 356 |
| 205 | 288 | Squallop | Common | Gale | 126 | 81 | 60 | 89 | 356 |
| 206 | 135 | Murkfin | Common | Dusk / Tide | 137 | 82 | 70 | 66 | 355 |
| 207 | 246 | Subble | Common | Tide | 137 | 79 | 76 | 63 | 355 |
| 208 | 145 | Dreamleech | Common | Dusk | 106 | 82 | 76 | 91 | 355 |
| 209 | 259 | Scarpwing | Common | Gale / Stone | 154 | 65 | 65 | 70 | 354 |
| 210 | 221 | Hatchash | Common | Ember / Stone | 142 | 66 | 76 | 70 | 354 |
| 211 | 208 | Lilyspill | Common | Grove / Tide | 125 | 57 | 82 | 90 | 354 |
| 212 | 205 | Bloomulus | Common | Gale | 124 | 78 | 60 | 92 | 354 |
| 213 | 279 | Loftuft | Common | Gale | 142 | 72 | 56 | 83 | 353 |
| 214 | 142 | Nightfawn | Uncommon | Dusk / Grove | 135 | 74 | 70 | 74 | 353 |
| 215 | 84 | Graveling | Common | Stone | 134 | 90 | 74 | 55 | 353 |
| 216 | 227 | Drizzlick | Common | Dusk | 131 | 89 | 71 | 62 | 353 |
| 217 | 175 | Origash | Story | Gale | 118 | 59 | 87 | 89 | 353 |
| 218 | 247 | Cubreef | Common | Stone / Tide | 117 | 75 | 88 | 73 | 353 |
| 219 | 177 | Crescendrake | Story | Dusk | 112 | 92 | 64 | 85 | 353 |
| 220 | 73 | Currenteel | Common | Tide / Ember | 134 | 62 | 87 | 69 | 352 |
| 221 | 105 | Zephyrfoil | Uncommon | Gale | 134 | 65 | 68 | 85 | 352 |
| 222 | 231 | Foldette | Common | Gale / Dusk | 113 | 51 | 83 | 105 | 352 |
| 223 | 128 | Selenodule | Common | Dusk | 112 | 75 | 86 | 79 | 352 |
| 224 | 49 | Lavalope | Common | Ember / Tide | 163 | 75 | 62 | 51 | 351 |
| 225 | 14 | Sporefin | Common | Grove / Dusk | 131 | 87 | 81 | 52 | 351 |
| 226 | 222 | Peppercussion | Common | Ember | 119 | 84 | 65 | 83 | 351 |
| 227 | 42 | Fulgar | Common | Ember | 118 | 98 | 71 | 64 | 351 |
| 228 | 164 | Scorchswift | Story | Ember / Gale | 106 | 81 | 76 | 88 | 351 |
| 229 | 169 | Razorfan | Story | Stone | 136 | 80 | 85 | 49 | 350 |
| 230 | 76 | Pebblepot | Common | Stone | 135 | 72 | 71 | 72 | 350 |
| 231 | 170 | Ambryx | Story | Stone / Ember | 124 | 72 | 88 | 66 | 350 |
| 232 | 27 | Flickerfoal | Common | Ember | 118 | 68 | 81 | 83 | 350 |
| 233 | 261 | Shalebud | Common | Grove / Stone | 112 | 76 | 73 | 89 | 350 |
| 234 | 172 | Spindrel | Story | Gale | 98 | 87 | 78 | 87 | 350 |
| 235 | 52 | Brinekit | Common | Tide | 120 | 79 | 79 | 71 | 349 |
| 236 | 82 | Sandstoat | Common | Stone | 120 | 67 | 100 | 62 | 349 |
| 237 | 213 | Flaripple | Common | Ember | 136 | 98 | 54 | 60 | 348 |
| 238 | 57 | Ripplewisp | Common | Tide | 128 | 78 | 64 | 78 | 348 |
| 239 | 70 | Muddiver | Common | Tide | 138 | 80 | 74 | 55 | 347 |
| 240 | 251 | Skimcurl | Common | Tide / Gale | 120 | 84 | 66 | 77 | 347 |
| 241 | 275 | Plimble | Common | Tide | 118 | 67 | 77 | 85 | 347 |
| 242 | 167 | Scythyst | Story | Stone | 114 | 98 | 77 | 58 | 347 |
| 243 | 72 | Craglobster | Common | Tide / Stone | 154 | 65 | 79 | 48 | 346 |
| 244 | 120 | Vaporspool | Common | Gale / Tide | 109 | 52 | 83 | 102 | 346 |
| 245 | 51 | Puddlewink | Common | Tide | 108 | 96 | 81 | 61 | 346 |
| 246 | 180 | Somnelle | Story | Dusk / Tide | 130 | 61 | 69 | 85 | 345 |
| 247 | 281 | Trillrush | Common | Gale | 128 | 63 | 67 | 87 | 345 |
| 248 | 276 | Sailshear | Common | Gale | 117 | 65 | 82 | 81 | 345 |
| 249 | 85 | Calcira | Common | Stone | 120 | 78 | 73 | 73 | 344 |
| 250 | 33 | Kilncrab | Common | Ember / Tide | 109 | 95 | 71 | 69 | 344 |
| 251 | 17 | Petalbeak | Common | Grove | 126 | 63 | 91 | 63 | 343 |
| 252 | 162 | Tallowyn | Story | Ember | 102 | 103 | 74 | 64 | 343 |
| 253 | 132 | Gloamgill | Common | Dusk / Tide | 142 | 77 | 65 | 58 | 342 |
| 254 | 15 | Tessavine | Common | Grove / Gale | 113 | 77 | 82 | 70 | 342 |
| 255 | 211 | Budflare | Common | Grove / Ember | 113 | 70 | 95 | 64 | 342 |
| 256 | 152 | Pebblewell | Story | Grove / Tide | 112 | 63 | 84 | 83 | 342 |
| 257 | 138 | Velnacre | Common | Dusk | 108 | 64 | 83 | 87 | 342 |
| 258 | 289 | Gritkip | Common | Stone | 113 | 71 | 72 | 83 | 339 |
| 259 | 98 | Pumicel | Common | Stone | 108 | 84 | 86 | 60 | 338 |
| 260 | 20 | Burrowbloom | Common | Grove | 121 | 74 | 67 | 75 | 337 |
| 261 | 155 | Thistleroll | Story | Grove | 104 | 77 | 97 | 59 | 337 |
| 262 | 206 | Figgle | Common | Grove | 138 | 71 | 74 | 53 | 336 |
| 263 | 252 | Gulpip | Common | Tide | 107 | 70 | 65 | 94 | 336 |
| 264 | 78 | Shalepup | Common | Stone | 121 | 61 | 81 | 72 | 335 |
| 265 | 68 | Lagoonling | Common | Tide | 128 | 65 | 72 | 69 | 334 |
| 266 | 141 | Nocturnewt | Common | Dusk | 112 | 70 | 55 | 97 | 334 |
| 267 | 242 | Pearlot | Common | Tide | 116 | 75 | 62 | 80 | 333 |
| 268 | 199 | Puffskip | Common | Gale | 115 | 83 | 67 | 68 | 333 |
| 269 | 63 | Tideweft | Common | Tide | 117 | 67 | 86 | 62 | 332 |
| 270 | 16 | Dewsnoot | Common | Grove | 98 | 65 | 81 | 88 | 332 |
| 271 | 93 | Stonereef | Common | Stone / Tide | 125 | 87 | 68 | 50 | 330 |
| 272 | 287 | Rillrake | Common | Tide | 118 | 91 | 62 | 59 | 330 |
| 273 | 66 | Glassgill | Common | Tide | 113 | 80 | 62 | 75 | 330 |
| 274 | 106 | Glideroo | Common | Gale | 113 | 53 | 65 | 99 | 330 |
| 275 | 26 | Coalcoot | Common | Ember | 111 | 76 | 77 | 66 | 330 |
| 276 | 31 | Ashweasel | Common | Ember | 122 | 73 | 61 | 73 | 329 |
| 277 | 69 | Glowtail | Common | Tide | 110 | 57 | 73 | 88 | 328 |
| 278 | 1 | Mosskip | Common | Grove | 109 | 81 | 67 | 71 | 328 |
| 279 | 126 | Dimmouse | Common | Dusk | 108 | 76 | 67 | 76 | 327 |
| 280 | 101 | Puffkite | Common | Gale | 107 | 51 | 77 | 92 | 327 |
| 281 | 4 | Bramblewhisk | Common | Grove | 109 | 58 | 77 | 82 | 326 |
| 282 | 111 | Whirligull | Common | Gale | 147 | 57 | 58 | 63 | 325 |
| 283 | 203 | Podpilot | Common | Gale / Grove | 91 | 52 | 81 | 101 | 325 |
| 284 | 56 | Brookbloom | Common | Tide | 119 | 84 | 60 | 61 | 324 |
| 285 | 139 | Veilwyrm | Common | Dusk / Gale | 116 | 92 | 53 | 62 | 323 |
| 286 | 29 | Kindleslug | Common | Ember | 110 | 85 | 51 | 77 | 323 |
| 287 | 59 | Rainclam | Common | Tide / Stone | 110 | 65 | 72 | 76 | 323 |
| 288 | 19 | Capyfrond | Common | Grove | 113 | 84 | 64 | 61 | 322 |
| 289 | 87 | Siroccairn | Common | Stone / Gale | 106 | 64 | 80 | 71 | 321 |
| 290 | 273 | Twirlit | Common | Gale | 101 | 84 | 66 | 70 | 321 |
| 291 | 77 | Cairncat | Common | Stone | 113 | 70 | 79 | 57 | 319 |
| 292 | 12 | Mulchmole | Common | Grove | 115 | 68 | 74 | 61 | 318 |
| 293 | 95 | Dustrill | Common | Stone | 112 | 77 | 80 | 49 | 318 |
| 294 | 148 | Twilightoad | Common | Dusk | 130 | 65 | 58 | 64 | 317 |
| 295 | 6 | Spriggle | Common | Grove | 105 | 67 | 74 | 69 | 315 |
| 296 | 109 | Sailshrew | Common | Gale | 108 | 62 | 73 | 69 | 312 |
| 297 | 65 | Minnowisp | Common | Tide | 113 | 85 | 55 | 58 | 311 |
| 298 | 262 | Wickspore | Common | Ember / Grove | 100 | 76 | 60 | 73 | 309 |
| 299 | 291 | Windweft | Common | Gale | 100 | 49 | 60 | 96 | 305 |
| 300 | 103 | Cloudkit | Common | Gale | 98 | 70 | 48 | 88 | 304 |
| 301 | 115 | Cumulark | Common | Gale | 107 | 48 | 57 | 91 | 303 |
| 302 | 37 | Torchskate | Common | Ember / Tide | 112 | 71 | 55 | 64 | 302 |
| 303 | 9 | Pollenpuff | Common | Grove | 100 | 43 | 79 | 78 | 300 |
| 304 | 10 | Acornotter | Common | Grove | 108 | 73 | 57 | 61 | 299 |
| 305 | 74 | Mistmure | Common | Tide / Gale | 118 | 59 | 63 | 57 | 297 |
| 306 | 2 | Thimblefern | Common | Grove | 102 | 59 | 58 | 77 | 296 |

## Battle balance

Some type gaps inside each tier remain after the rarity work (for example Grove and Tide Commons sit about 11 below the Common median, Gale Uncommons about 19 below, and Stone Uncommons about 23 above). Changing their stats would break the order Russ set, so these two small battle edits even out how the types fight instead. Edit 6 changes one type chart line (Dusk), and Edit 7 changes three Wilds level moves. The DNA move pools are not touched, and saved creatures pick up the new values because level moves are looked up by name.

Measured effect: average 1v1 win rate (%) of each primary type against the other creatures of its own tier, before → after. These are headless Wilds battles that use the game's own damage formula, type chart, same-type bonus, crits, accuracy, turn order and stat scaling (average DNA). Each creature uses its four strongest level, type and tier moves, and each pairing was fought 100 times. Spread is the gap between the best and worst type.

| Level and tier | Grove | Tide | Gale | Ember | Stone | Dusk | Spread |
|---|---|---|---|---|---|---|---|
| Lv 35 Common | 53 → 52 | 40 → 44 | 49 → 52 | 50 → 48 | 53 → 47 | 55 → 57 | 15 → 13 |
| Lv 35 Uncommon | 58 → 58 | 46 → 50 | 43 → 47 | 50 → 48 | 54 → 47 | 46 → 50 | 15 → 11 |
| Lv 35 Rare | 52 → 52 | 44 → 49 | 49 → 52 | 48 → 45 | 55 → 49 | 53 → 53 | 11 → 8 |
| Lv 60 Common | 52 → 50 | 43 → 47 | 50 → 52 | 51 → 50 | 50 → 45 | 56 → 56 | 13 → 11 |
| Lv 60 Uncommon | 57 → 56 | 46 → 52 | 43 → 46 | 51 → 50 | 52 → 46 | 50 → 50 | 14 → 10 |
| Lv 60 Rare | 50 → 51 | 45 → 52 | 44 → 48 | 51 → 49 | 58 → 51 | 50 → 51 | 14 → 4 |

Grove has no battle change: it already wins about half its fights in every tier, because it resists three types. Tide gains the most, Gale gains a little, Stone comes down from the top, and no type goes above about 58%.

## Edit 6. Battle balance: type chart, Dusk line (about line 53610)

Dusk no longer hits Tide 1.5x and hits Gale 1.5x instead of 2x; it hits Stone 1.5x instead. Tide loses its third weakness, Gale's double 2x weakness eases, and Stone, which had no 2x weakness, gets a third 1.5x weakness. Every other matchup is unchanged.

**Find**
```js
    Dusk: { Tide: 1.5, Gale: 2, Grove: 0.5, Ember: 0.5 }
```

**Replace with**
```js
    Dusk: { Stone: 1.5, Gale: 1.5, Grove: 0.5, Ember: 0.5 }
```

## Edit 7. Battle balance: Gale and Tide level moves (about lines 54909-54913, in `wildsLevelMoves`)

Sky Dive (Gale, Lv 30) power 80 to 90, Tempest Fury (Gale, Lv 55) accuracy 85 to 95, and Leviathan Surge (Tide, Lv 55) power 115 to 125. The two Stone lines in the middle are unchanged and are included only so the find-string is one block.

**Find**
```js
      [42, "Moon Tide", 0, 100, 3, "heal", 70], [55, "Leviathan Surge", 115, 90, 5, "pierce"]],
    Stone: [[12, "Rock Toss", 40, 100, 20, "quick"], [20, "Gravel Storm", 70, 95, 10, "soak", 40], [30, "Tremor", 85, 95, 10, "bulwark"],
      [42, "Ironhide", 0, 100, 6, "ironhide"], [55, "Mountain Fall", 120, 85, 5, "crack", 50]],
    Gale: [[12, "Wing Slash", 55, 100, 15, "rush", 50], [20, "Twister", 22, 95, 10, "multi"], [30, "Sky Dive", 80, 100, 10, "finisher"],
      [42, "Jet Stream", 0, 100, 8, "dance"], [55, "Tempest Fury", 120, 85, 5, "daze", 30]],
```

**Replace with**
```js
      [42, "Moon Tide", 0, 100, 3, "heal", 70], [55, "Leviathan Surge", 125, 90, 5, "pierce"]],
    Stone: [[12, "Rock Toss", 40, 100, 20, "quick"], [20, "Gravel Storm", 70, 95, 10, "soak", 40], [30, "Tremor", 85, 95, 10, "bulwark"],
      [42, "Ironhide", 0, 100, 6, "ironhide"], [55, "Mountain Fall", 120, 85, 5, "crack", 50]],
    Gale: [[12, "Wing Slash", 55, 100, 15, "rush", 50], [20, "Twister", 22, 95, 10, "multi"], [30, "Sky Dive", 90, 100, 10, "finisher"],
      [42, "Jet Stream", 0, 100, 8, "dance"], [55, "Tempest Fury", 120, 95, 5, "daze", 30]],
```

