"""Reproduce report tables from controlled meter panels."""
import csv
from pathlib import Path
import numpy as np
from test_project import panel, Reader

root = Path(__file__).resolve().parent
meter = root / 'meter'

def cast_shift(offset, bright):
    # A fresh fixed camera lock for each trial. The stub supplies true boxes.
    a, orig = panel('380', bright=bright)
    b, moved = panel('380', offset=offset, bright=bright)
    boxes = iter([orig, moved])
    r = Reader(lambda _: next(boxes), bright=bright)
    r.step(a)
    r.step(a)
    assert r.step(a)[0] == '380'
    first = r.step(b)
    samples = [first, r.step(b), r.step(b)]
    return [offset, int(bright), first[1], first[0], samples[-1][1], samples[-1][0], r.calls]

def write_table(path, header, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        out = csv.writer(f)
        out.writerow(header.split())
        out.writerows(rows)

def main():
    with (meter / 'demo.csv').open() as f:
        demo = list(csv.DictReader(f))
    assert len(demo) == 120 and all(r['output'] in ('',r['truth']) for r in demo)
    print('Demo', {mode:sum(r['mode']==mode for r in demo) for mode in ('detect','sample','settling','relock')})
    trials = [cast_shift(i,b) for b in (True,False) for i in range(41)]
    write_table(meter/'shift_test.csv', 'offset_px bright first_mode first_read third_mode third_read calls', trials)
    for b in (1,0):
        tests = [r for r in trials if r[1]==b]
        print('bright',b,'immediate relocks',[r[0] for r in tests if r[2]=='relock'])
        print('errors or blanks by third sample',[r for r in tests if r[5]!='380'])
        print('false reads on first',[r for r in tests if r[3] not in (None,'380')])
        assert len(tests)==41
        assert all(row[5]=='380' for row in tests)
        assert [row[0] for row in tests if row[2]=='relock']==list(range(5,41))
    assert sum(bool(row['output']) for row in demo)==116
    print('Verified 82 displacement trials and 120 simulated frames.')

if __name__ == '__main__':
    main()
