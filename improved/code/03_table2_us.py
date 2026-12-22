"""Step 3: the US row of Table 2.

gain_j = MICRO * exposure_j * dA   (equation 1; dA the same in every sector, footnote 8)
TFP    = sum_j va_share_j * gain_j  (Hulten aggregation, value-added weights)
labour productivity growth = LP_MULT * annual TFP growth (footnote 25)
dA = logistic(a0, k, CAP) at T minus a0 (footnote 23).
Annualisation (not printed in the paper); all three readings are computed and reported:
  compound_tfp : ((1 + TFP)^(1/T) - 1) * LP_MULT      (primary reading)
  linear       : TFP / T * LP_MULT
  compound_lp  : (1 + LP_MULT * TFP)^(1/T) - 1
Run: python3 code/03_table2_us.py [workdir] [sectors file] [tag]
Output: out/table2_us_<tag>.csv; lines appended to out/checks.txt
"""
import csv, math, os, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTORS = sys.argv[2] if len(sys.argv) > 2 else 'out/sectors.csv'
TAG = sys.argv[3] if len(sys.argv) > 3 else 'tier1'
MICRO, LP_MULT, CAP, T, A0_US = 0.30, 1.5, 0.80, 10, 0.061
PUBLISHED = {'slow': 0.41, 'medium': 0.99, 'rapid': 1.28}               # Table 2, USA
MEASURE = {'slow': 'exp_baseline', 'medium': 'exp_expanded', 'rapid': 'exp_expanded'}

def d_adopt(a0, k):
    return CAP / (1 + (CAP - a0) / a0 * math.exp(-k * T)) - a0

def annual(tfp, how):
    if how == 'linear':
        return 100 * LP_MULT * tfp / T
    if how == 'compound_tfp':
        return 100 * LP_MULT * ((1 + tfp) ** (1 / T) - 1)
    if how == 'compound_lp':
        return 100 * ((1 + LP_MULT * tfp) ** (1 / T) - 1)
    raise ValueError(how)

def main():
    sec = list(csv.DictReader(open(os.path.join(BASE, SECTORS))))
    k = {r['scenario']: float(r['k']) for r in csv.DictReader(open(os.path.join(BASE, 'out/speeds.csv')))}
    rows, lines = [], []
    for s, pub in PUBLISHED.items():
        dA = d_adopt(A0_US, k[s])
        e_w = sum(float(r['va_share']) * float(r[MEASURE[s]]) for r in sec)
        e_u = sum(float(r[MEASURE[s]]) for r in sec) / len(sec)
        tfp = MICRO * e_w * dA
        rec = {'scenario': s, 'published': pub, 'k': k[s], 'dA': round(dA, 4), 'exposure_va_weighted': round(e_w, 4),
               'cum_tfp_10y': round(tfp, 5)}
        for how in ['compound_tfp', 'linear', 'compound_lp']:
            v = annual(tfp, how)
            rec[how] = round(v, 4)
            rec[how + '_gap_pct'] = round(100 * (v / pub - 1), 2)
            ok = abs(v / pub - 1) <= 0.04 and v > 0
            lines.append(f'{TAG} {s:6s} {how:13s} ours {v:.3f}  paper {pub:.2f}  gap {100*(v/pub-1):+.1f}%  '
                         f'{"MATCH" if ok else "MISS"} (4 percent band); rounds to printed: {"yes" if round(v, 2) == pub else "no"}')
        rec['wrong_unweighted'] = round(annual(MICRO * e_u * dA, 'compound_tfp'), 4)
        rec['wrong_no_lp_mult'] = round(annual(tfp, 'compound_tfp') / LP_MULT, 4)
        lines.append(f'{TAG} {s:6s} wrong variants (compound_tfp): unweighted mean exposure {rec["wrong_unweighted"]:.3f}, '
                     f'no factor 1.5 {rec["wrong_no_lp_mult"]:.3f}  (paper {pub:.2f})')
        rows.append(rec)
    with open(os.path.join(BASE, f'out/table2_us_{TAG}.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(os.path.join(BASE, 'out/checks.txt'), 'a') as f:
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    us, it = 100 * d_adopt(A0_US, k['rapid']), 100 * d_adopt(0.022, k['rapid'])
    line = (f'{TAG} rise in adoption over 10 years, rapid: US ours {us:.1f} points, paper 57; Italy ours {it:.1f}, paper 43: '
            + ('PASS' if abs(us - 57) <= 1 and abs(it - 43) <= 1 else 'FAIL') + ' (within 1 point)')
    with open(os.path.join(BASE, 'out/checks.txt'), 'a') as f:
        f.write(line + '\n')
    print(line)

if __name__ == '__main__':
    main()
