/* Pure JS Game Engines for NVGT Minigames Modern (100% parity with Desktop) */
(function (root) {
  class BlackjackGame {
    constructor(balance = 2000, rng = Math.random) {
      this.rng = rng;
      this.balance = Math.max(10, balance);
      this.bet = Math.min(50, this.balance);
      this.deck = [];
      this.player = [];
      this.dealer = [];
      this.inRound = false;
    }
    static handTotal(cards) {
      let tot = cards.reduce((a, b) => a + b, 0);
      let aces = cards.filter((c) => c === 11).length;
      while (tot > 21 && aces > 0) { tot -= 10; aces--; }
      return tot;
    }
    adjustBet(delta) {
      if (this.inRound) return this.bet;
      this.bet = Math.max(10, Math.min(this.balance, this.bet + delta));
      return this.bet;
    }
    _newDeck() {
      const vals = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11];
      this.deck = [...vals, ...vals, ...vals, ...vals];
      for (let i = this.deck.length - 1; i > 0; i--) {
        const j = Math.floor(this.rng() * (i + 1));
        [this.deck[i], this.deck[j]] = [this.deck[j], this.deck[i]];
      }
    }
    startRound() {
      if (this.balance < 10) { this.balance = 2000; this.bet = 50; }
      this.bet = Math.min(this.bet, this.balance);
      this._newDeck();
      this.player = [this.deck.pop(), this.deck.pop()];
      this.dealer = [this.deck.pop(), this.deck.pop()];
      this.inRound = true;
      return { pcards: this.player.join(", "), ptot: BlackjackGame.handTotal(this.player), dshow: this.dealer[0], bet: this.bet };
    }
    hit() {
      if (!this.inRound) return { status: "idle" };
      const card = this.deck.pop();
      this.player.push(card);
      const ptot = BlackjackGame.handTotal(this.player);
      if (ptot > 21) {
        this.balance = Math.max(0, this.balance - this.bet);
        this.inRound = false;
        return { status: "bust", card, ptot, bet: this.bet, money: this.balance };
      }
      return { status: "hit", card, ptot };
    }
    doubleDown() {
      if (!this.inRound || this.player.length !== 2 || this.balance < this.bet * 2) return this.hit();
      this.bet *= 2;
      const h = this.hit();
      if (h.status === "bust") return h;
      return this.stand();
    }
    stand() {
      if (!this.inRound) return { status: "idle" };
      while (BlackjackGame.handTotal(this.dealer) < 17) this.dealer.push(this.deck.pop());
      const ptot = BlackjackGame.handTotal(this.player);
      const dtot = BlackjackGame.handTotal(this.dealer);
      this.inRound = false;
      if (dtot > 21 || ptot > dtot) { this.balance += this.bet; return { status: "win", ptot, dtot, bet: this.bet, money: this.balance }; }
      if (dtot > ptot) { this.balance = Math.max(0, this.balance - this.bet); return { status: "lose", ptot, dtot, bet: this.bet, money: this.balance }; }
      return { status: "push", ptot, dtot, bet: this.bet, money: this.balance };
    }
  }

  class NumberSortGame {
    constructor(count = 5, ascending = true, timeLimit = 45, rng = Math.random) {
      this.rng = rng;
      this.count = count;
      this.ascending = ascending;
      this.timeLimit = timeLimit;
      this.elapsed = 0;
      this.cursor = 0;
      this.pickedIdx = null;
      this.running = true;
      this.won = false;
      const pool = Array.from({ length: Math.max(30, count * 6) }, (_, i) => i + 1);
      for (let i = pool.length - 1; i > 0; i--) {
        const j = Math.floor(this.rng() * (i + 1));
        [pool[i], pool[j]] = [pool[j], pool[i]];
      }
      this.numbers = pool.slice(0, count);
      this.target = [...this.numbers].sort((a, b) => (ascending ? a - b : b - a));
      if (this.numbers.every((v, i) => v === this.target[i])) {
        [this.numbers[0], this.numbers[count - 1]] = [this.numbers[count - 1], this.numbers[0]];
      }
    }
    get remaining() { return Math.max(0, this.timeLimit - this.elapsed); }
    move(delta) {
      const nxt = this.cursor + (delta < 0 ? -1 : 1);
      if (nxt < 0 || nxt >= this.numbers.length) return { moved: false, val: this.numbers[this.cursor] };
      this.cursor = nxt;
      return { moved: true, val: this.numbers[this.cursor] };
    }
    toggleSwap() {
      if (!this.running) return { status: "done" };
      if (this.pickedIdx === null) {
        this.pickedIdx = this.cursor;
        return { status: "picked", val: this.numbers[this.cursor], pos: this.cursor + 1 };
      }
      if (this.pickedIdx === this.cursor) {
        const val = this.numbers[this.cursor];
        this.pickedIdx = null;
        return { status: "putdown", val, pos: this.cursor + 1 };
      }
      const a = this.pickedIdx, b = this.cursor;
      [this.numbers[a], this.numbers[b]] = [this.numbers[b], this.numbers[a]];
      this.pickedIdx = null;
      if (this.numbers.every((v, i) => v === this.target[i])) {
        this.running = false;
        this.won = true;
        return { status: "win", sec: Math.round(this.elapsed * 10) / 10 };
      }
      return { status: "swapped", val: this.numbers[this.cursor], pos: this.cursor + 1 };
    }
    update(dt) {
      if (!this.running || dt <= 0) return null;
      this.elapsed += dt;
      if (this.elapsed >= this.timeLimit) { this.running = false; this.won = false; return "fail"; }
      return null;
    }
  }

  class GuessNumberGame {
    constructor(lo = 1, hi = 100, maxTries = 10, rng = Math.random) {
      this.lo = lo; this.hi = hi; this.maxTries = maxTries;
      this.secret = lo + Math.floor(rng() * (hi - lo + 1));
      this.tries = 0; this.running = true; this.won = false;
    }
    submit(guess) {
      if (!this.running) return { status: "done" };
      if (!Number.isInteger(guess) || guess < this.lo || guess > this.hi) return { status: "invalid", lo: this.lo, hi: this.hi };
      this.tries++;
      if (guess === this.secret) { this.running = false; this.won = true; return { status: "win", secret: this.secret, tries: this.tries }; }
      if (this.tries >= this.maxTries) { this.running = false; this.won = false; return { status: "lose", secret: this.secret, tries: this.tries }; }
      const hot = Math.abs(guess - this.secret) <= Math.max(3, Math.floor((this.hi - this.lo) / 20));
      return { status: guess < this.secret ? "low" : "high", guess, tries: this.tries, max: this.maxTries, hot };
    }
  }

  class AudioSimonGame {
    constructor(rng = Math.random) {
      this.rng = rng;
      this.sequence = [Math.floor(rng() * 4)];
      this.pos = 0; this.score = 0; this.running = true;
    }
    get round() { return this.sequence.length; }
    press(dir) {
      if (!this.running) return { status: "done" };
      if (dir !== this.sequence[this.pos]) {
        this.running = false;
        return { status: "wrong", round: this.round, score: this.score };
      }
      this.pos++;
      if (this.pos >= this.sequence.length) {
        this.score++;
        this.sequence.push(Math.floor(this.rng() * 4));
        this.pos = 0;
        return { status: "round_clear", round: this.round, score: this.score };
      }
      return { status: "step_ok" };
    }
  }

  class MathBlitzGame {
    constructor(timeLimit = 60, rng = Math.random) {
      this.rng = rng; this.timeLimit = timeLimit; this.elapsed = 0;
      this.score = 0; this.streak = 0; this.bestStreak = 0; this.running = true;
      this.nextQuestion();
    }
    get remaining() { return Math.max(0, this.timeLimit - this.elapsed); }
    nextQuestion() {
      const ops = ["+", "-", "*"];
      const op = ops[Math.floor(this.rng() * 3)];
      let a, b, ans;
      if (op === "+") { a = 4 + Math.floor(this.rng() * 42); b = 4 + Math.floor(this.rng() * 42); ans = a + b; }
      else if (op === "-") { a = 12 + Math.floor(this.rng() * 49); b = 3 + Math.floor(this.rng() * (a - 3)); ans = a - b; }
      else { a = 2 + Math.floor(this.rng() * 11); b = 2 + Math.floor(this.rng() * 11); ans = a * b; }
      this.expr = `${a} ${op} ${b}`;
      this.answer = ans;
    }
    submit(val) {
      if (!this.running) return { status: "done" };
      if (val === this.answer) {
        this.score++; this.streak++; this.bestStreak = Math.max(this.bestStreak, this.streak);
        this.nextQuestion();
        return { status: "correct", score: this.score, streak: this.streak, expr: this.expr };
      }
      const prev = this.answer;
      this.streak = 0;
      this.nextQuestion();
      return { status: "wrong", ans: prev, expr: this.expr };
    }
    update(dt) {
      if (!this.running || dt <= 0) return null;
      this.elapsed += dt;
      if (this.elapsed >= this.timeLimit) { this.running = false; return "done"; }
      return null;
    }
  }

  const api = { BlackjackGame, NumberSortGame, GuessNumberGame, AudioSimonGame, MathBlitzGame };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NVGT_GAMES = api;
})(typeof window !== "undefined" ? window : globalThis);
