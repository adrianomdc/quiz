"""Gera os vídeos de uma semana.
python build.py semanas/AAAA-MM-DD.py [--amostra] [--so SLUG]   ->  out/SLUG.mp4 (+ _capa.jpg, _legenda.txt)"""
import argparse, os, runpy, subprocess
import video

ap = argparse.ArgumentParser()
ap.add_argument('semana'); ap.add_argument('--amostra', action='store_true'); ap.add_argument('--so')
a = ap.parse_args()
AQUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(AQUI, 'out'); os.makedirs(OUT, exist_ok=True)
sem = runpy.run_path(a.semana)
slugs = [q['slug'] for q in sem['QUIZZES']]
assert len(set(slugs)) == len(slugs), 'slug repetido'
for q in sem['QUIZZES']:
    if a.so and q['slug'] != a.so: continue
    work = os.path.join(AQUI, 'work', q['slug']); saida = os.path.join(OUT, q['slug'] + '.mp4')
    T = video.render(q['perguntas'], saida, work, amostra=a.amostra)
    if a.amostra: print(f"{q['slug']}: quadros em {work} ({T:.0f} s)"); continue
    with open(saida.replace('.mp4', '_legenda.txt'), 'w') as f: f.write(sem['LEGENDA'].format(**q))
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', saida], capture_output=True, text=True).stdout)
    print(f"{saida}  {dur:.1f} s")
