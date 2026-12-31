# ARK Perception Subsystem Selection Task (2026–2027)

Submissions for Perception subsystem of ARK selection tasks.

## Repository Structure

```text
ARK-Perception-Task-2026/
├── ARK Perception Task 2.1-ResNet Summary.pdf
├── Task_2_2_Smart_Meter/
│   ├── README.md
│   ├── documentation/
│   │   ├── Task_2_2_Smart_Meter.pdf
│   │   └── Overleaf.zip
│   ├── meter/
│   │   ├── Train_Meter.ipynb
│   │   ├── train.py
│   │   ├── data.yaml
│   │   ├── reader.py
│   │   ├── report_results.py
│   │   ├── checkpoint/best.pt
│   │   ├── models/meter_int8.tflite
│   │   ├── requirements-train.txt
│   │   └── requirements-edge.txt
│   ├── results/
│   │   ├── training_curves.png
│   │   ├── training_results.csv
│   │   ├── int8_BoxPR_curve.png
│   │   ├── int8_confusion_matrix.png
│   │   ├── validation.json
│   │   └── audit.json
│   ├── meter_demo.py
│   ├── check_results.py
│   └── test_project.py
└── Task_2_3_Optical_Flow/
    ├── README.md
    ├── documentation/
    │   ├── Task_2_3_Optical_Flow.pdf
    │   └── Overleaf.zip
    ├── flow/
    │   ├── lk.py
    │   ├── track.py
    │   ├── windows_decode.py
    │   ├── pts.txt
    │   └── results/
    │       ├── flow.gif
    │       ├── approach.gif
    │       ├── vectors.png
    │       ├── paths.png
    │       ├── forecast.png
    │       ├── forecast.json
    │       ├── matches.png
    │       └── *.csv
    ├── check_results.py
    └── test_project.py
