"""Complete bilingual (German & English) localization for NVGT Minigames Modern."""

from typing import Dict

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "de": {
        "app_title": "NVGT Minigames Modern (DE / EN)",
        "launcher_intro": "Willkommen bei NVGT Minigames Modern! Nutze Pfeil hoch und runter, Enter zum Starten, L zum Sprache wechseln.",
        "menu_blackjack": "1. Blackjack (Original von Harry Min Khant, modernisiert)",
        "menu_numbersort": "2. Number Sort – Zahlensortieren (Original, modernisiert)",
        "menu_guess": "3. Guess The Number – Zahlenraten (Original, erweitert)",
        "menu_simon": "4. Audio Simon – Stereo-Echo-Folge (Bonus-Gedächtnisspiel)",
        "menu_math": "5. Rechen-Blitz – 60-Sekunden-Kopfrechnen (Bonus-Mathespiel)",
        "menu_docs": "Dokumentation & Spielanleitungen",
        "menu_stats": "Statistiken & Bestenlisten",
        "menu_language": "Sprache: Deutsch (Enter zum Wechseln auf Englisch)",
        "menu_update": "Nach Updates suchen (v{version})",
        "menu_exit": "Beenden",
        "upd_checking": "Suche auf GitHub nach Updates...",
        "upd_uptodate": "Du nutzt bereits die aktuellste Version {version}. Drücke Enter.",
        "upd_available": "Update verfügbar: Version {version}! Enter zum Herunterladen und Installieren, Escape zum Abbrechen.",
        "upd_downloading": "Lade Update Version {version} herunter...",
        "upd_done": "Update gespeichert: {path}. Drücke Enter.",
        "upd_error": "Update-Prüfung fehlgeschlagen ({err}). Drücke Enter.",
        "lang_switched": "Sprache auf Deutsch umgestellt.",
        "goodbye": "Danke fürs Spielen! Bis zum nächsten Mal.",
        "back": "Zurück zum Hauptmenü",
        # Blackjack
        "bj_intro": "Blackjack! Guthaben: {money} Dollar, Einsatz: {bet} Dollar. N = Neue Runde, Pfeil hoch/runter = Einsatz ändern, Escape = Menü.",
        "bj_bet": "Einsatz: {bet} Dollar (Guthaben {money}).",
        "bj_round_start": "Neue Runde! Einsatz {bet} Dollar. Deine Karten: {pcards} (Summe {ptot}). Dealer zeigt: {dshow}. H = Karte ziehen, S = Stehen bleiben, D = Verdoppeln, C = Karten ansagen.",
        "bj_hit": "Karte gezogen: {card}. Deine Summe: {ptot}.",
        "bj_double": "Verdoppelt auf {bet} Dollar! Karte gezogen: {card}. Summe: {ptot}.",
        "bj_bust": "Überkauft mit {ptot}! Du verlierst {bet} Dollar. Neues Guthaben: {money}.",
        "bj_21": "Blackjack 21! Stark!",
        "bj_cards": "Deine Karten: {pcards} (Summe {ptot}). Dealer zeigt: {dshow}. Guthaben: {money}, Einsatz: {bet}.",
        "bj_win": "Du gewinnst! Deine {ptot} schlagen den Dealer ({dtot}). Plus {bet} Dollar! Guthaben: {money}.",
        "bj_lose": "Dealer gewinnt mit {dtot} gegen deine {ptot}. Minus {bet} Dollar. Guthaben: {money}.",
        "bj_push": "Unentschieden bei {ptot}! Einsatz zurück. Guthaben: {money}.",
        "bj_broke": "Guthaben aufgebraucht! Neues Startkapital von 2000 Dollar gutgeschrieben.",
        # Number Sort
        "ns_menu": "Number Sort! Wähle Modus: Pfeil hoch/runter, Enter zum Starten.",
        "ns_easy_asc": "Leicht: 5 Zahlen aufsteigend (45 Sekunden)",
        "ns_med_asc": "Normal: 7 Zahlen aufsteigend (60 Sekunden)",
        "ns_hard_desc": "Schwer: 9 Zahlen absteigend (75 Sekunden)",
        "ns_start": "Los! Sortiere {count} Zahlen {order} in {sec} Sekunden. Links/Rechts navigieren, Leertaste aufnehmen/tauschen, T für Restzeit. Aktuell: {val}.",
        "ns_asc": "aufsteigend",
        "ns_desc": "absteigend",
        "ns_picked": "{val} aufgenommen an Position {pos}.",
        "ns_putdown": "{val} wieder abgelegt.",
        "ns_swapped": "Getauscht! Jetzt {val} an Position {pos}.",
        "ns_time": "Noch {sec} Sekunden übrig.",
        "ns_win": "Glückwunsch! Alle Zahlen sortiert in {sec} Sekunden! Drücke Enter.",
        "ns_fail": "Zeit abgelaufen! Leider nicht rechtzeitig sortiert. Drücke Enter.",
        # Guess the number
        "gn_menu": "Zahlenraten! Wähle Schwierigkeitsgrad.",
        "gn_easy": "Leicht (1 bis 50, 8 Versuche)",
        "gn_classic": "Klassik (1 bis 100, 10 Versuche)",
        "gn_hard": "Schwer (1 bis 500, 12 Versuche)",
        "gn_start": "Ich habe eine Zahl zwischen {lo} und {hi} gewählt. Du hast {max_tries} Versuche. Tippe Ziffern ein und drücke Enter, oder Pfeil hoch/runter zum Anpassen.",
        "gn_low": "Zu niedrig! ({guess}) – Versuch {tries} von {max_tries}.",
        "gn_high": "Zu hoch! ({guess}) – Versuch {tries} von {max_tries}.",
        "gn_hot": "Sehr nah dran!",
        "gn_invalid": "Bitte gib eine Zahl zwischen {lo} und {hi} ein.",
        "gn_win": "Richtig! Die Zahl war {secret}. Geschafft in {tries} Versuchen! Drücke Enter.",
        "gn_lose": "Leider verloren! Die gesuchte Zahl war {secret}. Drücke Enter.",
        # Simon
        "si_start": "Audio Simon gestartet! Höre dir die Stereo-Tonfolge an und wiederhole sie mit den Pfeiltasten Links, Hoch, Rechts, Unten. Runde 1!",
        "si_listen": "Runde {round}. Zuhören!",
        "si_your_turn": "Du bist dran!",
        "si_wrong": "Falscher Ton! Spiel vorbei nach Runde {round}. Endpunktzahl: {score}. Drücke Enter.",
        "si_dir_0": "Links",
        "si_dir_1": "Hoch",
        "si_dir_2": "Rechts",
        "si_dir_3": "Unten",
        # Math Blitz
        "mb_start": "Rechen-Blitz! 60 Sekunden Zeit. Tippe das Ergebnis ein und drücke Enter, oder drücke R zum Wiederholen der Aufgabe.",
        "mb_question": "Aufgabe: {expr} =",
        "mb_correct": "Richtig! Serie {streak}, Punkte {score}.",
        "mb_wrong": "Falsch! Richtig war {ans}.",
        "mb_done": "Zeit um! Du hast {score} Aufgaben richtig gelöst (beste Serie: {best_streak}). Drücke Enter.",
        # Docs & Stats
        "docs_text": (
            "Dokumentation NVGT Minigames Modern (basierend auf garo-pro/nvgt-minigames, MIT-Lizenz). "
            "1. Blackjack: Komme näher an 21 als der Dealer ohne zu überkaufen. H zieht eine Karte, S beendet den Zug, D verdoppelt den Einsatz, C nennt alle Karten. "
            "2. Number Sort: Sortiere die Zahlenliste aufsteigend oder absteigend innerhalb des Zeitlimits. Links/Rechts wechselt das Feld, Leertaste hebt eine Zahl auf und tauscht sie an einer anderen Position. "
            "3. Zahlenraten: Errate die geheime Zahl mit Hoch-/Tief-Hinweisen und Tonhöhen-Feedback. "
            "4. Audio Simon: Merke dir die wachsende Stereo-Tonfolge und spiele sie mit den vier Pfeiltasten nach. "
            "5. Rechen-Blitz: Löse so viele Kopfrechenaufgaben wie möglich in 60 Sekunden. Drücke Enter zum Zurückkehren."
        ),
        "stats_text": (
            "Statistiken: Blackjack {bj_wins} Siege / {bj_losses} Niederlagen (Guthaben {bj_money} Dollar). "
            "Number Sort Bestzeit: {ns_best} Sek. Zahlenraten Siege: {gn_wins}. "
            "Audio Simon Rekord: Runde {si_best}. Rechen-Blitz Rekord: {mb_best} Punkte. Drücke Enter."
        ),
    },
    "en": {
        "app_title": "NVGT Minigames Modern (EN / DE)",
        "launcher_intro": "Welcome to NVGT Minigames Modern! Use Up and Down arrows, Enter to launch, L to switch language.",
        "menu_blackjack": "1. Blackjack (Original by Harry Min Khant, modernized)",
        "menu_numbersort": "2. Number Sort (Original, modernized)",
        "menu_guess": "3. Guess The Number (Original, enhanced)",
        "menu_simon": "4. Audio Simon – Stereo Echo Sequence (Bonus Memory Game)",
        "menu_math": "5. Quick Math Blitz – 60-Second Arithmetic (Bonus Math Game)",
        "menu_docs": "Documentation & Game Manuals",
        "menu_stats": "Statistics & Highscores",
        "menu_language": "Language: English (Press Enter to switch to German)",
        "menu_update": "Check for Updates (v{version})",
        "menu_exit": "Exit",
        "upd_checking": "Checking GitHub for updates...",
        "upd_uptodate": "You are already running the latest version {version}. Press Enter.",
        "upd_available": "Update available: Version {version}! Press Enter to download and install, or Escape to cancel.",
        "upd_downloading": "Downloading update version {version}...",
        "upd_done": "Update saved to {path}. Press Enter.",
        "upd_error": "Update check failed ({err}). Press Enter.",
        "lang_switched": "Language switched to English.",
        "goodbye": "Thank you for playing! See you next time.",
        "back": "Back to Main Menu",
        # Blackjack
        "bj_intro": "Blackjack! Balance: {money} dollars, Bet: {bet} dollars. N = New round, Up/Down = adjust bet, Escape = Menu.",
        "bj_bet": "Bet: {bet} dollars (Balance {money}).",
        "bj_round_start": "New round! Bet {bet} dollars. Your cards: {pcards} (Total {ptot}). Dealer shows: {dshow}. H = Hit, S = Stand, D = Double Down, C = Check cards.",
        "bj_hit": "Drew card: {card}. Your total: {ptot}.",
        "bj_double": "Doubled bet to {bet} dollars! Drew card: {card}. Total: {ptot}.",
        "bj_bust": "Bust with {ptot}! You lose {bet} dollars. New balance: {money}.",
        "bj_21": "Blackjack 21! Nice!",
        "bj_cards": "Your cards: {pcards} (Total {ptot}). Dealer shows: {dshow}. Balance: {money}, Bet: {bet}.",
        "bj_win": "You win! Your {ptot} beats the dealer's {dtot}. Plus {bet} dollars! Balance: {money}.",
        "bj_lose": "Dealer wins with {dtot} against your {ptot}. Minus {bet} dollars. Balance: {money}.",
        "bj_push": "Push at {ptot}! Bet returned. Balance: {money}.",
        "bj_broke": "Out of funds! Fresh 2000 dollar bankroll granted.",
        # Number Sort
        "ns_menu": "Number Sort! Choose mode with Up and Down arrows, Enter to start.",
        "ns_easy_asc": "Easy: 5 numbers ascending (45 seconds)",
        "ns_med_asc": "Normal: 7 numbers ascending (60 seconds)",
        "ns_hard_desc": "Hard: 9 numbers descending (75 seconds)",
        "ns_start": "Go! Sort {count} numbers {order} in {sec} seconds. Left/Right move, Space pick up or swap, T for time left. Current: {val}.",
        "ns_asc": "ascending",
        "ns_desc": "descending",
        "ns_picked": "Picked up {val} at position {pos}.",
        "ns_putdown": "Put down {val}.",
        "ns_swapped": "Swapped! Now {val} at position {pos}.",
        "ns_time": "{sec} seconds remaining.",
        "ns_win": "Congratulations! Sorted all numbers in {sec} seconds! Press Enter.",
        "ns_fail": "Time is up! Failed to sort in time. Press Enter.",
        # Guess the number
        "gn_menu": "Guess The Number! Select difficulty.",
        "gn_easy": "Easy (1 to 50, 8 tries)",
        "gn_classic": "Classic (1 to 100, 10 tries)",
        "gn_hard": "Hard (1 to 500, 12 tries)",
        "gn_start": "I picked a number between {lo} and {hi}. You have {max_tries} tries. Type digits and press Enter, or use Up/Down arrows.",
        "gn_low": "Too low! ({guess}) — try {tries} of {max_tries}.",
        "gn_high": "Too high! ({guess}) — try {tries} of {max_tries}.",
        "gn_hot": "Very close!",
        "gn_invalid": "Please enter a number between {lo} and {hi}.",
        "gn_win": "Correct! The number was {secret}. Won in {tries} tries! Press Enter.",
        "gn_lose": "Sorry, you lost! The number was {secret}. Press Enter.",
        # Simon
        "si_start": "Audio Simon started! Listen to the stereo tone sequence and repeat it using Left, Up, Right, Down arrows. Round 1!",
        "si_listen": "Round {round}. Listen!",
        "si_your_turn": "Your turn!",
        "si_wrong": "Wrong tone! Game over on round {round}. Final score: {score}. Press Enter.",
        "si_dir_0": "Left",
        "si_dir_1": "Up",
        "si_dir_2": "Right",
        "si_dir_3": "Down",
        # Math Blitz
        "mb_start": "Quick Math Blitz! 60 seconds on the clock. Type the answer and press Enter, or press R to repeat the question.",
        "mb_question": "Question: {expr} =",
        "mb_correct": "Correct! Streak {streak}, score {score}.",
        "mb_wrong": "Wrong! The answer was {ans}.",
        "mb_done": "Time is up! You solved {score} problems (best streak: {best_streak}). Press Enter.",
        # Docs & Stats
        "docs_text": (
            "NVGT Minigames Modern Documentation (modernized from garo-pro/nvgt-minigames, MIT License). "
            "1. Blackjack: Get closer to 21 than the dealer without busting. Press H to hit, S to stand, D to double down, C to check cards. "
            "2. Number Sort: Sort the number list ascending or descending before time runs out. Left/Right moves cursor, Space picks up and swaps numbers. "
            "3. Guess The Number: Guess the hidden number with high/low hints and audio pitch feedback. "
            "4. Audio Simon: Memorize the growing stereo tone sequence and replay it with the four arrow keys. "
            "5. Quick Math Blitz: Solve as many arithmetic questions as possible in 60 seconds. Press Enter to return."
        ),
        "stats_text": (
            "Statistics: Blackjack {bj_wins} wins / {bj_losses} losses (Balance {bj_money} dollars). "
            "Number Sort best time: {ns_best} sec. Guess The Number wins: {gn_wins}. "
            "Audio Simon best: round {si_best}. Quick Math Blitz best: {mb_best} points. Press Enter."
        ),
    },
}


def t(key: str, lang: str = "de", **kwargs) -> str:
    code = lang if lang in TRANSLATIONS else "de"
    text = TRANSLATIONS[code].get(key) or TRANSLATIONS["en"].get(key) or key
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
    return text
