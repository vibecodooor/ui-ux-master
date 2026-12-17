"""Bloom. An original 120 BPM instrumental, synthesized directly to stereo PCM."""
import sys
import wave
from pathlib import Path
import numpy as np

RATE = 48000
TWO_PI = 2 * np.pi
rng = np.random.default_rng(42)
mix = np.zeros((80 * RATE, 2))


def clock(seconds):
    return np.arange(round(seconds * RATE)) / RATE


def add(start, signal, pan=0):
    offset = round(start * RATE)
    length = min(len(signal), len(mix) - offset)
    if length <= 0:
        return
    gain = np.sqrt([1 - pan, 1 + pan])
    mix[offset:offset+length] += signal[:length, None] * gain


def tone(start, key, duration, level, pan=0, voice='key'):
    t = clock(duration)
    phase = TWO_PI * 440 * 2 ** ((key - 69) / 12) * t
    if voice == 'bass':
        signal = np.sin(phase) + .29 * np.sin(2 * phase) + .11 * np.sin(3 * phase)
        envelope = (1 - np.exp(-t * 95)) * np.exp(-t * 1.8)
    elif voice == 'bell':
        signal = np.sin(phase + .58 * np.sin(phase * 2.003) * np.exp(-11 * t))
        envelope = (1 - np.exp(-t * 270)) * np.exp(-t * 5.3)
    else:
        signal = .55 * np.sin(phase) + .45 * np.sin(phase * 1.002)
        signal += (.25 * np.sin(2 * phase) + .09 * np.sin(3 * phase)) * np.exp(-t * 5)
        envelope = (1 - np.exp(-t * 66)) * np.exp(-t * 2.1)
    sound = level * signal * envelope * np.clip((duration - t) / .062, 0, 1)
    add(start, sound, pan)
    if voice != 'bass':
        add(start + .1875, sound * .16, -pan)
        add(start + .375, sound * .09, .6 * pan)


def beat(start, strength):
    t = clock(.36)
    phase = TWO_PI * (52 * t + 3.9 * (1 - np.exp(-34 * t)))
    add(start, strength * np.sin(phase) * np.exp(-13 * t) * (1 - np.exp(-800 * t)))


def brush(start, length, gain, pan, rise=False):
    t = clock(length)
    noise = rng.normal(size=len(t))
    if rise:
        noise = np.convolve(noise, np.hanning(26)/12, mode='same')
        env = np.sin(np.pi * t / length) ** 2
    else:
        noise = np.diff(noise, prepend=0)
        env = np.exp(-6 * t / length)
    add(start, noise * env * gain, pan)


def arrange():
    # D major, with a different lead phrase on the return.
    chords = [
        (31, [54, 59, 62, 69]), (33, [52, 57, 61, 71]),
        (35, [54, 57, 62, 66]), (30, [52, 57, 61, 66]),
    ]
    for bar in range(38):
        start = bar * 2
        bass, chord = chords[bar % 4]
        quiet = bar in (1, 2, 7, 8, 13, 17, 21, 22, 23)
        for i, key in enumerate(chord):
            pan = (i - 1.5) * .28
            tone(start + .017 * i, key, 1.85, .079, pan)
            if not quiet:
                tone(start + 1.26 + .009 * i, key, .55, .046, -pan)
        for offset, note, length in [(0, bass, .68), (.76, bass+12, .23), (1.25, bass+7, .45)]:
            if quiet and offset > 0:
                continue
            tone(start + offset, note, length, .162, voice='bass')
        if not quiet:
            for offset in (0, 1, 1.75):
                beat(start + offset, .34 if offset == 0 else .25)
            for offset in (.5, 1.5):
                brush(start+offset, .15, .043, .08)
                brush(start+offset+.019, .13, .036, -.08)
                tone(start+offset, 55, .12, .069)
            for subdivision in range(8):
                offbeat = subdivision % 2
                brush(start + subdivision*.25 + offbeat*.012, .08, .015 + .011 * offbeat, .28)
        if bar in (0, 3, 5, 9, 11, 14, 16, 18, 19, 22, 24, 26, 28, 30, 32, 34, 36):
            motif = [74, 78, 81, 83, 81] if bar % 4 != 3 else [76, 73, 69, 73, 76]
            if bar in (5, 9, 16, 22, 28):
                motif = [81, 78, 76, 73, 69]
            for i, (offset, key) in enumerate(zip((0, .375, .75, 1.25, 1.5), motif)):
                tone(start + offset, key, .88, .082, .32 * (-1)**i, 'bell')
    for start in [4, 14, 22, 29, 39, 45, 47, 54, 60, 66, 69, 72, 76]:
        for pan in (-.48, .48):
            brush(start-.33 + pan*.09, .61, .095, pan, rise=True)
    for start, count in [(3.24, 20), (26.24, 29)]:
        for n in range(count):
            brush(start + n*1.48/count, .036, rng.uniform(.013, .028), rng.uniform(-.35, .35))
    for hit, key in [(8.5, 78), (17.22, 81), (20.22, 74), (23.5, 76),
                     (24.5, 78), (30, 76), (31, 81), (32, 78), (34.75, 74),
                     (35.9, 78), (37, 81), (43, 76), (45.5, 78), (50, 81), (52, 83),
                     (53.75, 86), (56.25, 81), (57.5, 76), (62, 81), (64.5, 78), (69, 83), (70.5, 86), (73, 78)]:
        tone(hit, key, .26, .12, -.15, 'bell')
        tone(hit+.06, key+5, .21, .075, .15, 'bell')
    beat(76, .38)
    tone(76, 38, 2.4, .21, voice='bass')
    for i, key in enumerate([50, 57, 61, 66, 74, 81]):
        tone(76+.07*i, key, 2.55, .117, (i-2.5)*.23)
    tone(76.5, 86, 1.84, .086, voice='bell')


if __name__ == '__main__':
    arrange()
    mix[-RATE:] *= np.linspace(1, 0, RATE)[:, None]
    pcm = np.tanh(mix * 1.65) * 0.88
    with Path(sys.argv[1]).open('xb') as f, wave.open(f, 'wb') as out:
        out.setparams((2, 2, RATE, 0, 'NONE', 'uncompressed'))
        out.writeframes((pcm * 32767).astype('<i2').tobytes())
