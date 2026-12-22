"""Step 6: the US row of Table 2 under every exposure variant of step 4 and the three readings of the annualisation.
A sensitivity, run after the variant was fixed; it chooses nothing.
Run: python3 code/05_variants.py [workdir]   Output: out/table2_us_variants.csv; one line per reading in out/checks.txt
"""
import csv, os, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLISHED = {'slow': 0.41, 'medium': 0.99, 'rapid': 1.28}
READING = {'compound_tfp': lambda t: 150 * ((1 + t) ** .1 - 1), 'linear': lambda t: 15 * t,
           'compound_lp': lambda t: 100 * ((1 + 1.5 * t) ** .1 - 1)}

def main():
    with open(os.path.join(BASE, 'out/table2_us_tier2.csv')) as f:
        rise = {r['scenario']: float(r['dA']) for r in csv.DictReader(f)}
    with open(os.path.join(BASE, 'out/exposure43_variants.csv')) as f:
        var = list(csv.DictReader(f))
    out = []
    for v in var:
        for how, fn in READING.items():
            for s, pub in PUBLISHED.items():
                e = float(v['va_weighted_baseline' if s == 'slow' else 'va_weighted_expanded'])
                x = fn(0.30 * e * rise[s])
                out.append({'oews': v['oews'], 'no_type_tasks': v['no_type_tasks'], 'combined_codes': v['combined_codes'],
                            'kept': v['kept'], 'annualisation': how, 'scenario': s, 'published': pub, 'ours': round(x, 4),
                            'gap_pct': round(100 * (x / pub - 1), 2)})
    with open(os.path.join(BASE, 'out/table2_us_variants.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    lines = ['US row under the 8 exposure variants (combined codes left out):']
    for how in READING:
        r = [o for o in out if o['annualisation'] == how and o['combined_codes'] == 'left out']
        miss = [f"{o['scenario']} with May {o['oews']}, no-type tasks {o['no_type_tasks']}: {o['ours']:.3f}" for o in r if abs(o['gap_pct']) > 4]
        lines.append(f"{how}: gaps {min(o['gap_pct'] for o in r):+.1f} to {max(o['gap_pct'] for o in r):+.1f} percent; outside the 4 percent band: "
                     + ('; '.join(miss) or 'none'))
    with open(os.path.join(BASE, 'out/checks.txt'), 'a') as f:
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
