"""Step 1: US sector exposures and value-added weights for the 43 sectors.

Exposures: backed out of the OECD's posted file for the authors' 2024 paper
("Miracle or Myth?"): gain / (MICRO * ADOPT_2024), with MICRO = 0.30 and the 2024
adoption levels 0.23 (low) and 0.40 (high), as the file's note states.
Weights: value added (row VALU) of the OECD Input-Output table, United States
2019, summed over the OECD industries of each sector; O and T left out.
Run: python3 code/01_inputs.py [workdir]   Output: out/sectors.csv
"""
import csv, sys, os
import openpyxl

BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MICRO, ADOPT_LOW_2024, ADOPT_HIGH_2024 = 0.30, 0.23, 0.40

def main():
    smap = {}
    with open(os.path.join(BASE, 'inputs/sector_map.tsv')) as f:
        for r in csv.DictReader(f, delimiter='\t'):
            smap[r['label']] = r['oecd_codes'].split()
    rows = {r[0]: r for r in csv.reader(open(os.path.join(BASE, 'inputs/USA2019ttl.csv')))}
    hdr = rows['']
    ind = hdr[1:hdr.index('T') + 1]
    assert len(ind) == 50, len(ind)
    va = {h: float(v) for h, v in zip(hdr[1:], rows['VALU'][1:]) if h in ind}
    used = sorted(c for v in smap.values() for c in v)
    assert len(used) == len(set(used)), 'industry used twice'
    assert set(ind) - set(used) == {'O', 'T'}, set(ind) - set(used)
    wb = openpyxl.load_workbook(os.path.join(BASE, 'inputs/SectoralProductivityGains_website.xlsx'), data_only=True)
    gains = {}
    for r in wb['Data'].iter_rows(min_row=2, values_only=True):
        if r[1]:
            gains[r[1]] = (r[2], r[3])   # column B label (sorted with values); column A codes are NOT aligned
    assert set(gains) == set(smap), set(gains) ^ set(smap)
    out = []
    for lab, codes in smap.items():
        g_low, g_high = gains[lab]
        out.append({'sector': lab, 'oecd_codes': ' '.join(codes),
                    'va_musd': sum(va[c] for c in codes),
                    'exp_baseline': g_low / (MICRO * ADOPT_LOW_2024),
                    'exp_expanded': g_high / (MICRO * ADOPT_HIGH_2024)})
    tot = sum(o['va_musd'] for o in out)
    for o in out:
        o['va_share'] = o['va_musd'] / tot
    os.makedirs(os.path.join(BASE, 'out'), exist_ok=True)
    with open(os.path.join(BASE, 'out/sectors.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader(); w.writerows(out)
    top5 = ['IT/info serv.', 'Telecom.', 'Publish/AV', 'Finance/ins.', 'Prof./tech.']
    s5 = sum(o['va_share'] for o in out if o['sector'] in top5)
    eb = sum(o['va_share'] * o['exp_baseline'] for o in out)
    ee = sum(o['va_share'] * o['exp_expanded'] for o in out)
    lines = ['data checks (step 1), ours against the paper:',
             f'five most exposed sectors, US value-added share: ours {s5:.3f}, paper "about one quarter" (PDF page 14, Figure 5 text): '
             + ('PASS' if 0.22 <= s5 <= 0.28 else 'FAIL'),
             f'VA-weighted baseline exposure, US: ours {eb:.3f}, companion paper "around 35%" (its PDF page 19): '
             + ('PASS' if 0.33 <= eb <= 0.37 else 'FAIL'),
             f'VA-weighted expanded exposure, US: ours {ee:.3f} (no printed target)']
    with open(os.path.join(BASE, 'out/checks.txt'), 'w') as f:      # step 1 starts the file
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
