# Task 2.2 · Smart meter reading on the edge

Milan Kumar Pati · 26MA10029 · ARK Perception · 2026–27

[Prototype report](documentation/Task_2_2_Smart_Meter.pdf) · [Training notebook](meter/Train_Meter.ipynb) · [Dataset](https://drive.google.com/drive/folders/1f4piccR7Dy0C2fZFfpI0JiDTISqucMeH)

## Design and evidence

The [reader](meter/reader.py) caches a row of character boxes. It samples seven regions in each digit, verifies agreement across frames and requests a new detection if the housing moves or character patterns fail. The [training script](meter/train.py) retains the 15 labels in [data.yaml](meter/data.yaml).

![Four stages of the controlled meter sequence](meter/demo.png)

The [120-frame test](meter/demo.csv) returned 116 correct readings and withheld four. The [82 shift trials](meter/shift_test.csv) tested opposite display polarities over offsets of 0 to 40 pixels. Both checks use known rectangles. The five-pixel reacquisition threshold observed here applies only to this synthetic setup.

## Run the controlled tests

Use Python 3.11 or 3.12 from this directory. The demo regenerates the panel and log.

~~~sh
python -m pip install -r requirements.txt
python test_project.py
python meter_demo.py
python check_results.py
~~~

## Train and evaluate

Open the notebook in [Colab](https://colab.research.google.com/) on a fresh Linux GPU runtime. Inspect the class counts and example boxes, then run the training and export cells. If the automatic download fails, select the dataset ZIP when prompted. Alternatively run the following in a clean training environment after extracting the data.

~~~sh
python -m pip install -r meter/requirements-train.txt
python meter/train.py /path/to/dataset --epochs 40 --batch 8
python meter/report_results.py meter/run --fit meter/run/fit
~~~

For a notebook run, place its downloaded run folder at meter/run before running the last command. Select the matching numbered fit folder if applicable. The report helper checks the exported model against validation.json and pairs the curves with the checkpoint.

## Finish the report

Upload [Overleaf.zip](documentation/Overleaf.zip) as a new project. Use main.tex and pdfLaTeX. The PDF is a separately rendered reading copy. Verify the compiled layout in Overleaf. Rewrite the convolution explanation in your own words as specified in the brief. Add the generated report_insert folder beside main.tex and update the abstract and experiment description. Keep the floating-point checkpoint metrics separate from performance measured after conversion.

## Training and INT8 results

| Metric | FP32 | INT8 |
|---|---:|---:|
| mAP50 | 89.85% | 86.42% |
| mAP50–95 | 68.19% | 63.58% |

- Model size: 3.25 MB
- Training images: 48
- Validation images: 12
- Verified integer operations with zero floating-point operations

[INT8 model](meter/models/meter_int8.tflite)
[Validation metrics](results/validation.json)
[Training curves](results/training_curves.png)

## Device check

Use a separate environment with meter/requirements-edge.txt and the exported model.

~~~sh
python meter/reader.py meter/models/meter_int8.tflite --source 0 --frames 900
~~~

Use --dark for a dark foreground. Measure exact reading accuracy, missing values, speed and recovery latency. The current reader assumes fixed, full-width digit cells. Check decimal points, signs, units and narrow boxes around 1. Sustained 30 FPS has not been verified on the Pi.
