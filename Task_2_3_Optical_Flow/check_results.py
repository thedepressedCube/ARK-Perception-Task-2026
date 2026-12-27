"""Reproduce report tables from saved trajectories."""
import csv
import json
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent/'flow'))
from lk import forecast
from PIL import Image

root = Path(__file__).resolve().parent
flow = root / 'flow' / 'results'

def write_table(path, header, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        out = csv.writer(f)
        out.writerow(header.split())
        out.writerows(rows)

def main():
    a = np.loadtxt(flow/'tracks.csv', delimiter=',',skiprows=1)
    t = a[:,1]
    xy = a[:,2:6].reshape(-1,2,2)
    assert len(a)==69 and np.all(np.diff(a[:,0])==1)
    v = np.loadtxt(flow/'vectors.csv',delimiter=',',skiprows=1)
    assert (np.bincount(v[:,1].astype(int))==a[:,6:].sum(0)).all()
    print('accepted and fallbacks',a[:,6:].sum(0),(a[1:,6:]==0).sum(0))
    fits = json.loads((flow/'forecast.json').read_text())
    rows = []
    # Use the same 50 cutoffs for each fit length, then predict four frames ahead.
    for n in (5,7,9,12,16):
        f = forecast(t[-n:],xy[-n:])
        np.testing.assert_allclose(f['point'], fits[str(n)]['point'],atol=.01)
        errors = []
        for i in range(15,len(t)-4):
            sl = slice(i+1-n,i+1)
            X = np.column_stack((t[sl]-t[i], np.ones(n)))
            coef = np.linalg.lstsq(X, xy[sl].reshape(n,4), rcond=None)[0]
            pred = (np.array([t[i+4]-t[i],1]) @ coef).reshape(2,2)
            errors.extend(np.linalg.norm(pred-xy[i+4],axis=1))
        rows.append([n,len(errors),round(float(np.median(errors)),2),round(float(np.mean(errors)),2),
                    round(fits[str(n)]['time'],3),round(fits[str(n)]['gap'],2)])
    print('fit length, errors, median, mean, time, gap',rows)
    write_table(flow/'sensitivity.csv','window n_errors median_px mean_px time_s gap_px',rows)
    for name,count in [('flow',239),('approach',69)]:
        with Image.open(flow/(name+'.gif')) as im:
            print(name,im.n_frames,im.size)
            assert im.n_frames==count
    print('Feature correspondences',len(np.loadtxt(flow/'matches.csv',delimiter=',',skiprows=1)))

if __name__ == '__main__':
    main()
