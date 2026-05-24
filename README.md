# Estimating Posture in Newborns Using Deep Learning for Neurodevelopmental Assessment
---
Body motion analysis using pose estimation is a promising
tool for the clinical study of neonatal development. Our work evaluates
the use of DeepLabCut for keypoint detection in videos of newborns. The proposed approach aims to develop
a tool applicable in uncontrolled clinical settings, which is why a dataset
of YouTube videos with annotations by specialists was used, according
to the original source. The videos used in this study were collected from
publicly available YouTube sources.
<img width="640" height="360" alt="385_57 (1)" src="https://github.com/user-attachments/assets/62c7fd55-fef5-4145-9e83-964715ca6285" />
--------
## Project contributors
Noemí García Santos [s.gar.noemi@gmailcom](Email) <br>
Jorge Luis Pérez González [jorge.perez@iimas.unam.mx](Email) <br>
Omar Piña Ramírez [omar.pina@inper.gob.mx](Email)
---
## Directory structure
```
├── videos
|  ├── DLCformat.py
|  ├── doawnloadandcut.ipynb
|  ├── paddingResize.ipynb
├── DeepLabCut
|  ├── createDLCproject.py
|  ├── entrenarEvaluar.py
|  ├── cambiarConfig.py
|  ├── dlcKalman.py
```

---
## Contribution
Our work evaluates the fine-tuning of DLC for neonatal pose estimation using videos obtained from public platforms, intended solely for research purposes. By incorporating data recorded under heterogeneous conditions (e.g., different camera types and variable backgrounds), the approach reflects scenarios that are less standardized than those typically reported in prior work. To ensure a robust evaluation, frames from the same video were strictly kept separate across training, validation, and test partitions.<br>Furthermore, temporal post-processing was integrated through a Kalman filter adapted to model likelihood.
---
## Data
We used the dataset presented by [Chambers et al. (2020)](https://doi.org/10.1109/TNSRE.2020.3029121), which comprises video recordings of newborns obtained from YouTube. URLs of videos are provided in their [GitHub repository](https://github.com/cchamber/Infant_movement_assessment).<br>From the original repository, 95 videos were available for download; however, only 59 could be retrieved. Subsequently, videos featuring more than one newborn and those lacking complete frame-by-frame annotations were discarded. As a result, the final dataset consisted of 27 videos corresponding to 26 different newborns, with only two videos belonging to the same infant.<br>
The dataset was partitioned at the video level to avoid temporal overlap:
80% (21 videos) were allocated for training, 10% (3 videos) for validation, and
10% (3 videos) for testing using a held-out set.
Regarding anatomical landmarks, almost all points of interest were
considered except for the eyes, ears, and nose. This selection resulted in 13 body
parts with higher annotation completeness and greater relevance for the
study of neonatal movements. Only frames with complete annotations for these
selected landmarks were included.
In total, 9,552 frames were used for training, 741 frames for validation, and
351 frames for testing. All frames were resized and padded to standardize input
dimensions at 500 × 500 pixels. Landmark coordinates were scaled accordingly
to maintain proportionality across the dataset.
---
## Ethical Considerations
This study was conducted as a retrospective data analysis using publicly
available video recordings obtained from YouTube. All videos were accessed
solely for research purposes, in accordance with the terms of use of the platform.
To mitigate privacy risks, strict non-redistribution policies were enforced, and
no personally identifiable information was collected or processed. The validity of the samples as representative of healthy neonatal movement
was confirmed by expert physical therapists, as established in the original
dataset 
------
## Acknowledgement
We thank the UNAM-PAPIIT IN102626 program and the Postgraduate Posgrado en Ciencia e Ingeneria de la Computacion (PCIC).
