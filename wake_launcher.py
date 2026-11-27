"""
wake_launcher.py — Lightweight background launcher for JARVIS ("Hey Jarvis").

Listens locally on the microphone ONLY when JARVIS (main.py) is NOT running
(checked via single-instance port 127.0.0.1:47291). While JARVIS is open or in
the System Tray, this launcher releases the microphone completely so it never
competes with main.py.
"""
from __future__ import annotations

import socket
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import sounddevice as sd
import openwakeword
import openwakeword.utils
from openwakeword.model import Model

BASE_DIR = Path(__file__).resolve().parent
MAIN_SCRIPT = BASE_DIR / "main.py"
SAMPLE_RATE = 16000
CHUNK_SAMPLES = 1280  # 80 ms at 16 kHz
THRESHOLD = 0.45
CONSECUTIVE_HITS = 2
INSTANCE_PORT = 47291


def _is_jarvis_running() -> bool:
    """True if main.py is already running (even hidden in the System Tray)."""
    try:
        with socket.create_connection(("127.0.0.1", INSTANCE_PORT), timeout=0.25):
            return True
    except OSError:
        return False


def main() -> None:
    oww = Model(wakeword_models=["hey_jarvis"], inference_framework="onnx")
    last_trigger = 0.0

    while True:
        # Never hold the microphone while main.py is alive (tray or window).
        if _is_jarvis_running():
            time.sleep(2.0)
            continue

        try:
            with sd.InputStream(
                samplerate=SAMPLE_RATE,
                channels=1,
                dtype="int16",
                blocksize=CHUNK_SAMPLES,
            ) as stream:
                oww.reset()
                check_counter = 0
                hits = 0
                while True:
                    check_counter += 1
                    if check_counter >= 25:  # every ~2 seconds
                        check_counter = 0
                        if _is_jarvis_running():
                            break  # exit `with` to close mic stream immediately

                    audio, _ = stream.read(CHUNK_SAMPLES)
                    pcm = np.frombuffer(audio, dtype=np.int16).copy()
                    peak = int(np.max(np.abs(pcm))) if pcm.size else 0
                    if 250 < peak < 5000:
                        gain = min(4.0, 6000.0 / peak)
                        pcm = np.clip(pcm.astype(np.float32) * gain, -32768, 32767).astype(np.int16)

                    preds = oww.predict(pcm)
                    score = max((float(v) for k, v in preds.items() if "jarvis" in k.lower()), default=0.0)
                    if score >= THRESHOLD:
                        hits += 1
                    else:
                        hits = 0
                    now = time.monotonic()
                    if hits >= CONSECUTIVE_HITS and (now - last_trigger) > 4.0:
                        hits = 0
                        last_trigger = now
                        subprocess.Popen([sys.executable, str(MAIN_SCRIPT)], cwd=str(BASE_DIR))
                        oww.reset()
                        time.sleep(4.0)
                        break
        except Exception:
            time.sleep(2.0)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
