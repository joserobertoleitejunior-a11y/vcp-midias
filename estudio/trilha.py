#!/usr/bin/env python3
"""Trilha do estúdio feita em código (sem música de terceiros, sem direito autoral).

    python3 estudio/trilha.py trabalho/roteiro.json trabalho/trilha.wav

Clima de estúdio: pad quente em lá menor, baixo macio, arpejo discreto, batida leve
depois da abertura e efeitos sincronizados com o roteiro (o "fio" que vira moldura,
troca de cena e subida antes da chamada final).
"""
import json, sys, wave
import numpy as np

SR = 44100
BPM = 92
BATIDA = 60 / BPM
COMPASSO = 4 * BATIDA
# Am - F - C - G (notas MIDI)
ACORDES = [[57, 60, 64, 69], [53, 57, 60, 65], [55, 60, 64, 67], [55, 59, 62, 67]]
rng = np.random.default_rng(7)


def hz(m): return 440.0 * 2 ** ((m - 69) / 12)


def env(n, a, r):
    e = np.ones(n)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def soma(dst, ini, sinal):
    i = int(ini * SR)
    if i >= len(dst): return
    f = min(len(dst), i + len(sinal)); dst[i:f] += sinal[:f - i]


def tom(f, dur, harm=(1, .5, .25, .12), det=0.0):
    t = np.arange(int(dur * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * f * (k + 1) * t * (1 + det * (k % 2))) for k, a in enumerate(harm))
    return s / sum(harm)


def main():
    rot = json.load(open(sys.argv[1], encoding='utf-8'))
    dur = float(rot['duracaoTotal'])
    n = int((dur + 0.5) * SR)
    pad, baixo, arp, bat, fx = (np.zeros(n) for _ in range(5))
    t = 0.0; k = 0
    while t < dur:
        ac = ACORDES[k % 4]
        for m in ac:  # pad: duas vozes levemente desafinadas
            for d in (-0.0025, 0.0025):
                soma(pad, t, tom(hz(m) * (1 + d), COMPASSO * 2 + 0.6, (1, .35, .15)) * env(int((COMPASSO * 2 + 0.6) * SR), 0.9, 1.2) * 0.07)
        soma(baixo, t, tom(hz(ac[0] - 12), COMPASSO * 2, (1, .2)) * env(int(COMPASSO * 2 * SR), 0.05, 0.6) * 0.22)
        for j in range(16):  # arpejo em colcheias
            nota = ac[[0, 2, 1, 3][j % 4]] + 12
            s = tom(hz(nota), 0.42, (1, .3, .08)) * np.exp(-np.arange(int(0.42 * SR)) / SR * 9) * 0.06
            soma(arp, t + j * BATIDA / 2, s)
        t += COMPASSO * 2; k += 1
    # batida leve depois da abertura
    b = 3.2
    while b < dur - 1.2:
        tt = np.arange(int(0.35 * SR)) / SR
        bumbo = np.sin(2 * np.pi * (48 + 70 * np.exp(-tt * 28)) * tt) * np.exp(-tt * 9) * 0.32
        soma(bat, b, bumbo)
        if int(round((b - 3.2) / BATIDA)) % 2 == 1:
            ch = rng.standard_normal(int(0.08 * SR)) * np.exp(-np.arange(int(0.08 * SR)) / SR * 60) * 0.035
            soma(bat, b, np.convolve(ch, [1, -0.9], 'same'))
        b += BATIDA
    # efeitos: fio que vira moldura, trocas de cena, subida antes da chamada
    def sopro(ini, d, vol):
        m = int(d * SR); r = rng.standard_normal(m)
        r = np.convolve(r, np.ones(24) / 24, 'same') * np.sin(np.linspace(0, np.pi, m)) ** 2 * vol
        soma(fx, ini, r)
    sopro(2.9, 2.0, 0.5)
    for c in rot['cenas'][1:]:
        tt = np.arange(int(0.25 * SR)) / SR
        soma(fx, c['t0'], np.sin(2 * np.pi * 1760 * tt) * np.exp(-tt * 30) * 0.05)
        if c.get('cta'): sopro(max(0, c['t0'] - 1.2), 1.4, 0.45)
    mix = pad + baixo + arp * (0.6 + 0.4 * (np.arange(n) / SR > 3)) + bat + fx
    mix *= env(n, 0.8, 2.2)
    mix /= max(1e-6, np.abs(mix).max()) / 0.7
    st = np.stack([mix, np.roll(mix, int(0.012 * SR)) * 0.96], axis=1)
    with wave.open(sys.argv[2], 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype('<i2').tobytes())


if __name__ == '__main__':
    main()
