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
