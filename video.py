"""Motor do Quiz Bíblico: vídeo vertical 1080x1920 com 5 perguntas, 4 alternativas, contagem de 5 s.
A narradora (Kokoro pf_dora) lê tudo o que aparece; o tempo do vídeo segue a fala.
Música e efeitos são sintetizados aqui (originais, sem direitos de terceiros)."""
import hashlib, math, os, re, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
CACHE = os.path.expanduser('~/.cache/quiz')
FONTE = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
F = lambda n: ImageFont.truetype(FONTE, n)
VOZ, VEL = 'pf_dora', 1.1
ORDEM = ['um', 'dois', 'três', 'quatro', 'cinco']
LETRA_FALADA = ['A', 'Bê', 'Cê', 'Dê']
COR_NIVEL = {'FÁCIL': (46, 204, 113), 'MÉDIA': (243, 156, 18), 'DIFÍCIL': (231, 76, 60)}
OURO, BRANCO, ROXO = (255, 205, 60), (255, 255, 255), (52, 28, 110)

# ---------- números por extenso (a voz lê melhor) ----------
UN = 'zero um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezesseis dezessete dezoito dezenove'.split()
DZ = 'vinte trinta quarenta cinquenta sessenta setenta oitenta noventa'.split()
CT = 'cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos'.split()
def extenso(n):
    if n < 20: return UN[n]
    if n < 100: return DZ[n // 10 - 2] + ('' if n % 10 == 0 else ' e ' + UN[n % 10])
    if n == 100: return 'cem'
    if n < 1000: return CT[n // 100 - 1] + ('' if n % 100 == 0 else ' e ' + extenso(n % 100))
    m, r = divmod(n, 1000)  # até 999.999
    return ('mil' if m == 1 else extenso(m) + ' mil') + ('' if r == 0 else (' e ' if r < 100 or r % 100 == 0 else ' ') + extenso(r))
assert extenso(969) == 'novecentos e sessenta e nove' and extenso(40) == 'quarenta' and extenso(1000) == 'mil' and extenso(2026) == 'dois mil e vinte e seis'

def falado(s): return re.sub(r'\d+', lambda m: extenso(int(m.group())), s)

# ---------- voz ----------
_k = None
def voz(txt):
    global _k
    import soundfile as sf
    os.makedirs(os.path.join(CACHE, 'voz'), exist_ok=True)
    p = os.path.join(CACHE, 'voz', hashlib.md5(f'{VOZ}{VEL}{txt}'.encode()).hexdigest() + '.wav')
    if not os.path.exists(p):
        if _k is None:
            from kokoro_onnx import Kokoro
            _k = Kokoro(os.path.join(CACHE, 'kokoro-v1.0.onnx'), os.path.join(CACHE, 'voices-v1.0.bin'))
        a, sr = _k.create(txt, voice=VOZ, speed=VEL, lang='pt-br'); sf.write(p, a, sr)
    a, sr = sf.read(p)
    som = np.flatnonzero(np.abs(a) > 0.02); a = a[max(0, som[0] - 800):som[-1] + 1600]  # corta silêncio das pontas
    return np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)

# ---------- animação ----------
def back(x):  # ease-out com leve passada (efeito "pulo")
    x = min(1, max(0, x)); k = 1.7; return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2

yy = np.linspace(0, 1, H)[:, None, None]
BASE = Image.fromarray((np.array([30, 14, 70]) * (1 - yy) + np.array([90, 30, 140]) * yy).repeat(W, 1).astype(np.uint8))
CLARO = Image.fromarray(np.clip(np.asarray(BASE).astype(int) + 28, 0, 255).astype(np.uint8))
BRILHOS = np.random.default_rng(7).random((40, 3))

def fundo(t):  # degradê roxo + raios girando + brilhos subindo
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); cx, cy, r = W / 2, H * 0.42, 2200
    for k in range(12):
        a = t * 0.25 + k * math.pi / 6
        d.polygon([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r * math.cos(a + 0.18), cy + r * math.sin(a + 0.18))], fill=255)
    im = Image.composite(CLARO, BASE, m); d = ImageDraw.Draw(im)
    for x, y, s in BRILHOS:
        py = (y * H - t * (40 + 80 * s)) % H; rr = 2 + 4 * s
        d.ellipse((x * W - rr, py - rr, x * W + rr, py + rr), fill=(255, 230, 150))
    return im

def quebra(d, txt, f, larg):
    linhas, cur = [], ''
    for w in txt.split():
        if d.textlength((cur + ' ' + w).strip(), font=f) > larg: linhas.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return linhas + [cur]

def texto(d, xy, s, f, cor=BRANCO, anc='mm', borda=6):
    d.text(xy, s, font=f, fill=cor, anchor=anc, stroke_width=borda, stroke_fill=(20, 8, 45))

def check(d, cx, cy, s, cor):
    d.line([(cx - s, cy), (cx - s * 0.3, cy + s * 0.7), (cx + s, cy - s * 0.7)], fill=cor, width=int(s * 0.35), joint='curve')

def nota(m, dur, tipo='sino', vol=0.3):
    n = int(SR * dur); tt = np.arange(n) / SR; fq = 440 * 2 ** ((m - 69) / 12)
    if tipo == 'sino': w = np.sin(2 * np.pi * fq * tt) + 0.35 * np.sin(2 * np.pi * 2 * fq * tt) + 0.15 * np.sin(2 * np.pi * 3 * fq * tt); env = np.exp(-tt * 5)
    else: w = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * fq * tt)); env = np.exp(-tt * 3)
    return w * env * np.minimum(1, tt * 200) * vol

def soma(buf, x, t):
    o = int(t * SR); buf[o:o + len(x)] += x[:max(0, len(buf) - o)]

def checa(perguntas):
    niveis = [p[0] for p in perguntas]
    assert niveis == ['FÁCIL', 'FÁCIL', 'MÉDIA', 'MÉDIA', 'DIFÍCIL'], f'ordem dos níveis: {niveis}'
    for nivel, perg, alts, certa, ref in perguntas:
        assert len(alts) == 4 and 0 <= certa < 4 and len(set(alts)) == 4, perg

def render(perguntas, saida, work, amostra=False):
    """perguntas: 5 × (nível, pergunta, [4 alternativas], índice da certa, referência).
    Gera saida (.mp4) ou, com amostra=True, só quadros PNG em work/. Devolve a duração em s."""
    checa(perguntas); os.makedirs(work, exist_ok=True)
    falas = []  # (início em s, áudio)
    def diz(txt, t):
        a = voz(txt); falas.append((t, a)); return t + len(a) / SR

    # linha do tempo guiada pela narração
    c = 0.2; intro = [c]; c = diz('Olá!', c) + 0.15
    intro.append(c); c = diz('Vamos testar seus conhecimentos bíblicos?', c) + 0.15
    intro.append(c); c = diz('Serão apenas cinco perguntas.', c) + 0.5
    seg = []  # por pergunta: t0, início de cada alternativa e da contagem (relativos a t0)
    for i, (nivel, perg, alts, certa, ref) in enumerate(perguntas):
        t0 = c; c = diz(f'Pergunta {ORDEM[i]}. {nivel.capitalize()}. {falado(perg)}', c + 0.1) + 0.3
        alt_t = []
        for j, a in enumerate(alts): alt_t.append(c - t0); c = diz(f'{LETRA_FALADA[j]}: {falado(a)}.', c) + 0.15
        conta0 = c + 0.25 - t0
        c = diz(f'Resposta certa: letra {LETRA_FALADA[certa]}, {falado(alts[certa])}!', t0 + conta0 + 5.15) + 0.7
        seg.append((t0, alt_t, conta0))
    outro0 = c; outro = [c + 0.1]; c = diz('Quantas você acertou?', c + 0.1) + 0.15
    outro.append(c); c = diz('Comenta aqui embaixo, e segue pra mais quiz!', c) + 0.8
    T = c

    def quadro(t):
        im = fundo(t); d = ImageDraw.Draw(im)
        if t < seg[0][0]:  # chamada
            if t < intro[1]:
                texto(d, (W / 2, 820), 'Olá!', F(int(200 * back((t - intro[0]) / 0.4)) + 1), OURO, borda=10)
                return im
            k = back((t - intro[1]) / 0.45)
            texto(d, (W / 2, 560), 'QUIZ', F(int(230 * k) + 1), OURO, borda=10)
            texto(d, (W / 2, 780), 'BÍBLICO', F(int(170 * k) + 1), BRANCO, borda=10)
            for n, l in enumerate(('Vamos testar seus', 'conhecimentos bíblicos?')): texto(d, (W / 2, 990 + 75 * n), l, F(58))
            if t >= intro[2]: texto(d, (W / 2, 1250), 'Serão apenas 5 perguntas!', F(int(60 * back((t - intro[2]) / 0.4)) + 1), OURO)
            return im
        if t >= outro0:
            k = back((t - outro[0]) / 0.45)
            texto(d, (W / 2, 700), 'QUANTAS', F(int(150 * k) + 1), OURO, borda=10)
            texto(d, (W / 2, 870), 'VOCÊ ACERTOU?', F(int(110 * k) + 1), BRANCO, borda=10)
            if t >= outro[1]:
                texto(d, (W / 2, 1060), 'Comenta aqui embaixo!', F(56))
                texto(d, (W / 2, 1160), 'Segue pra mais quiz!', F(48), OURO)
            return im
        i = max(n for n, sg in enumerate(seg) if t >= sg[0]); t0, alt_t, conta0 = seg[i]; s = t - t0
        nivel, perg, alts, certa, ref = perguntas[i]
        for j in range(5):  # progresso
            x = W / 2 + (j - 2) * 70; cor = OURO if j < i else (BRANCO if j == i else (110, 80, 170))
            d.ellipse((x - 18, 172, x + 18, 208), fill=cor)
        texto(d, (W / 2, 290), f'PERGUNTA {i + 1}/5', F(50))
        pw = d.textlength(nivel, font=F(44)) + 60
        d.rounded_rectangle((W / 2 - pw / 2, 340, W / 2 + pw / 2, 410), 35, fill=COR_NIVEL[nivel])
        texto(d, (W / 2, 376), nivel, F(44), borda=0)
        k = back(s / 0.45); f = F(66); ls = quebra(d, perg, f, 860)  # pergunta entra com "pop"
        caixa = Image.new('RGBA', (920, 90 * len(ls) + 70), (0, 0, 0, 0)); dc = ImageDraw.Draw(caixa)
        dc.rounded_rectangle((0, 0, caixa.width - 1, caixa.height - 1), 40, fill=(255, 255, 255, 235))
        for n, l in enumerate(ls): dc.text((460, 80 + 90 * n), l, font=f, fill=ROXO, anchor='mm')
        if k > 0.02:
            cz = caixa.resize((max(1, int(caixa.width * k)), max(1, int(caixa.height * k))))
            im.paste(cz, (int(W / 2 - cz.width / 2), int(620 - cz.height / 2)), cz)
        rest = 5 - (s - conta0); cy = 870  # contagem: anel que esvazia; depois a referência
        if s >= conta0:
            if rest > 0:
                cor = COR_NIVEL['FÁCIL'] if rest > 3 else (COR_NIVEL['MÉDIA'] if rest > 1.5 else COR_NIVEL['DIFÍCIL'])
                pulso = 1 + 0.12 * max(0, 1 - ((s - conta0) % 1) * 4)
                d.ellipse((W / 2 - 85, cy - 85, W / 2 + 85, cy + 85), fill=(25, 10, 55))
                d.arc((W / 2 - 85, cy - 85, W / 2 + 85, cy + 85), -90, -90 + 360 * rest / 5, fill=cor, width=16)
                texto(d, (W / 2, cy), str(math.ceil(rest)), F(int(90 * pulso)), borda=0)
            elif ref:
                texto(d, (W / 2, cy), ref, F(46), OURO)
        for j, a in enumerate(alts):  # cada alternativa desliza quando é lida
            e = back((s - alt_t[j] + 0.1) / 0.4)
            if e <= 0: continue
            x0 = 110 + (1 - e) * 900; y0 = 1010 + j * 140; x1 = x0 + 860
            fc, lc, tc, esc = BRANCO, ROXO, ROXO, 0
            if rest <= 0:
                if j == certa: fc, lc, tc = COR_NIVEL['FÁCIL'], (20, 110, 60), BRANCO; esc = 14 * math.sin(min(1, (s - conta0 - 5) / 0.35) * math.pi)
                else: fc, lc, tc = (150, 135, 180), (110, 95, 140), (225, 220, 235)
            d.rounded_rectangle((x0 - esc, y0 - esc, x1 + esc, y0 + 115 + esc), 58, fill=fc, outline=(20, 8, 45), width=5)
            d.ellipse((x0 + 12, y0 + 12, x0 + 103, y0 + 103), fill=lc)
            texto(d, (x0 + 57, y0 + 58), 'ABCD'[j], F(52), BRANCO, borda=0)
            fa = F(52) if d.textlength(a, font=F(52)) < 640 else F(42)
            texto(d, (x0 + 135, y0 + 58), a, fa, tc, anc='lm', borda=0)
            if rest <= 0 and j == certa: check(d, x1 - 60, y0 + 58, 26, BRANCO)
        return im

    if amostra:
        for nome, t in (('chamada', intro[2] + 0.6), ('contagem', seg[0][0] + seg[0][2] + 2.2)) + tuple(
                (f'resposta{i + 1}', sg[0] + sg[2] + 5.6) for i, sg in enumerate(seg)):
            quadro(t).save(os.path.join(work, f'{nome}.png'))
        return T

    # áudio: narração + jingle original em Dó maior (I–V–vi–IV), 112 bpm, tique-taque e "plim"
    mus = np.zeros(int(SR * (T + 1))); b = 60 / 112
    acordes = [48, 43, 45, 41]
    tema = [64, 67, 69, 67, 64, 62, 60, 62, 64, 67, 72, 71, 69, 67, 64, 67,
            65, 69, 72, 69, 67, 64, 62, 64, 65, 64, 62, 60, 62, 64, 67, 72]
    k = 0
    while k * b < T:
        soma(mus, nota(acordes[int(k // 4) % 4], b * 0.9, 'baixo', 0.35), k * b)
        for e in range(2):
            soma(mus, nota(tema[int(k * 2 + e) % len(tema)], b * 0.5, 'sino', 0.16), k * b + e * b / 2)
            soma(mus, np.random.default_rng(int(k * 2 + e)).normal(0, 1, 1500) * np.exp(-np.arange(1500) / 200) * 0.05, k * b + e * b / 2 + b / 4)
        k += 1
    fx, vz = np.zeros_like(mus), np.zeros_like(mus)
    for t, a in falas: soma(vz, a, t)
    for i, (t0, _, conta0) in enumerate(seg):
        soma(fx, np.random.default_rng(i).normal(0, 1, 9000) * np.sin(np.linspace(0, np.pi, 9000)) * 0.12, t0)  # "vush"
        for sec in range(5): soma(fx, nota(96 if sec >= 2 else 91, 0.08, 'sino', 0.35 if sec >= 2 else 0.25), t0 + conta0 + sec)  # tique
        for n_, m in enumerate((84, 88, 91, 96)): soma(fx, nota(m, 0.6, 'sino', 0.3), t0 + conta0 + 5 + n_ * 0.07)  # plim
    g = np.where(np.abs(vz) > 0.01, 0.3, 1.0)  # música abaixa sob a voz e na contagem
    for t0, _, conta0 in seg: g[int((t0 + conta0) * SR):int((t0 + conta0 + 5) * SR)] = 0.55
    g = np.convolve(g, np.ones(8820) / 8820, mode='same')
    mix = vz / (np.abs(vz).max() + 1e-9) + 0.5 * mus * g + fx; mix = mix / np.abs(mix).max() * 0.9
    wav = os.path.join(work, 'mix.wav')
    with wave.open(wav, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p',
                           '-af', 'loudnorm=I=-14:TP=-1.5', '-c:a', 'aac', '-b:a', '192k', '-shortest', saida], stdin=subprocess.PIPE)
    for fr in range(int(T * FPS)): ff.stdin.write(quadro(fr / FPS).convert('RGB').tobytes())
    ff.stdin.close(); assert ff.wait() == 0, 'ffmpeg falhou'
    quadro(seg[0][0] + seg[0][2] + 2.2).convert('RGB').save(saida.replace('.mp4', '_capa.jpg'), quality=90)  # capa: 1ª pergunta na contagem
    return T
