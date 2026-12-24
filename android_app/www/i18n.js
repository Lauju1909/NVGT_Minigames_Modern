/* Bilingual i18n (DE & EN) for NVGT Minigames Modern Android */
(function (root) {
  const TRANSLATIONS = {
    de: {
      appTitle: "NVGT Minigames Modern",
      subtitle: "5 Barrierefreie Audiospiele • DE / EN",
      btnLang: "Sprache auf Englisch wechseln",
      btnUpdate: "Nach Updates suchen",
      updChecking: "Suche auf GitHub nach Updates...",
      updUpToDate: "Aktuellste Version {version} installiert.",
      updAvailable: "Neues Update {version} verfügbar! Tippe zum Herunterladen der APK.",
      updError: "Update-Prüfung fehlgeschlagen.",
      btnBack: "◀ Hauptmenü",
      menuTitle: "Spiel auswählen",
      gBlackjack: "🃏 Blackjack",
      gNumberSort: "🔢 Number Sort (Zahlensortieren)",
      gGuess: "🎯 Zahlenraten (Guess The Number)",
      gSimon: "🔊 Audio Simon (Stereo-Echo)",
      gMath: "⚡ Rechen-Blitz (60 Sek.)",
      gDocs: "📖 Dokumentation & Anleitungen",
      gStats: "🏆 Statistiken",
      langSwitched: "Sprache auf Deutsch umgestellt.",
      bjNewRound: "Neue Runde",
      bjHit: "Karte ziehen (Hit)",
      bjStand: "Stehen bleiben (Stand)",
      bjDouble: "Verdoppeln",
      bjBetMinus: "-25 $",
      bjBetPlus: "+25 $",
      bjStatus: "Guthaben: {money} $ • Einsatz: {bet} $",
      bjRound: "Deine Karten: {pcards} (Summe {ptot}) • Dealer zeigt: {dshow}",
      bjBust: "Überkauft ({ptot})! -{bet} $. Guthaben: {money} $.",
      bjWin: "Gewonnen! {ptot} vs Dealer {dtot}. +{bet} $. Guthaben: {money} $.",
      bjLose: "Verloren! Dealer {dtot} vs deine {ptot}. -{bet} $. Guthaben: {money} $.",
      bjPush: "Unentschieden bei {ptot}! Einsatz zurück.",
      nsEasy: "Leicht (5 aufsteigend, 45s)",
      nsMed: "Normal (7 aufsteigend, 60s)",
      nsHard: "Schwer (9 absteigend, 75s)",
      nsLeft: "◀ Links",
      nsSwap: "Aufnehmen / Tauschen",
      nsRight: "Rechts ▶",
      nsPicked: "{val} aufgenommen (Position {pos}).",
      nsPutdown: "{val} abgelegt.",
      nsSwapped: "Getauscht! Jetzt {val} an Position {pos}.",
      nsWin: "Sortiert in {sec} Sekunden! Glückwunsch!",
      nsFail: "Zeit abgelaufen!",
      gnPrompt: "Zahl zwischen {lo} und {hi} erraten (Versuch {tries}/{max})",
      gnSubmit: "Raten",
      gnLow: "Zu niedrig! ({guess})",
      gnHigh: "Zu hoch! ({guess})",
      gnHot: "Sehr nah dran!",
      gnWin: "Richtig! Die Zahl war {secret} ({tries} Versuche)!",
      gnLose: "Verloren! Die Zahl war {secret}.",
      gnInvalid: "Bitte Zahl zwischen {lo} und {hi} eingeben.",
      siStart: "Runde starten / Anhören",
      siLeft: "◀ Links",
      siUp: "▲ Hoch",
      siRight: "Rechts ▶",
      siDown: "▼ Unten",
      siListen: "Runde {round}: Zuhören!",
      siTurn: "Du bist dran!",
      siWrong: "Falscher Ton! Vorbei in Runde {round} (Punkte: {score}).",
      mbStart: "60-Sekunden-Runde starten",
      mbSubmit: "Antwort prüfen",
      mbCorrect: "Richtig! Serie {streak}, Punkte {score}.",
      mbWrong: "Falsch! Richtig war {ans}.",
      mbDone: "Zeit um! {score} richtig gelöst (Serie: {best}).",
      docsBody:
        "NVGT Minigames Modern (basierend auf garo-pro/nvgt-minigames, MIT-Lizenz).\n\n" +
        "1. Blackjack: Komme näher an 21 als der Dealer ohne zu überkaufen.\n" +
        "2. Number Sort: Sortiere die Zahlenliste innerhalb des Zeitlimits durch Aufnehmen und Tauschen.\n" +
        "3. Zahlenraten: Finde die geheime Zahl mit Hoch-/Tief- und Tonhöhen-Feedback.\n" +
        "4. Audio Simon: Merke dir die Stereo-Tonfolge (Links, Hoch, Rechts, Unten) und wiederhole sie.\n" +
        "5. Rechen-Blitz: Löse so viele Kopfrechenaufgaben wie möglich in 60 Sekunden.",
      statsBody:
        "Blackjack: {bjW} Siege / {bjL} Niederlagen (Guthaben {bjM} $)\n" +
        "Number Sort Bestzeit: {nsBest} Sek.\n" +
        "Zahlenraten Siege: {gnW}\n" +
        "Audio Simon Rekord: Runde {siBest}\n" +
        "Rechen-Blitz Rekord: {mbBest} Punkte",
    },
    en: {
      appTitle: "NVGT Minigames Modern",
      subtitle: "5 Accessible Audio Games • EN / DE",
      btnLang: "Switch language to German",
      btnUpdate: "Check for updates",
      updChecking: "Checking GitHub for updates...",
      updUpToDate: "Already on latest version {version}.",
      updAvailable: "New update {version} available! Tap to download APK.",
      updError: "Update check failed.",
      btnBack: "◀ Main Menu",
      menuTitle: "Choose a Game",
      gBlackjack: "🃏 Blackjack",
      gNumberSort: "🔢 Number Sort",
      gGuess: "🎯 Guess The Number",
      gSimon: "🔊 Audio Simon (Stereo Echo)",
      gMath: "⚡ Quick Math Blitz (60s)",
      gDocs: "📖 Documentation & Manuals",
      gStats: "🏆 Statistics",
      langSwitched: "Language switched to English.",
      bjNewRound: "New Round",
      bjHit: "Hit",
      bjStand: "Stand",
      bjDouble: "Double Down",
      bjBetMinus: "-$25",
      bjBetPlus: "+$25",
      bjStatus: "Balance: ${money} • Bet: ${bet}",
      bjRound: "Your cards: {pcards} (Total {ptot}) • Dealer shows: {dshow}",
      bjBust: "Bust ({ptot})! -${bet}. Balance: ${money}.",
      bjWin: "You win! {ptot} vs Dealer {dtot}. +${bet}. Balance: ${money}.",
      bjLose: "Dealer wins ({dtot} vs {ptot}). -${bet}. Balance: ${money}.",
      bjPush: "Push at {ptot}! Bet returned.",
      nsEasy: "Easy (5 ascending, 45s)",
      nsMed: "Normal (7 ascending, 60s)",
      nsHard: "Hard (9 descending, 75s)",
      nsLeft: "◀ Left",
      nsSwap: "Pick Up / Swap",
      nsRight: "Right ▶",
      nsPicked: "Picked up {val} (position {pos}).",
      nsPutdown: "Put down {val}.",
      nsSwapped: "Swapped! Now {val} at position {pos}.",
      nsWin: "Sorted in {sec} seconds! Congrats!",
      nsFail: "Time is up!",
      gnPrompt: "Guess number between {lo} and {hi} (Try {tries}/{max})",
      gnSubmit: "Guess",
      gnLow: "Too low! ({guess})",
      gnHigh: "Too high! ({guess})",
      gnHot: "Very close!",
      gnWin: "Correct! The number was {secret} ({tries} tries)!",
      gnLose: "Lost! The number was {secret}.",
      gnInvalid: "Please enter a number between {lo} and {hi}.",
      siStart: "Start / Listen to Round",
      siLeft: "◀ Left",
      siUp: "▲ Up",
      siRight: "Right ▶",
      siDown: "▼ Down",
      siListen: "Round {round}: Listen!",
      siTurn: "Your turn!",
      siWrong: "Wrong tone! Game over on round {round} (Score: {score}).",
      mbStart: "Start 60-Second Blitz",
      mbSubmit: "Check Answer",
      mbCorrect: "Correct! Streak {streak}, Score {score}.",
      mbWrong: "Wrong! Answer was {ans}.",
      mbDone: "Time is up! Solved {score} (Best streak: {best}).",
      docsBody:
        "NVGT Minigames Modern (modernized from garo-pro/nvgt-minigames, MIT License).\n\n" +
        "1. Blackjack: Get closer to 21 than the dealer without busting.\n" +
        "2. Number Sort: Sort the number list before time runs out by picking up and swapping.\n" +
        "3. Guess The Number: Find the secret number with high/low and pitch feedback.\n" +
        "4. Audio Simon: Memorize the stereo tone sequence (Left, Up, Right, Down) and repeat it.\n" +
        "5. Quick Math Blitz: Solve as many arithmetic problems as possible in 60 seconds.",
      statsBody:
        "Blackjack: {bjW} wins / {bjL} losses (Balance ${bjM})\n" +
        "Number Sort best time: {nsBest}s\n" +
        "Guess The Number wins: {gnW}\n" +
        "Audio Simon record: round {siBest}\n" +
        "Quick Math Blitz record: {mbBest} pts",
    },
  };

  function t(key, lang, params) {
    const code = TRANSLATIONS[lang] ? lang : "de";
    let str = TRANSLATIONS[code][key] || TRANSLATIONS.en[key] || key;
    if (params) {
      for (const [k, v] of Object.entries(params)) {
        str = str.replace(new RegExp("\\{" + k + "\\}", "g"), String(v));
      }
    }
    return str;
  }

  function detectSystemLang(overrideLang) {
    const raw =
      overrideLang ||
      (typeof navigator !== "undefined" &&
        ((navigator.languages && navigator.languages[0]) || navigator.language)) ||
      "en";
    return String(raw).toLowerCase().startsWith("de") ? "de" : "en";
  }

  function resolveLang(pref, overrideLang) {
    if (pref === "de" || pref === "en") return pref;
    return detectSystemLang(overrideLang);
  }

  const api = { TRANSLATIONS, t, detectSystemLang, resolveLang };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NVGT_I18N = api;
})(typeof window !== "undefined" ? window : globalThis);
