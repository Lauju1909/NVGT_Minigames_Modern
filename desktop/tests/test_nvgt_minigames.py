"""Comprehensive unit tests for all 5 games & i18n in NVGT Minigames Modern."""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.games import (
    AudioSimonGame,
    BlackjackGame,
    GuessNumberGame,
    MathBlitzGame,
    NumberSortGame,
    StatsStore,
)
from core.i18n import TRANSLATIONS, t


def test_i18n_parity():
    de = set(TRANSLATIONS["de"].keys())
    en = set(TRANSLATIONS["en"].keys())
    assert de == en, f"Mismatch: {de ^ en}"
    for lang in ("de", "en"):
        for k, v in TRANSLATIONS[lang].items():
            assert v.strip(), f"Empty {lang}.{k}"
    assert "Zahlensortieren" in t("menu_numbersort", "de")
    assert "Number Sort" in t("menu_numbersort", "en")


def test_blackjack_ace_and_round():
    assert BlackjackGame.hand_total([11, 11, 9]) == 21
    assert BlackjackGame.hand_total([11, 10]) == 21
    bj = BlackjackGame(balance=2000, seed=42)
    bj.adjust_bet(50)
    assert bj.bet == 100
    st, d = bj.start_round()
    assert st == "start" and bj.in_round
    res, _ = bj.stand()
    assert res in ("win", "lose", "push")
    assert not bj.in_round


def test_number_sort_swap_and_win():
    ns = NumberSortGame(count=3, ascending=True, time_limit=30.0, seed=5)
    # Force known unsorted state [3, 1, 2]
    ns.numbers = [3, 1, 2]
    ns.target = [1, 2, 3]
    ns.cursor = 0
    assert ns.toggle_pick_or_swap()[0] == "picked"
    ns.move(1)
    assert ns.toggle_pick_or_swap()[0] == "swapped"  # [1, 3, 2]
    assert ns.toggle_pick_or_swap()[0] == "picked"
    ns.move(1)
    st, _ = ns.toggle_pick_or_swap()  # [1, 2, 3]
    assert st == "win" and ns.won


def test_guess_number_flow():
    gn = GuessNumberGame(1, 100, 10, seed=9)
    assert gn.submit(0)[0] == "invalid"
    wrong = gn.secret - 1 if gn.secret > 1 else gn.secret + 1
    st, _ = gn.submit(wrong)
    assert st in ("low", "high")
    win_st, d = gn.submit(gn.secret)
    assert win_st == "win" and gn.won and d["tries"] == 2


def test_audio_simon():
    si = AudioSimonGame(seed=3)
    first = si.sequence[0]
    st, d = si.press(first)
    assert st == "round_clear" and si.score == 1 and len(si.sequence) == 2
    wrong_dir = (si.sequence[0] + 1) % 4
    st_w, _ = si.press(wrong_dir)
    assert st_w == "wrong" and not si.running


def test_math_blitz_and_stats(tmp_path):
    mb = MathBlitzGame(time_limit=10.0, seed=7)
    ans = mb.answer
    st, _ = mb.submit(ans)
    assert st == "correct" and mb.score == 1 and mb.streak == 1
    assert mb.update(10.5) == "done"

    store = StatsStore(path=str(tmp_path / "stats.json"))
    store.data["mb_best_score"] = 12
    store.save()
    store2 = StatsStore(path=str(tmp_path / "stats.json"))
    assert store2.data["mb_best_score"] == 12
