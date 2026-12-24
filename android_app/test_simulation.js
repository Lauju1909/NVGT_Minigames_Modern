const assert = require("assert");
const { TRANSLATIONS, t } = require("./www/i18n.js");
const { BlackjackGame, NumberSortGame, GuessNumberGame, AudioSimonGame, MathBlitzGame } = require("./www/games.js");

assert.deepStrictEqual(Object.keys(TRANSLATIONS.de).sort(), Object.keys(TRANSLATIONS.en).sort());
assert(t("gMath", "de").includes("Rechen-Blitz"));
assert(t("gMath", "en").includes("Math Blitz"));

// Blackjack
assert.strictEqual(BlackjackGame.handTotal([11, 11, 9]), 21);
const bj = new BlackjackGame(2000, () => 0.4);
bj.startRound();
assert(["win", "lose", "push"].includes(bj.stand().status));

// Number Sort
const ns = new NumberSortGame(3, true, 30, () => 0.5);
ns.numbers = [3, 1, 2];
ns.target = [1, 2, 3];
ns.cursor = 0;
assert.strictEqual(ns.toggleSwap().status, "picked");
ns.move(1);
assert.strictEqual(ns.toggleSwap().status, "swapped");
assert.strictEqual(ns.toggleSwap().status, "picked");
ns.move(1);
assert.strictEqual(ns.toggleSwap().status, "win");

// Guess Number
const gn = new GuessNumberGame(1, 100, 10, () => 0.5);
assert.strictEqual(gn.submit(gn.secret).status, "win");

// Audio Simon
const si = new AudioSimonGame(() => 0.25);
assert.strictEqual(si.press(si.sequence[0]).status, "round_clear");
assert.strictEqual(si.score, 1);

// Math Blitz
const mb = new MathBlitzGame(10, () => 0.3);
assert.strictEqual(mb.submit(mb.answer).status, "correct");
assert.strictEqual(mb.update(11), "done");

console.log("ALL NVGT MINIGAMES MODERN ANDROID TESTS PASSED!");

// Updater check
const upd = require('./www/updater.js');
assert(upd.isNewer('1.0.1', '1.0.0') === true);
assert(upd.isNewer('1.0.0', '1.0.0') === false);
assert(upd.extractApkAsset({ assets: [{ name: 'test.apk', browser_download_url: 'https://ex/a.apk' }] }) === 'https://ex/a.apk');

// Auto system language detection check
const { detectSystemLang, resolveLang } = require('./www/i18n.js');
assert.strictEqual(detectSystemLang('de-DE'), 'de');
assert.strictEqual(detectSystemLang('de-AT'), 'de');
assert.strictEqual(detectSystemLang('en-US'), 'en');
assert.strictEqual(detectSystemLang('fr-FR'), 'en');
assert.strictEqual(resolveLang('auto', 'en-GB'), 'en');
assert.strictEqual(resolveLang('auto', 'de-CH'), 'de');
assert.strictEqual(resolveLang('de', 'en-US'), 'de');
