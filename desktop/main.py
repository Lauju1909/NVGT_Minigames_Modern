"""NVGT Minigames Modern - Accessible Desktop Launcher & 5 Games (Windows & Linux, DE/EN)."""

from __future__ import annotations

import argparse
from typing import List, Optional, Tuple

import pygame

from core import __version__
from core.audio import MinigamesAudio
from core.games import (
    AudioSimonGame,
    BlackjackGame,
    GuessNumberGame,
    MathBlitzGame,
    NumberSortGame,
    StatsStore,
)
from core.i18n import t
from core.lang_detect import resolve_language
from core.tts import DesktopTTS
from core.updater import check_for_updates, download_and_apply_update


WINDOW_W = 920
WINDOW_H = 500


class NVGTMinigamesApp:
    def __init__(self, headless: bool = False) -> None:
        self.headless = headless
        self.store = StatsStore()
        self.lang_pref = str(self.store.data.get("language", "auto"))
        self.lang = resolve_language(self.lang_pref)
        self.tts = DesktopTTS(lang=self.lang, silent=headless)
        self.audio = MinigamesAudio(enabled=not headless)

        self.screen_name = "launcher"
        self.idx = 0
        self.last_msg = ""
        self.running = True
        self.text_buf = ""

        # Active game instances
        self.bj: Optional[BlackjackGame] = None
        self.ns: Optional[NumberSortGame] = None
        self.gn: Optional[GuessNumberGame] = None
        self.si: Optional[AudioSimonGame] = None
        self.mb: Optional[MathBlitzGame] = None

        # Simon playback queue
        self._si_playing = False
        self._si_play_idx = 0
        self._si_timer = 0.0
        self._pending_update: dict | None = None

        self.screen = None
        self.font_lg = None
        self.font_md = None
        self.font_sm = None

        if not self.headless:
            pygame.init()
            pygame.display.set_caption(t("app_title", self.lang))
            self.screen = pygame.display.set_mode((WINDOW_W, WINDOW_H))
            self.font_lg = pygame.font.SysFont("segoeui,arial,dejavusans", 26, bold=True)
            self.font_md = pygame.font.SysFont("segoeui,arial,dejavusans", 20)
            self.font_sm = pygame.font.SysFont("segoeui,arial,dejavusans", 15)

    def _say(self, text: str, interrupt: bool = True) -> None:
        self.last_msg = text
        self.tts.speak(text, interrupt=interrupt)

    def _toggle_lang(self) -> None:
        self.lang = "en" if self.lang == "de" else "de"
        self.store.data["language"] = self.lang
        self.store.save()
        self.tts.set_language(self.lang)
        if not self.headless:
            pygame.display.set_caption(t("app_title", self.lang))
        self._say(t("lang_switched", self.lang))

    def _launcher_items(self) -> List[Tuple[str, str]]:
        return [
            ("blackjack", t("menu_blackjack", self.lang)),
            ("numbersort", t("menu_numbersort", self.lang)),
            ("guess", t("menu_guess", self.lang)),
            ("simon", t("menu_simon", self.lang)),
            ("math", t("menu_math", self.lang)),
            ("docs", t("menu_docs", self.lang)),
            ("stats", t("menu_stats", self.lang)),
            ("lang", t("menu_language", self.lang)),
            ("update", t("menu_update", self.lang, version=__version__)),
            ("exit", t("menu_exit", self.lang)),
        ]

    def _ns_items(self) -> List[Tuple[str, str]]:
        return [
            ("easy", t("ns_easy_asc", self.lang)),
            ("med", t("ns_med_asc", self.lang)),
            ("hard", t("ns_hard_desc", self.lang)),
            ("back", t("back", self.lang)),
        ]

    def _gn_items(self) -> List[Tuple[str, str]]:
        return [
            ("easy", t("gn_easy", self.lang)),
            ("classic", t("gn_classic", self.lang)),
            ("hard", t("gn_hard", self.lang)),
            ("back", t("back", self.lang)),
        ]

    def _enter_launcher(self) -> None:
        self.screen_name = "launcher"
        self.idx = 0
        self.text_buf = ""
        self.audio.play("menu/menuopen")
        items = self._launcher_items()
        self._say(f"{t('launcher_intro', self.lang)} {items[0][1]}")

    def _start_simon_playback(self) -> None:
        self._si_playing = True
        self._si_play_idx = 0
        self._si_timer = 0.6

    def _handle_key(self, event: pygame.event.Event) -> None:
        key = event.key
        if key == pygame.K_l and self.screen_name in ("launcher", "ns_menu", "gn_menu", "docs", "stats"):
            self._toggle_lang()
            return

        if self.screen_name in ("launcher", "ns_menu", "gn_menu"):
            items = self._launcher_items() if self.screen_name == "launcher" else (
                self._ns_items() if self.screen_name == "ns_menu" else self._gn_items()
            )
            if key == pygame.K_UP:
                if self.idx > 0:
                    self.idx -= 1
                    self.audio.play("menu/menumove")
                else:
                    self.audio.play("menu/menuedge")
                self._say(items[self.idx][1])
            elif key == pygame.K_DOWN:
                if self.idx < len(items) - 1:
                    self.idx += 1
                    self.audio.play("menu/menumove")
                else:
                    self.audio.play("menu/menuedge")
                self._say(items[self.idx][1])
            elif key == pygame.K_ESCAPE:
                if self.screen_name == "launcher":
                    self._say(t("goodbye", self.lang))
                    self.running = False
                else:
                    self._enter_launcher()
            elif key in (pygame.K_RETURN, pygame.K_SPACE):
                self.audio.play("menu/menuclick")
                self._activate_menu(items[self.idx][0])
            return

        if self.screen_name == "update_confirm":
            if key in (pygame.K_RETURN, pygame.K_SPACE) and self._pending_update:
                ver = str(self._pending_update.get("version", ""))
                self._say(t("upd_downloading", self.lang, version=ver))
                ok, info = download_and_apply_update(
                    str(self._pending_update["download_url"]),
                    self._pending_update.get("sha256"),
                )
                self._pending_update = None
                self.screen_name = "result"
                self._say(t("upd_done", self.lang, path=info) if ok else t("upd_error", self.lang, err=info))
            elif key == pygame.K_ESCAPE:
                self._pending_update = None
                self._enter_launcher()
            return

        if self.screen_name in ("docs", "stats", "result"):
            if key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                self._enter_launcher()
            return

        if self.screen_name == "blackjack":
            self._handle_bj_key(key)
        elif self.screen_name == "numbersort":
            self._handle_ns_key(key)
        elif self.screen_name == "guess":
            self._handle_gn_key(event)
        elif self.screen_name == "simon":
            self._handle_si_key(key)
        elif self.screen_name == "math":
            self._handle_mb_key(event)

    def _activate_menu(self, action: str) -> None:
        if action == "back":
            self._enter_launcher()
            return
        if self.screen_name == "launcher":
            if action == "blackjack":
                self.bj = BlackjackGame(balance=int(self.store.data["bj_money"]))
                self.screen_name = "blackjack"
                self._say(t("bj_intro", self.lang, money=self.bj.balance, bet=self.bj.bet))
            elif action == "numbersort":
                self.screen_name = "ns_menu"
                self.idx = 0
                self._say(f"{t('ns_menu', self.lang)} {self._ns_items()[0][1]}")
            elif action == "guess":
                self.screen_name = "gn_menu"
                self.idx = 0
                self._say(f"{t('gn_menu', self.lang)} {self._gn_items()[0][1]}")
            elif action == "simon":
                self.si = AudioSimonGame()
                self.screen_name = "simon"
                self._say(t("si_start", self.lang))
                self._start_simon_playback()
            elif action == "math":
                self.mb = MathBlitzGame()
                self.text_buf = ""
                self.screen_name = "math"
                self._say(f"{t('mb_start', self.lang)} {t('mb_question', self.lang, expr=self.mb.expr)}")
            elif action == "docs":
                self.screen_name = "docs"
                self._say(t("docs_text", self.lang))
            elif action == "stats":
                self.screen_name = "stats"
                d = self.store.data
                self._say(
                    t(
                        "stats_text",
                        self.lang,
                        bj_wins=d["bj_wins"],
                        bj_losses=d["bj_losses"],
                        bj_money=d["bj_money"],
                        ns_best=d["ns_best_sec"],
                        gn_wins=d["gn_wins"],
                        si_best=d["si_best_round"],
                        mb_best=d["mb_best_score"],
                    )
                )
            elif action == "lang":
                self._toggle_lang()
            elif action == "update":
                self._say(t("upd_checking", self.lang))
                res = check_for_updates(__version__)
                if res.get("error"):
                    self.screen_name = "result"
                    self._say(t("upd_error", self.lang, err=res["error"]))
                elif res.get("update_available"):
                    self._pending_update = res
                    self.screen_name = "update_confirm"
                    self._say(t("upd_available", self.lang, version=res["version"]))
                else:
                    self.screen_name = "result"
                    self._say(t("upd_uptodate", self.lang, version=__version__))
            elif action == "exit":
                self._say(t("goodbye", self.lang))
                self.running = False
        elif self.screen_name == "ns_menu":
            cfg = {"easy": (5, True, 45.0), "med": (7, True, 60.0), "hard": (9, False, 75.0)}[action]
            self.ns = NumberSortGame(*cfg)
            self.screen_name = "numbersort"
            self._say(
                t(
                    "ns_start",
                    self.lang,
                    count=cfg[0],
                    order=t("ns_asc" if cfg[1] else "ns_desc", self.lang),
                    sec=int(cfg[2]),
                    val=self.ns.numbers[0],
                )
            )
        elif self.screen_name == "gn_menu":
            cfg = {"easy": (1, 50, 8), "classic": (1, 100, 10), "hard": (1, 500, 12)}[action]
            self.gn = GuessNumberGame(*cfg)
            self.text_buf = ""
            self.screen_name = "guess"
            self._say(t("gn_start", self.lang, lo=cfg[0], hi=cfg[1], max_tries=cfg[2]))

    def _handle_bj_key(self, key: int) -> None:
        if not self.bj:
            return
        if key == pygame.K_ESCAPE:
            self.store.data["bj_money"] = self.bj.balance
            self.store.save()
            self._enter_launcher()
            return
        if not self.bj.in_round:
            if key == pygame.K_UP:
                self.bj.adjust_bet(25)
                self.audio.play("blackjack/bet_changed")
                self._say(t("bj_bet", self.lang, bet=self.bj.bet, money=self.bj.balance))
            elif key == pygame.K_DOWN:
                self.bj.adjust_bet(-25)
                self.audio.play("blackjack/bet_changed")
                self._say(t("bj_bet", self.lang, bet=self.bj.bet, money=self.bj.balance))
            elif key in (pygame.K_n, pygame.K_RETURN, pygame.K_SPACE):
                _, d = self.bj.start_round()
                self.audio.play("blackjack/cards_shuffle")
                msg = t("bj_round_start", self.lang, **d)
                if d["blackjack"]:
                    self.audio.play("blackjack/got21")
                    msg = f"{t('bj_21', self.lang)} {msg}"
                self._say(msg)
            return

        if key == pygame.K_h:
            st, d = self.bj.hit()
            if st == "bust":
                self.audio.play("blackjack/bust")
                self.store.data["bj_losses"] = int(self.store.data["bj_losses"]) + 1
                self.store.data["bj_money"] = self.bj.balance
                self.store.save()
                self._say(t("bj_bust", self.lang, **d))
            else:
                self.audio.play("blackjack/card_take")
                msg = t("bj_hit", self.lang, card=d["card"], ptot=d["ptot"])
                if d.get("is_21"):
                    self.audio.play("blackjack/got21")
                    msg = f"{msg} {t('bj_21', self.lang)}"
                self._say(msg)
        elif key == pygame.K_s:
            self.audio.play("blackjack/stand")
            st, d = self.bj.stand()
            self._finish_bj(st, d)
        elif key == pygame.K_d:
            st, d = self.bj.double_down()
            self._finish_bj(st, d)
        elif key == pygame.K_c:
            self._say(
                t(
                    "bj_cards",
                    self.lang,
                    pcards=", ".join(map(str, self.bj.player)),
                    ptot=self.bj.hand_total(self.bj.player),
                    dshow=self.bj.dealer[0],
                    money=self.bj.balance,
                    bet=self.bj.bet,
                )
            )

    def _finish_bj(self, st: str, d: dict) -> None:
        if not self.bj:
            return
        if st == "win":
            self.audio.play("blackjack/win")
            self.store.data["bj_wins"] = int(self.store.data["bj_wins"]) + 1
            self._say(t("bj_win", self.lang, **d))
        elif st == "lose":
            self.audio.play("blackjack/lose")
            self.store.data["bj_losses"] = int(self.store.data["bj_losses"]) + 1
            self._say(t("bj_lose", self.lang, **d))
        elif st == "bust":
            self.audio.play("blackjack/bust")
            self.store.data["bj_losses"] = int(self.store.data["bj_losses"]) + 1
            self._say(t("bj_bust", self.lang, **d))
        else:
            self.audio.play("blackjack/push")
            self.store.data["bj_draws"] = int(self.store.data["bj_draws"]) + 1
            self._say(t("bj_push", self.lang, **d))
        self.store.data["bj_money"] = self.bj.balance
        self.store.save()

    def _handle_ns_key(self, key: int) -> None:
        if not self.ns:
            return
        if key == pygame.K_ESCAPE:
            self._enter_launcher()
        elif key == pygame.K_LEFT:
            moved, val = self.ns.move(-1)
            self.audio.play("number_sort/numbermove" if moved else "menu/menuedge")
            self._say(str(val))
        elif key == pygame.K_RIGHT:
            moved, val = self.ns.move(1)
            self.audio.play("number_sort/numbermove" if moved else "menu/menuedge")
            self._say(str(val))
        elif key == pygame.K_t:
            self._say(t("ns_time", self.lang, sec=int(round(self.ns.remaining))))
        elif key in (pygame.K_SPACE, pygame.K_RETURN):
            st, d = self.ns.toggle_pick_or_swap()
            if st == "picked":
                self.audio.play("menu/menuclick")
                self._say(t("ns_picked", self.lang, **d))
            elif st == "putdown":
                self.audio.play("number_sort/movecancel")
                self._say(t("ns_putdown", self.lang, **d))
            elif st == "swapped":
                self.audio.play("number_sort/movecomplete")
                self._say(t("ns_swapped", self.lang, **d))
            elif st == "win":
                self.audio.play("number_sort/sorted")
                best = float(self.store.data.get("ns_best_sec", 0.0))
                if best == 0.0 or d["sec"] < best:
                    self.store.data["ns_best_sec"] = d["sec"]
                    self.store.save()
                self.screen_name = "result"
                self._say(t("ns_win", self.lang, sec=d["sec"]))

    def _handle_gn_key(self, event: pygame.event.Event) -> None:
        if not self.gn:
            return
        if event.key == pygame.K_ESCAPE:
            self._enter_launcher()
        elif event.key == pygame.K_BACKSPACE:
            self.text_buf = self.text_buf[:-1]
            self._say(self.text_buf or "0")
        elif event.unicode and event.unicode.isdigit():
            self.text_buf += event.unicode
            self._say(self.text_buf)
        elif event.key == pygame.K_UP:
            val = int(self.text_buf or self.gn.lo)
            self.text_buf = str(min(self.gn.hi, val + 1))
            self._say(self.text_buf)
        elif event.key == pygame.K_DOWN:
            val = int(self.text_buf or self.gn.lo)
            self.text_buf = str(max(self.gn.lo, val - 1))
            self._say(self.text_buf)
        elif event.key == pygame.K_RETURN and self.text_buf:
            val = int(self.text_buf)
            self.text_buf = ""
            st, d = self.gn.submit(val)
            if st == "win":
                self.audio.play("blackjack/win")
                self.store.data["gn_wins"] = int(self.store.data["gn_wins"]) + 1
                self.store.save()
                self.screen_name = "result"
                self._say(t("gn_win", self.lang, **d))
            elif st == "lose":
                self.audio.play("number_sort/fail")
                self.screen_name = "result"
                self._say(t("gn_lose", self.lang, **d))
            elif st in ("low", "high"):
                self.audio.play("guess_hot" if d["hot"] else "guess_cold")
                msg = t(f"gn_{st}", self.lang, **d)
                if d["hot"]:
                    msg = f"{msg} {t('gn_hot', self.lang)}"
                self._say(msg)
            else:
                self.audio.play("menu/menuedge")
                self._say(t("gn_invalid", self.lang, **d))

    def _handle_si_key(self, key: int) -> None:
        if not self.si:
            return
        if key == pygame.K_ESCAPE:
            self._enter_launcher()
            return
        if self._si_playing:
            return
        dmap = {pygame.K_LEFT: 0, pygame.K_UP: 1, pygame.K_RIGHT: 2, pygame.K_DOWN: 3}
        if key not in dmap:
            return
        direction = dmap[key]
        self.audio.play_simon(direction)
        st, d = self.si.press(direction)
        if st == "wrong":
            self.audio.play("simon_fail")
            if self.si.score > int(self.store.data.get("si_best_round", 0)):
                self.store.data["si_best_round"] = self.si.score
                self.store.save()
            self.screen_name = "result"
            self._say(t("si_wrong", self.lang, **d))
        elif st == "round_clear":
            self._say(t("si_listen", self.lang, round=d["round"]))
            self._start_simon_playback()

    def _handle_mb_key(self, event: pygame.event.Event) -> None:
        if not self.mb:
            return
        if event.key == pygame.K_ESCAPE:
            self._enter_launcher()
        elif event.key == pygame.K_r:
            self._say(t("mb_question", self.lang, expr=self.mb.expr))
        elif event.key == pygame.K_BACKSPACE:
            self.text_buf = self.text_buf[:-1]
        elif event.unicode and event.unicode.isdigit():
            self.text_buf += event.unicode
        elif event.key == pygame.K_RETURN and self.text_buf:
            val = int(self.text_buf)
            self.text_buf = ""
            st, d = self.mb.submit(val)
            if st == "correct":
                self.audio.play("math_ok")
                self._say(f"{t('mb_correct', self.lang, **d)} {t('mb_question', self.lang, expr=d['expr'])}")
            else:
                self.audio.play("math_bad")
                self._say(f"{t('mb_wrong', self.lang, **d)} {t('mb_question', self.lang, expr=d['expr'])}")

    def _update(self, dt: float) -> None:
        if self.screen_name == "numbersort" and self.ns:
            if self.ns.update(dt) == "fail":
                self.audio.play("number_sort/fail")
                self.screen_name = "result"
                self._say(t("ns_fail", self.lang))
        elif self.screen_name == "simon" and self.si and self._si_playing:
            self._si_timer -= dt
            if self._si_timer <= 0:
                if self._si_play_idx < len(self.si.sequence):
                    direction = self.si.sequence[self._si_play_idx]
                    self.audio.play_simon(direction)
                    self._si_play_idx += 1
                    self._si_timer = 0.55
                else:
                    self._si_playing = False
                    self._say(t("si_your_turn", self.lang))
        elif self.screen_name == "math" and self.mb:
            if self.mb.update(dt) == "done":
                self.audio.play("number_sort/sorted")
                if self.mb.score > int(self.store.data.get("mb_best_score", 0)):
                    self.store.data["mb_best_score"] = self.mb.score
                    self.store.save()
                self.screen_name = "result"
                self._say(t("mb_done", self.lang, score=self.mb.score, best_streak=self.mb.best_streak))

    def _draw(self) -> None:
        if self.headless or not self.screen:
            return
        self.screen.fill((14, 15, 26))
        self.screen.blit(self.font_lg.render(f"{t('app_title', self.lang)} v{__version__}", True, (165, 200, 255)), (24, 18))

        if self.screen_name in ("launcher", "ns_menu", "gn_menu"):
            items = self._launcher_items() if self.screen_name == "launcher" else (
                self._ns_items() if self.screen_name == "ns_menu" else self._gn_items()
            )
            y = 78
            for i, (_, lbl) in enumerate(items):
                sel = i == self.idx
                if sel:
                    pygame.draw.rect(self.screen, (36, 42, 74), (20, y - 4, WINDOW_W - 40, 34), border_radius=6)
                col = (255, 238, 120) if sel else (215, 222, 236)
                self.screen.blit(self.font_md.render(("▶ " if sel else "   ") + lbl, True, col), (28, y))
                y += 38
        else:
            extra = ""
            if self.screen_name == "numbersort" and self.ns:
                extra = f"List: {self.ns.numbers}  |  Cursor: {self.ns.cursor + 1}  |  Time: {int(self.ns.remaining)}s"
            elif self.screen_name == "math" and self.mb:
                extra = f"{self.mb.expr} = {self.text_buf}   |   Score: {self.mb.score}   |   Time: {int(self.mb.remaining)}s"
            elif self.screen_name == "guess" and self.gn:
                extra = f"Input: {self.text_buf}   |   Tries: {self.gn.tries}/{self.gn.max_tries}"
            elif self.screen_name == "blackjack" and self.bj:
                extra = f"Balance: ${self.bj.balance}  |  Bet: ${self.bj.bet}  |  Player: {self.bj.player}"
            if extra:
                self.screen.blit(self.font_md.render(extra, True, (130, 240, 195)), (24, 90))

        self.screen.blit(self.font_sm.render(self.last_msg[:110], True, (175, 215, 240)), (24, WINDOW_H - 36))
        pygame.display.flip()

    def run(self) -> int:
        if self.headless:
            self._enter_launcher()
            bj = BlackjackGame(seed=1)
            bj.start_round()
            bj.stand()
            ns = NumberSortGame(count=4, seed=1)
            ns.toggle_pick_or_swap()
            gn = GuessNumberGame(seed=1)
            gn.submit(gn.secret)
            self.shutdown()
            return 0

        clock = pygame.time.Clock()
        self._enter_launcher()
        while self.running:
            dt = min(0.05, clock.tick(60) / 1000.0)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F4 and (event.mod & pygame.KMOD_ALT):
                        self.running = False
                    else:
                        self._handle_key(event)
            self._update(dt)
            self._draw()

        self.shutdown()
        return 0

    def shutdown(self) -> None:
        self.audio.shutdown()
        self.tts.shutdown()
        if not self.headless:
            pygame.quit()


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="NVGT Minigames Modern")
    parser.add_argument("--smoke-test", action="store_true")
    args = parser.parse_args(argv)
    app = NVGTMinigamesApp(headless=args.smoke_test)
    rc = app.run()
    if args.smoke_test:
        print(f"SMOKE_TEST_OK NVGTMinigamesModern v{__version__}")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
