"""Audio Manager for NVGT Minigames Modern (Original MIT .ogg sounds + Procedural Stereo Tones)."""

from __future__ import annotations

import math
import os
import sys
from typing import Dict, Optional

import numpy as np


def _sounds_dir() -> str:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return os.path.join(str(sys._MEIPASS), "assets", "sounds")
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "sounds")


class MinigamesAudio:
    def __init__(self, enabled: bool = True) -> None:
        self.enabled = enabled
        self._pygame = None
        self._sounds: Dict[str, object] = {}
        self._initialized = False
        if enabled:
            self._init()

    def _init(self) -> None:
        try:
            import pygame

            self._pygame = pygame
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
            pygame.mixer.set_num_channels(20)
            self._initialized = True
            self._load_ogg()
            self._build_tones()
        except Exception:
            self._initialized = False

    def _load_ogg(self) -> None:
        root = _sounds_dir()
        if not os.path.isdir(root):
            return
        for dp, _, files in os.walk(root):
            for fn in files:
                if fn.lower().endswith((".ogg", ".wav")):
                    full = os.path.join(dp, fn)
                    rel = os.path.relpath(full, root).replace("\\", "/")
                    key = os.path.splitext(rel)[0]
                    try:
                        self._sounds[key] = self._pygame.mixer.Sound(full)
                    except Exception:
                        pass

    def _tone(self, freq: float, dur: float, vol: float = 0.28, wave: str = "sine", freq_end: Optional[float] = None):
        sr = 44100
        n = max(1, int(sr * dur))
        freqs = np.linspace(freq, freq_end if freq_end is not None else freq, n)
        phase = 2.0 * np.pi * np.cumsum(freqs) / sr
        if wave == "triangle":
            sig = 2.0 * np.abs(2.0 * (phase / (2 * np.pi) % 1.0) - 1.0) - 1.0
        elif wave == "saw":
            sig = 2.0 * (phase / (2 * np.pi) % 1.0) - 1.0
        else:
            sig = np.sin(phase)
        env = np.ones(n)
        f = max(1, int(sr * min(0.015, dur * 0.2)))
        env[:f] = np.linspace(0, 1, f)
        env[-f:] = np.linspace(1, 0, f)
        mono = (sig * env * vol * 32767).astype(np.int16)
        return self._pygame.sndarray.make_sound(np.column_stack((mono, mono)))

    def _build_tones(self) -> None:
        if not self._initialized:
            return
        self._sounds["simon_0"] = self._tone(330.0, 0.28, 0.30, "sine")   # Left (E4)
        self._sounds["simon_1"] = self._tone(587.3, 0.28, 0.30, "sine")   # Up (D5)
        self._sounds["simon_2"] = self._tone(440.0, 0.28, 0.30, "sine")   # Right (A4)
        self._sounds["simon_3"] = self._tone(246.9, 0.28, 0.30, "sine")   # Down (B3)
        self._sounds["simon_fail"] = self._tone(160.0, 0.35, 0.32, "saw", 90.0)
        self._sounds["math_ok"] = self._tone(660.0, 0.14, 0.28, "sine", 990.0)
        self._sounds["math_bad"] = self._tone(220.0, 0.18, 0.28, "triangle", 130.0)
        self._sounds["guess_hot"] = self._tone(880.0, 0.14, 0.25, "sine", 1100.0)
        self._sounds["guess_cold"] = self._tone(300.0, 0.14, 0.25, "triangle", 220.0)

    def play(self, key: str, pan: float = 0.0, volume: float = 0.9) -> None:
        if not self._initialized or key not in self._sounds:
            return
        try:
            ch = self._pygame.mixer.find_channel(True)
            if ch:
                p = max(-1.0, min(1.0, pan))
                angle = (p + 1.0) * (math.pi / 4.0)
                ch.set_volume(math.cos(angle) * volume, math.sin(angle) * volume)
                ch.play(self._sounds[key])
        except Exception:
            pass

    def play_simon(self, direction: int) -> None:
        pans = {0: -0.95, 1: 0.0, 2: 0.95, 3: 0.0}
        self.play(f"simon_{direction}", pan=pans.get(direction, 0.0), volume=0.95)

    def shutdown(self) -> None:
        if self._initialized and self._pygame:
            try:
                self._pygame.mixer.quit()
            except Exception:
                pass
            self._initialized = False
