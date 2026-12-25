# sons próprios do LOROTA, afinados em Fá maior (mesmo tom das trilhas), curtos e macios
import numpy as np, wave
SR = 44100; OUT = "../../../../assets/sfx/"
def env(n, a=.004, d=.25): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def mar(f, dur=.6, d=.16):
    n = int(dur * SR); t = np.arange(n) / SR; return (np.sin(2*np.pi*f*t) * env(n, .003, d) + .28*np.sin(2*np.pi*4*f*t) * env(n, .002, d*.28) + .10*np.sin(2*np.pi*9.2*f*t) * env(n, .001, .02))
def junta(ev, dur):
    o = np.zeros(int(dur * SR)); 
    for t, x, g in ev: i = int(t * SR); m = min(len(x), len(o) - i); o[i:i+m] += x[:m] * g
    return o
def sala(x, g=.16):
    o = np.r_[x, np.zeros(int(.25*SR))]
    for dl, k in ((.029, 1), (.047, .7), (.083, .45), (.127, .3)): i = int(dl*SR); o[i:i+len(x)] += x[:len(o)-i] * g * k
    return o
def slide(f0, f1, dur, vib=0, curva=1.):
    n = int(dur*SR); u = np.linspace(0, 1, n) ** curva; f = f0 * (f1/f0) ** u * (1 + vib*np.sin(2*np.pi*13*np.arange(n)/SR)); ph = 2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph) + .15*np.sin(2*ph)) * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (SR*.02))
def salva(nome, x):
    x = x / np.abs(x).max() * .8; w = wave.open(OUT + nome + ".wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close(); print(nome, round(len(x)/SR, 2))
N = dict(F4=349.23, G4=392., A4=440., C5=523.25, D5=587.33, F5=698.46, G5=783.99, A5=880., C6=1046.5, F6=1396.9)
for j, ns in enumerate((("F4","A4","C5","F5"), ("A4","C5","F5","A5"), ("C5","F5","A5","C6"))): salva(f"lorota_verdade_{j+1}", sala(junta([(.075*i, mar(N[n], .7, .2), 1) for i, n in enumerate(ns)], .95)))
for j, (a, b) in enumerate(((330, 880), (294, 784), (392, 1047))):
    boing = slide(b*.55, b*.22, .38, .10, .6) * np.exp(-np.linspace(0, 3, int(.38*SR)))
    salva(f"lorota_nariz_{j+1}", sala(junta([(0, slide(a, b, .42, 0, 1.4), .55), (.44, boing, .8), (.44, mar(N["F4"]/2, .5, .14), .8)], .9), .08))
for j, n in enumerate(("C5","D5","F5","G5","A5")): salva(f"lorota_tempo_{j+1}", mar(N[n], .28, .07))
salva("lorota_bolha", junta([(0, slide(420, 980, .07) , 1)], .10)); salva("lorota_bipe", junta([(0, slide(700, 1050, .06), .6), (.09, slide(1050, 1400, .07), .6)], .2))
salva("lorota_vinheta", sala(junta([(0, mar(N["C5"], .5, .15), .8), (.11, mar(N["F5"], .5, .15), .8), (.22, mar(N["A5"], .5, .15), .8), (.37, mar(N["C6"], .9, .3), 1), (.37, mar(N["F5"], .9, .3), .7), (.37, mar(N["F4"]/2, .9, .3), .8)], 1.3)))
r = np.random.default_rng(3); n = int(.42*SR); z = np.convolve(r.normal(size=n), np.ones(26)/26, "same") * np.sin(np.linspace(0, np.pi, n))**2; salva("lorota_vento", z)
