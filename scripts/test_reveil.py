"""Diagnostic du mot d'activation « Hey Jarvis » (lecture seule, rien n'est modifie).

Usage : uv run python scripts\\test_reveil.py [index_micro]
Affiche les micros disponibles, puis pendant 30 s le niveau sonore et le score
du mot d'activation. Dis « Hey Jarvis » plusieurs fois : le score doit monter
au-dessus du seuil (0.3 dans ta config).
"""
import sys
import time
from pathlib import Path

import numpy as np
import openwakeword
import sounddevice as sd
from openwakeword.model import Model

TAUX = 16000
BLOC = 1280  # 80 ms

micro = int(sys.argv[1]) if len(sys.argv) > 1 else None

print("=== Micros (entrees) ===")
for i, d in enumerate(sd.query_devices()):
    if d["max_input_channels"] > 0:
        defaut = " <- defaut" if i == sd.default.device[0] else ""
        print(f"  [{i}] {d['name']}  ({int(d['default_samplerate'])} Hz){defaut}")
print(f"Micro teste : {micro if micro is not None else 'defaut du systeme'}\n")

try:
    sd.check_input_settings(device=micro, samplerate=TAUX, channels=1, dtype="float32")
    taux = TAUX
except Exception:
    taux = int(sd.query_devices(micro, "input")["default_samplerate"])
bloc_capture = int(round(BLOC * taux / TAUX))
print(f"Capture a {taux} Hz\n")

modele = Model(wakeword_model_paths=[str(
    Path(openwakeword.__file__).parent / "resources" / "models" / "hey_jarvis_v0.1.onnx")])

def vers_16k(b):
    if taux == TAUX:
        return b
    from math import gcd
    from scipy.signal import resample_poly
    g = gcd(TAUX, taux)
    return resample_poly(b, TAUX // g, taux // g).astype(np.float32)

print("Dis « Hey Jarvis » plusieurs fois pendant 30 s...\n")
meilleur = 0.0
fin = time.time() + 30
with sd.InputStream(samplerate=taux, channels=1, dtype="float32",
                    device=micro, blocksize=bloc_capture) as flux:
    dernier = 0
    while time.time() < fin:
        b, _ = flux.read(bloc_capture)
        b = vers_16k(b.flatten())
        score = max(modele.predict((b * 32767).astype(np.int16)).values())
        meilleur = max(meilleur, score)
        niv = float(np.sqrt(np.mean(b ** 2)))
        if score > 0.1 or time.time() - dernier > 1:
            dernier = time.time()
            barre = "#" * min(40, int(niv * 400))
            marque = "  <== DETECTE" if score >= 0.3 else ""
            print(f"niveau {niv:.4f} {barre:<40} score {score:.2f}{marque}")

print(f"\nMeilleur score obtenu : {meilleur:.2f} (seuil de ta config : 0.3)")
