"""Step 2: adoption speeds read off Figure 9 (PDF page 22, embedded image).

Grid lines give 0 and 70 percent; per country column the bar top is current
adoption, the dash, dot and triangle are 2034 adoption in the slow, medium and
rapid scenarios. A logistic path with ceiling CAP from the printed current
adoption (Table B.4) gives one speed k per country and scenario; the scenario
speed is the mean over the seven countries.
Run: python3 code/02_speeds.py [workdir]   Output: out/speeds.csv, out/figure9_read.csv
"""
import csv, math, os, sys
import numpy as np
from PIL import Image

BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAP, T = 0.80, 10
A0 = {'JPN': .019, 'ITA': .022, 'FRA': .031, 'DEU': .048, 'GBR': .054, 'CAN': .057, 'USA': .061}  # Table B.4
XCOL = {'JPN': 168, 'ITA': 298, 'FRA': 428, 'DEU': 558, 'GBR': 688, 'CAN': 818, 'USA': 948}   # column centres, px

def k_from(a0, a10):
    return math.log(((CAP - a0) / a0) / (CAP / a10 - 1)) / T

def main():
    fig = os.path.join(BASE, 'inputs/figures/p22_img0.png')
    if not os.path.exists(fig):
        raise SystemExit('inputs/figures/p22_img0.png is missing. Save the image of Figure 9 of the paper (embedded in PDF page 22) there; '
                         'see inputs/figures/README.txt. The result of this step is already in out/speeds.csv.')
    im = np.array(Image.open(fig).convert('RGB')).astype(int)
    H = im.shape[0]
    grey = [y for y in range(H) if (np.abs(im[y, 200:900] - [217, 217, 217]).sum(1) < 40).mean() > 0.5]
    y70, y0 = (grey[0] + grey[1]) / 2, (grey[-2] + grey[-1]) / 2       # 70 percent and 0 percent lines
    px = (y0 - y70) / 70
    colours = {'rapid': (164, 164, 164), 'medium': (0, 115, 202), 'slow': (20, 94, 129), 'current': (132, 203, 235)}
    frac = {'rapid': .05, 'medium': .05, 'slow': .3, 'current': .5}
    reads = []
    for c, x in XCOL.items():
        sub = im[:, x - 22:x + 22]
        rec = {'country': c}
        for s, col in colours.items():
            r = np.where((np.abs(sub - col).sum(2) < 30).mean(1) > frac[s])[0]
            if s == 'rapid':
                r = r[r < y0 - 20 * px]       # leave out text greys below 20 percent
            y = r.min() if s == 'current' else (r.min() + r.max()) / 2
            rec[s] = round((y0 - y) / px / 100, 4)
        reads.append(rec)
    with open(os.path.join(BASE, 'out/figure9_read.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(reads[0])); w.writeheader(); w.writerows(reads)
    speeds = []
    for s in ['slow', 'medium', 'rapid']:
        ks = [k_from(A0[r['country']], r[s]) for r in reads]
        speeds.append({'scenario': s, 'k': round(sum(ks) / len(ks), 4), 'k_min': round(min(ks), 4), 'k_max': round(max(ks), 4)})
    with open(os.path.join(BASE, 'out/speeds.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(speeds[0])); w.writeheader(); w.writerows(speeds)
    gaps = ', '.join(f"{r['country']} {100*r['current']:.2f}/{100*A0[r['country']]:.1f}" for r in reads)
    ok_a = all(abs(r['current'] - A0[r['country']]) <= 0.0015 for r in reads)
    ok_k = all(s['k_max'] - s['k_min'] <= 0.01 for s in speeds)
    lines = ['data checks (step 2):',
             f'current adoption read off Figure 9 against Table B.4 (percent, ours/paper): {gaps}: ' + ('PASS' if ok_a else 'FAIL') + ' (within 0.15)',
             'speed per scenario, spread over the seven countries: ' + '; '.join(f"{s['scenario']} {s['k']} ({s['k_min']} to {s['k_max']})" for s in speeds)
             + ': ' + ('PASS' if ok_k else 'FAIL') + ' (within 0.01)',
             'speeds against Figure B.5 panel B, read by eye (mobile about 0.385, internet about 0.297; no electricity point): rapid '
             + str(speeds[2]['k']) + ', medium ' + str(speeds[1]['k'])]
    with open(os.path.join(BASE, 'out/checks.txt'), 'a') as f:
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
