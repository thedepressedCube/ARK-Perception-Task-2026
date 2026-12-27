"""Build a LaTeX evidence insert from a successful train.py run.
Run python meter/report_results.py meter/run --fit meter/run/fit
and copy the generated report_insert directory beside Task 2.2 main.tex.
"""
import argparse
import hashlib
import json
import math
import shutil
from pathlib import Path

def generate(run, fit):
    model = run/'meter_int8.tflite'
    report = json.loads((run/'validation.json').read_text())
    scores = [float(report[k]) for k in ['checkpoint_mAP50','checkpoint_mAP50_95']]
    if not all(math.isfinite(s) and 0 <= s <= 1 for s in scores):
        raise ValueError('Invalid mAP. Check the validation run.')
    data = model.read_bytes()
    if (len(data) != report['bytes'] or hashlib.sha256(data).hexdigest() != report['sha256']
            or data[4:8] != b'TFL3'):
        raise ValueError('The model and validation report do not match.')
    if not report.get('tensors') or not all(t['dtype'] in ('int8','uint8') for t in report['tensors']):
        raise ValueError('Integer input and output tensors required.')
    if (fit/'weights'/'best.pt').read_bytes() != (run/'best.pt').read_bytes():
        raise ValueError('Select the fit directory corresponding to this checkpoint.')
    if not (fit/'results.png').is_file():
        raise FileNotFoundError('Fit directory must include results.png.')
    out = run/'report_insert'
    out.mkdir(exist_ok=True)
    shutil.copy2(fit/'results.png',out/'curves.png')
    tex = r"""\subsection{Checkpoint validation and integer export}
The floating-point checkpoint achieved validation mAP50 of %.4f and
mAP50--95 of %.4f. The resulting integer model occupied %d bytes
(%.2f MiB). These scores describe the checkpoint. The integer model
requires separate evaluation on held-out images.
\begin{figure*}[t]
\centering
\includegraphics[width=.96\textwidth]{report_insert/curves.png}
\caption{Training and validation curves from the run that produced the selected checkpoint.}
\end{figure*}
""" % (scores[0],scores[1],len(data),len(data)/1048576)
    (out/'results.tex').write_text(tex,encoding='utf-8')
    print(out)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('run', type=Path)
    p.add_argument('--fit', type=Path,required=True)
    args = p.parse_args()
    generate(args.run,args.fit)
