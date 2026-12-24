"""Pure deterministic engines for all 5 games in NVGT Minigames Modern."""

from __future__ import annotations

import json
import os
import random
from typing import Dict, List, Optional, Tuple


class StatsStore:
    def __init__(self, path: Optional[str] = None) -> None:
        if path is None:
            base = os.path.join(os.path.expanduser("~"), ".nvgt_minigames_modern")
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "stats.json")
        self.path = path
        self.data = self._load()

    def _default(self) -> Dict[str, object]:
        return {
            "language": "auto",
            "bj_money": 2000,
            "bj_wins": 0,
            "bj_losses": 0,
            "bj_draws": 0,
            "ns_best_sec": 0.0,
            "gn_wins": 0,
            "si_best_round": 0,
            "mb_best_score": 0,
        }

    def _load(self) -> Dict[str, object]:
        if not os.path.exists(self.path):
            return self._default()
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                d = self._default()
                d.update(json.load(f))
                return d
        except Exception:
            return self._default()

    def save(self) -> None:
        os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)


# --- 1. Blackjack (modernized from Harry Min Khant's bj.nvgt) ---
class BlackjackGame:
    def __init__(self, balance: int = 2000, seed: Optional[int] = None) -> None:
        self.rng = random.Random(seed)
        self.balance = max(10, balance)
        self.bet = min(50, self.balance)
        self.deck: List[int] = []
        self.player: List[int] = []
        self.dealer: List[int] = []
        self.in_round = False

    @staticmethod
    def hand_total(cards: List[int]) -> int:
        total = sum(cards)
        aces = cards.count(11)
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return total

    def adjust_bet(self, delta: int) -> int:
        if self.in_round:
            return self.bet
        self.bet = max(10, min(self.balance, self.bet + delta))
        return self.bet

    def _new_deck(self) -> None:
        # Standard 52-card values (2..10, J/Q/K=10, A=11)
        values = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4
        self.rng.shuffle(values)
        self.deck = values

    def start_round(self) -> Tuple[str, Dict[str, object]]:
        if self.balance < 10:
            self.balance = 2000
            self.bet = 50
        self.bet = min(self.bet, self.balance)
        self._new_deck()
        self.player = [self.deck.pop(), self.deck.pop()]
        self.dealer = [self.deck.pop(), self.deck.pop()]
        self.in_round = True
        ptot = self.hand_total(self.player)
        return "start", {
            "pcards": ", ".join(map(str, self.player)),
            "ptot": ptot,
            "dshow": self.dealer[0],
            "bet": self.bet,
            "blackjack": ptot == 21,
        }

    def hit(self) -> Tuple[str, Dict[str, object]]:
        if not self.in_round:
            return "idle", {}
        card = self.deck.pop()
        self.player.append(card)
        ptot = self.hand_total(self.player)
        if ptot > 21:
            self.balance = max(0, self.balance - self.bet)
            self.in_round = False
            return "bust", {"card": card, "ptot": ptot, "bet": self.bet, "money": self.balance}
        return "hit", {"card": card, "ptot": ptot, "is_21": ptot == 21}

    def double_down(self) -> Tuple[str, Dict[str, object]]:
        if not self.in_round or len(self.player) != 2 or self.balance < self.bet * 2:
            return self.hit()
        self.bet *= 2
        status, data = self.hit()
        if status == "bust":
            return "bust", data
        st_res, st_data = self.stand()
        st_data["doubled_card"] = data["card"]
        return st_res, st_data

    def stand(self) -> Tuple[str, Dict[str, object]]:
        if not self.in_round:
            return "idle", {}
        while self.hand_total(self.dealer) < 17:
            self.dealer.append(self.deck.pop())
        ptot = self.hand_total(self.player)
        dtot = self.hand_total(self.dealer)
        self.in_round = False
        if dtot > 21 or ptot > dtot:
            self.balance += self.bet
            return "win", {"ptot": ptot, "dtot": dtot, "bet": self.bet, "money": self.balance}
        if dtot > ptot:
            self.balance = max(0, self.balance - self.bet)
            return "lose", {"ptot": ptot, "dtot": dtot, "bet": self.bet, "money": self.balance}
        return "push", {"ptot": ptot, "dtot": dtot, "bet": self.bet, "money": self.balance}


# --- 2. Number Sort (modernized from Games/number_sort/game.nvgt) ---
class NumberSortGame:
    def __init__(self, count: int = 5, ascending: bool = True, time_limit: float = 45.0, seed: Optional[int] = None) -> None:
        self.rng = random.Random(seed)
        self.count = count
        self.ascending = ascending
        self.time_limit = time_limit
        self.elapsed = 0.0
        self.cursor = 0
        self.picked_idx: Optional[int] = None
        self.running = True
        self.won = False

        nums = self.rng.sample(range(1, max(30, count * 6)), count)
        self.target = sorted(nums, reverse=not ascending)
        self.numbers = list(nums)
        # Ensure not already sorted on start
        if self.numbers == self.target:
            self.numbers[0], self.numbers[-1] = self.numbers[-1], self.numbers[0]

    @property
    def remaining(self) -> float:
        return max(0.0, self.time_limit - self.elapsed)

    def move(self, delta: int) -> Tuple[bool, int]:
        nxt = self.cursor + (-1 if delta < 0 else 1)
        if nxt < 0 or nxt >= len(self.numbers):
            return False, self.numbers[self.cursor]
        self.cursor = nxt
        return True, self.numbers[self.cursor]

    def toggle_pick_or_swap(self) -> Tuple[str, Dict[str, object]]:
        if not self.running:
            return "done", {}
        if self.picked_idx is None:
            self.picked_idx = self.cursor
            return "picked", {"val": self.numbers[self.cursor], "pos": self.cursor + 1}
        if self.picked_idx == self.cursor:
            val = self.numbers[self.cursor]
            self.picked_idx = None
            return "putdown", {"val": val, "pos": self.cursor + 1}
        # Swap
        a, b = self.picked_idx, self.cursor
        self.numbers[a], self.numbers[b] = self.numbers[b], self.numbers[a]
        self.picked_idx = None
        if self.numbers == self.target:
            self.running = False
            self.won = True
            return "win", {"sec": round(self.elapsed, 1)}
        return "swapped", {"val": self.numbers[self.cursor], "pos": self.cursor + 1}

    def update(self, dt: float) -> Optional[str]:
        if not self.running or dt <= 0:
            return None
        self.elapsed += dt
        if self.elapsed >= self.time_limit:
            self.running = False
            self.won = False
            return "fail"
        return None


# --- 3. Guess The Number (modernized from Games/guess_the_number) ---
class GuessNumberGame:
    def __init__(self, lo: int = 1, hi: int = 100, max_tries: int = 10, seed: Optional[int] = None) -> None:
        self.rng = random.Random(seed)
        self.lo = lo
        self.hi = hi
        self.max_tries = max_tries
        self.secret = self.rng.randint(lo, hi)
        self.tries = 0
        self.running = True
        self.won = False

    def submit(self, guess: int) -> Tuple[str, Dict[str, object]]:
        if not self.running:
            return "done", {}
        if guess < self.lo or guess > self.hi:
            return "invalid", {"lo": self.lo, "hi": self.hi}
        self.tries += 1
        if guess == self.secret:
            self.running = False
            self.won = True
            return "win", {"secret": self.secret, "tries": self.tries}
        if self.tries >= self.max_tries:
            self.running = False
            self.won = False
            return "lose", {"secret": self.secret, "tries": self.tries}
        hot = abs(guess - self.secret) <= max(3, (self.hi - self.lo) // 20)
        kind = "low" if guess < self.secret else "high"
        return kind, {"guess": guess, "tries": self.tries, "max_tries": self.max_tries, "hot": hot}


# --- 4. Audio Simon (Bonus Memory Game) ---
class AudioSimonGame:
    def __init__(self, seed: Optional[int] = None) -> None:
        self.rng = random.Random(seed)
        self.sequence: List[int] = [self.rng.randint(0, 3)]
        self.input_pos = 0
        self.score = 0
        self.running = True

    @property
    def round_num(self) -> int:
        return len(self.sequence)

    def press(self, direction: int) -> Tuple[str, Dict[str, object]]:
        if not self.running:
            return "done", {}
        expected = self.sequence[self.input_pos]
        if direction != expected:
            self.running = False
            return "wrong", {"round": self.round_num, "score": self.score}
        self.input_pos += 1
        if self.input_pos >= len(self.sequence):
            self.score += 1
            self.sequence.append(self.rng.randint(0, 3))
            self.input_pos = 0
            return "round_clear", {"round": self.round_num, "score": self.score}
        return "step_ok", {"pos": self.input_pos, "len": len(self.sequence)}


# --- 5. Quick Math Blitz (Bonus Math Game) ---
class MathBlitzGame:
    def __init__(self, time_limit: float = 60.0, seed: Optional[int] = None) -> None:
        self.rng = random.Random(seed)
        self.time_limit = time_limit
        self.elapsed = 0.0
        self.score = 0
        self.streak = 0
        self.best_streak = 0
        self.running = True
        self.expr = ""
        self.answer = 0
        self.next_question()

    @property
    def remaining(self) -> float:
        return max(0.0, self.time_limit - self.elapsed)

    def next_question(self) -> Tuple[str, int]:
        op = self.rng.choice(["+", "-", "*"])
        if op == "+":
            a, b = self.rng.randint(4, 45), self.rng.randint(4, 45)
            ans = a + b
        elif op == "-":
            a = self.rng.randint(12, 60)
            b = self.rng.randint(3, a)
            ans = a - b
        else:
            a, b = self.rng.randint(2, 12), self.rng.randint(2, 12)
            ans = a * b
        self.expr = f"{a} {op} {b}"
        self.answer = ans
        return self.expr, self.answer

    def submit(self, val: int) -> Tuple[str, Dict[str, object]]:
        if not self.running:
            return "done", {}
        if val == self.answer:
            self.score += 1
            self.streak += 1
            self.best_streak = max(self.best_streak, self.streak)
            self.next_question()
            return "correct", {"score": self.score, "streak": self.streak, "expr": self.expr}
        prev_ans = self.answer
        self.streak = 0
        self.next_question()
        return "wrong", {"ans": prev_ans, "expr": self.expr}

    def update(self, dt: float) -> Optional[str]:
        if not self.running or dt <= 0:
            return None
        self.elapsed += dt
        if self.elapsed >= self.time_limit:
            self.running = False
            return "done"
        return None
