/* NVGT Minigames Modern - Android TalkBack-Optimized App */
(function () {
  const { t, resolveLang } = window.NVGT_I18N;
  const { BlackjackGame, NumberSortGame, GuessNumberGame, AudioSimonGame, MathBlitzGame } = window.NVGT_GAMES;
  const SAVE_KEY = "nvgt_minigames_modern_v1";

  let stats = loadStats();
  let view = "menu";
  let audioCtx = null;
  let bj = new BlackjackGame(stats.bjM);
  let ns = null, nsTimer = null;
  let gn = null;
  let si = null;
  let mb = null, mbTimer = null;

  function loadStats() {
    try {
      const r = localStorage.getItem(SAVE_KEY);
      if (r) {
        const parsed = Object.assign({ langPref: "auto", bjM: 2000, bjW: 0, bjL: 0, nsBest: 0, gnW: 0, siBest: 0, mbBest: 0 }, JSON.parse(r));
        parsed.lang = resolveLang(parsed.langPref === "auto" ? null : parsed.lang);
        return parsed;
      }
    } catch (_) {}
    return { langPref: "auto", lang: resolveLang("auto"), bjM: 2000, bjW: 0, bjL: 0, nsBest: 0, gnW: 0, siBest: 0, mbBest: 0 };
  }
  function saveStats() { try { localStorage.setItem(SAVE_KEY, JSON.stringify(stats)); } catch (_) {} }

  function tone(freq, ms = 120, type = "sine", pan = 0, vol = 0.28, end = null) {
    try {
      if (!audioCtx) { const AC = window.AudioContext || window.webkitAudioContext; if (AC) audioCtx = new AC(); }
      if (!audioCtx) return;
      if (audioCtx.state === "suspended") audioCtx.resume().catch(() => {});
      const o = audioCtx.createOscillator(), g = audioCtx.createGain(), now = audioCtx.currentTime, d = ms / 1000;
      o.type = type; o.frequency.setValueAtTime(freq, now);
      if (end) o.frequency.exponentialRampToValueAtTime(end, now + d);
      g.gain.setValueAtTime(0.001, now); g.gain.exponentialRampToValueAtTime(vol, now + 0.01); g.gain.exponentialRampToValueAtTime(0.001, now + d);
      o.connect(g);
      if (audioCtx.createStereoPanner) {
        const p = audioCtx.createStereoPanner(); p.pan.setValueAtTime(Math.max(-1, Math.min(1, pan)), now);
        g.connect(p); p.connect(audioCtx.destination);
      } else g.connect(audioCtx.destination);
      o.start(now); o.stop(now + d + 0.02);
    } catch (_) {}
  }

  function playSimonDir(dir) {
    const cfg = [
      { f: 330, p: -0.95 },
      { f: 587.3, p: 0 },
      { f: 440, p: 0.95 },
      { f: 246.9, p: 0 },
    ][dir] || { f: 440, p: 0 };
    tone(cfg.f, 260, "sine", cfg.p, 0.32);
  }

  function say(text) {
    document.getElementById("status-bar").textContent = text;
    const sr = document.getElementById("sr-announcer");
    sr.textContent = "";
    setTimeout(() => (sr.textContent = text), 30);
  }

  function stopTimers() {
    if (nsTimer) { clearInterval(nsTimer); nsTimer = null; }
    if (mbTimer) { clearInterval(mbTimer); mbTimer = null; }
  }

  function btn(label, onClick, cls = "") {
    const b = document.createElement("button");
    b.type = "button"; b.className = "btn " + cls; b.tabIndex = 0; b.textContent = label;
    b.addEventListener("click", () => { if (navigator.vibrate) try { navigator.vibrate(10); } catch (_) {} onClick(); });
    return b;
  }

  function render() {
    const lang = stats.lang;
    document.documentElement.lang = lang;
    document.getElementById("hdr-title").textContent = t("appTitle", lang);
    document.getElementById("hdr-sub").textContent = t("subtitle", lang);
    document.getElementById("btn-lang").textContent = lang === "de" ? "🇩🇪" : "🇬🇧";
    document.getElementById("btn-lang").setAttribute("aria-label", t("btnLang", lang));
    document.getElementById("btn-update").setAttribute("aria-label", t("btnUpdate", lang));

    const root = document.getElementById("app-root");
    root.innerHTML = "";

    if (view !== "menu") {
      root.appendChild(btn(t("btnBack", lang), () => { stopTimers(); view = "menu"; tone(520, 60); render(); }));
    }

    if (view === "menu") {
      root.appendChild(btn(t("gBlackjack", lang), () => { bj = new BlackjackGame(stats.bjM); view = "bj"; render(); say(t("bjStatus", lang, { money: bj.balance, bet: bj.bet })); }));
      root.appendChild(btn(t("gNumberSort", lang), () => { view = "ns"; ns = null; render(); }));
      root.appendChild(btn(t("gGuess", lang), () => { gn = new GuessNumberGame(1, 100, 10); view = "gn"; render(); say(t("gnPrompt", lang, { lo: 1, hi: 100, tries: 0, max: 10 })); }));
      root.appendChild(btn(t("gSimon", lang), () => { si = new AudioSimonGame(); view = "si"; render(); playSimonSequence(); }));
      root.appendChild(btn(t("gMath", lang), () => { view = "mb"; mb = null; render(); }));
      root.appendChild(btn(t("gDocs", lang), () => { view = "docs"; render(); say(t("docsBody", lang)); }));
      root.appendChild(btn(t("gStats", lang), () => { view = "stats"; render(); say(t("statsBody", lang, stats)); }));
    } else if (view === "bj") {
      const card = document.createElement("div"); card.className = "card";
      card.textContent = t("bjStatus", lang, { money: bj.balance, bet: bj.bet }) +
        (bj.inRound ? "\n" + t("bjRound", lang, { pcards: bj.player.join(", "), ptot: BlackjackGame.handTotal(bj.player), dshow: bj.dealer[0] }) : "");
      root.appendChild(card);
      if (!bj.inRound) {
        const r = document.createElement("div"); r.className = "row";
        r.appendChild(btn(t("bjBetMinus", lang), () => { bj.adjustBet(-25); tone(420, 60); render(); say(t("bjStatus", lang, { money: bj.balance, bet: bj.bet })); }));
        r.appendChild(btn(t("bjBetPlus", lang), () => { bj.adjustBet(25); tone(620, 60); render(); say(t("bjStatus", lang, { money: bj.balance, bet: bj.bet })); }));
        root.appendChild(r);
        root.appendChild(btn(t("bjNewRound", lang), () => {
          const d = bj.startRound(); tone(720, 110); render(); say(t("bjRound", lang, d));
        }, "primary"));
      } else {
        const r = document.createElement("div"); r.className = "row";
        r.appendChild(btn(t("bjHit", lang), () => {
          const res = bj.hit();
          if (res.status === "bust") { stats.bjL++; stats.bjM = bj.balance; saveStats(); tone(170, 240, "sawtooth"); say(t("bjBust", lang, res)); }
          else { tone(760, 90); say(`${res.card} → ${res.ptot}`); }
          render();
        }, "primary"));
        r.appendChild(btn(t("bjStand", lang), () => finishBj(bj.stand()), "ok"));
        r.appendChild(btn(t("bjDouble", lang), () => finishBj(bj.doubleDown())));
        root.appendChild(r);
      }
    } else if (view === "ns") {
      if (!ns) {
        root.appendChild(btn(t("nsEasy", lang), () => startNs(5, true, 45), "primary"));
        root.appendChild(btn(t("nsMed", lang), () => startNs(7, true, 60), "primary"));
        root.appendChild(btn(t("nsHard", lang), () => startNs(9, false, 75), "primary"));
      } else {
        const c = document.createElement("div"); c.className = "card";
        c.textContent = `[ ${ns.numbers.map((v, i) => (i === ns.cursor ? `(${v})` : v)).join("  ")} ]\n⏱ ${Math.ceil(ns.remaining)}s`;
        root.appendChild(c);
        const r = document.createElement("div"); r.className = "row";
        r.appendChild(btn(t("nsLeft", lang), () => { const m = ns.move(-1); tone(m.moved ? 560 : 170, 60); say(String(m.val)); render(); }));
        r.appendChild(btn(t("nsSwap", lang), () => {
          const s = ns.toggleSwap();
          if (s.status === "picked") { tone(720, 80); say(t("nsPicked", lang, s)); }
          else if (s.status === "putdown") { tone(360, 80); say(t("nsPutdown", lang, s)); }
          else if (s.status === "swapped") { tone(840, 100); say(t("nsSwapped", lang, s)); }
          else if (s.status === "win") {
            stopTimers(); tone(880, 240, "sine", 0, 0.3, 1320);
            if (!stats.nsBest || s.sec < stats.nsBest) { stats.nsBest = s.sec; saveStats(); }
            say(t("nsWin", lang, s)); ns = null;
          }
          render();
        }, "ok"));
        r.appendChild(btn(t("nsRight", lang), () => { const m = ns.move(1); tone(m.moved ? 640 : 170, 60); say(String(m.val)); render(); }));
        root.appendChild(r);
      }
    } else if (view === "gn") {
      const c = document.createElement("div"); c.className = "card";
      c.textContent = t("gnPrompt", lang, { lo: gn.lo, hi: gn.hi, tries: gn.tries, max: gn.maxTries });
      root.appendChild(c);
      const inp = document.createElement("input"); inp.type = "number"; inp.className = "num-input"; inp.id = "gn-input"; inp.setAttribute("aria-label", c.textContent);
      root.appendChild(inp);
      root.appendChild(btn(t("gnSubmit", lang), () => {
        const val = parseInt(inp.value, 10);
        const r = gn.submit(val);
        if (r.status === "win") { stats.gnW++; saveStats(); tone(880, 240, "sine", 0, 0.3, 1320); say(t("gnWin", lang, r)); gn = new GuessNumberGame(1, 100, 10); }
        else if (r.status === "lose") { tone(180, 280, "sawtooth"); say(t("gnLose", lang, r)); gn = new GuessNumberGame(1, 100, 10); }
        else if (r.status === "low" || r.status === "high") { tone(r.hot ? 900 : 300, 120); say(t(r.status === "low" ? "gnLow" : "gnHigh", lang, r) + (r.hot ? " " + t("gnHot", lang) : "")); }
        else { tone(160, 120); say(t("gnInvalid", lang, r)); }
        render();
      }, "primary"));
    } else if (view === "si") {
      root.appendChild(btn(t("siStart", lang), () => { if (!si.running) si = new AudioSimonGame(); playSimonSequence(); }, "primary"));
      root.appendChild(btn(t("siUp", lang), () => pressSimon(1)));
      const r = document.createElement("div"); r.className = "row";
      r.appendChild(btn(t("siLeft", lang), () => pressSimon(0)));
      r.appendChild(btn(t("siRight", lang), () => pressSimon(2)));
      root.appendChild(r);
      root.appendChild(btn(t("siDown", lang), () => pressSimon(3)));
    } else if (view === "mb") {
      if (!mb) {
        root.appendChild(btn(t("mbStart", lang), startMb, "primary"));
      } else {
        const c = document.createElement("div"); c.className = "card";
        c.textContent = `${mb.expr} = ?   (⏱ ${Math.ceil(mb.remaining)}s • ⭐ ${mb.score})`;
        root.appendChild(c);
        const inp = document.createElement("input"); inp.type = "number"; inp.className = "num-input"; inp.setAttribute("aria-label", `${mb.expr} =`);
        root.appendChild(inp);
        root.appendChild(btn(t("mbSubmit", lang), () => {
          const val = parseInt(inp.value, 10);
          const r = mb.submit(val);
          if (r.status === "correct") { tone(780, 120, "sine", 0, 0.28, 1040); say(`${t("mbCorrect", lang, r)} ${r.expr} =`); }
          else { tone(200, 160, "triangle"); say(`${t("mbWrong", lang, r)} ${r.expr} =`); }
          render();
        }, "ok"));
      }
    } else if (view === "docs") {
      const c = document.createElement("div"); c.className = "card"; c.textContent = t("docsBody", lang);
      root.appendChild(c);
    } else if (view === "stats") {
      const c = document.createElement("div"); c.className = "card"; c.textContent = t("statsBody", lang, stats);
      root.appendChild(c);
    }
  }

  function finishBj(res) {
    const lang = stats.lang;
    if (res.status === "win") { stats.bjW++; tone(880, 220, "sine", 0, 0.3, 1320); say(t("bjWin", lang, res)); }
    else if (res.status === "lose") { stats.bjL++; tone(200, 220, "sawtooth"); say(t("bjLose", lang, res)); }
    else if (res.status === "bust") { stats.bjL++; tone(170, 240, "sawtooth"); say(t("bjBust", lang, res)); }
    else { tone(520, 140); say(t("bjPush", lang, res)); }
    stats.bjM = bj.balance; saveStats(); render();
  }

  function startNs(count, asc, sec) {
    stopTimers();
    ns = new NumberSortGame(count, asc, sec);
    nsTimer = setInterval(() => {
      if (!ns) return;
      if (ns.update(1) === "fail") {
        stopTimers(); tone(180, 280, "sawtooth"); say(t("nsFail", stats.lang)); ns = null; render();
      }
    }, 1000);
    render();
    say(String(ns.numbers[0]));
  }

  function playSimonSequence() {
    if (!si) return;
    say(t("siListen", stats.lang, { round: si.round }));
    si.sequence.forEach((d, i) => setTimeout(() => playSimonDir(d), 600 + i * 520));
    setTimeout(() => say(t("siTurn", stats.lang)), 700 + si.sequence.length * 520);
  }

  function pressSimon(dir) {
    if (!si || !si.running) return;
    playSimonDir(dir);
    const r = si.press(dir);
    if (r.status === "wrong") {
      tone(150, 320, "sawtooth");
      if (si.score > stats.siBest) { stats.siBest = si.score; saveStats(); }
      say(t("siWrong", stats.lang, r));
    } else if (r.status === "round_clear") {
      setTimeout(playSimonSequence, 500);
    }
  }

  function startMb() {
    stopTimers();
    mb = new MathBlitzGame(60);
    mbTimer = setInterval(() => {
      if (!mb) return;
      if (mb.update(1) === "done") {
        stopTimers(); tone(880, 260, "sine", 0, 0.3, 1320);
        if (mb.score > stats.mbBest) { stats.mbBest = mb.score; saveStats(); }
        say(t("mbDone", stats.lang, { score: mb.score, best: mb.bestStreak }));
        mb = null; render();
      }
    }, 1000);
    render();
    say(`${mb.expr} =`);
  }

  document.getElementById("btn-lang").addEventListener("click", () => {
    stats.lang = stats.lang === "de" ? "en" : "de";
    stats.langPref = stats.lang;
    saveStats();
    render();
    say(t("langSwitched", stats.lang));
  });
  window.addEventListener("languagechange", () => {
    if (stats.langPref === "auto") {
      stats.lang = resolveLang("auto");
      render();
    }
  });
  document.getElementById("btn-update").addEventListener("click", async () => {
    const lang = stats.lang;
    tone(700, 60);
    say(t("updChecking", lang));
    const res = await window.APP_UPDATER.checkForUpdate();
    if (res.error) say(t("updError", lang));
    else if (res.updateAvailable) {
      const msg = t("updAvailable", lang, { version: res.version });
      say(msg);
      const root = document.getElementById("app-root");
      if (root) root.prepend(btn(`⬇ APK v${res.version}`, () => window.open(res.downloadUrl, "_blank"), "ok"));
    } else {
      say(t("updUpToDate", lang, { version: window.APP_UPDATER.CURRENT_APP_VERSION }));
    }
  });

  if ("serviceWorker" in navigator) {
    window.addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {}));
  }

  render();
})();
