# Task 2.3 · Sparse optical flow and collision prediction

Milan Kumar Pati · 26MA10029 · ARK Perception · 2026–27

[Report](documentation/Task_2_3_Optical_Flow.pdf) · [Original clip](https://drive.google.com/file/d/1K1DkL_vBCBkUSf3lyZKcf9AT_sHRhEsz/view) · [Lucas–Kanade](flow/lk.py) · [Tracking](flow/track.py)

## Results

![Measured paths and projected closest approach](flow/results/paths.png)

The estimator keeps subject identities only in the shared wide shot, frames 154–222. A seven-sample linear fit predicts a minimum centre separation of 6.08 pixels at 8.144 s near (423.5, 263.9). A change of viewpoint prevents confirmation in the same shot. Depth is unknown.

| Output | Files |
|---|---|
| Sparse flow | [Full 239-frame GIF](flow/results/flow.gif) · [Wide shot](flow/results/approach.gif) · [Displacements](flow/results/vectors.csv) |
| Trajectories | [Subject A](flow/results/A.png) · [Subject B](flow/results/B.png) · [Centres](flow/results/tracks.csv) |
| Prediction | [Marked frame](flow/results/forecast.png) · [Fitted parameters](flow/results/forecast.json) · [Window comparison](flow/results/sensitivity.csv) |
| Feature mapping | [12 correspondences](flow/results/matches.png) · [Coordinates](flow/results/matches.csv) |

## Verify locally

Run from this directory with Python 3.11 or 3.12. The first checks work on the supplied outputs without downloading the video.

~~~sh
python -m pip install -r requirements.txt
python test_project.py
python check_results.py
~~~

Each window length uses the same 50 forecast cutoffs and both subjects. Four-frame prediction errors are relative to subsequent tracked centres. The seven-sample fit had a mean error of 7.74 pixels. These comparisons measure consistency against the tracker itself.

## Recreate the outputs

Use the original 848 by 392 video without transcoding. The saved presentation times in flow/pts.txt belong to this exact sequence. The tracker overwrites results in this directory.

~~~sh
python flow/track.py "Optical Flow Task.mp4"
~~~

The original run used Windows Media Foundation. For that decoding path, use an empty raw folder and run the following commands instead. Decoder differences can cause small numerical changes.

~~~sh
python flow/windows_decode.py "Optical Flow Task.mp4"
python flow/track.py raw
~~~

Gradients, bilinear sampling and the two-variable least-squares solve are implemented in NumPy. OpenCV decodes the MP4. Subject masks and search areas are specific to the clip. The detector uses colour to initialise and correct each displacement estimate. A zero vector count in the tracking table indicates a fallback to the colour cue.

## Report source

Upload [Overleaf.zip](documentation/Overleaf.zip) as a new project. Use main.tex and pdfLaTeX. The PDF is a separately rendered reading copy. Verify the compiled layout in Overleaf.
