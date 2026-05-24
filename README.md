# Estimating Posture in Newborns Using Deep Learning for Neurodevelopmental Assessment

---

## Overview

Body motion analysis using pose estimation is a promising tool for the clinical study of neonatal development.  
This work evaluates the use of DeepLabCut for keypoint detection in videos of newborns.

The proposed approach aims to develop a tool applicable in uncontrolled clinical settings. Therefore, a dataset composed of YouTube videos annotated by specialists was used according to the original source. All videos employed in this study were collected from publicly available YouTube sources.

<p align="center">
  <img width="640" height="360" alt="Example frame"
  src="https://github.com/user-attachments/assets/62c7fd55-fef5-4145-9e83-964715ca6285" />
</p>

---

## Project Contributors

- **Noemí García Santos**  
  s.gar.noemi@gmail.com

- **Jorge Luis Pérez González**  
  jorge.perez@iimas.unam.mx

- **Omar Piña Ramírez**  
  omar.pina@inper.gob.mx

---

## Directory Structure

```text
├── videos
│   ├── DLCformat.py
│   ├── downloadandcut.ipynb
│   ├── paddingResize.ipynb
│
├── DeepLabCut
│   ├── createDLCproject.py
│   ├── entrenarDLC.py
│   ├── cambiarConfig.py
│   ├── dlcKalman.py
```

---

## Contribution

This work evaluates the fine-tuning of DeepLabCut for neonatal pose estimation using videos obtained from public platforms intended exclusively for research purposes.

By incorporating data recorded under heterogeneous conditions (e.g., different camera types and variable backgrounds), the proposed approach reflects less standardized scenarios than those typically reported in previous studies.

To ensure a robust evaluation, frames from the same video were strictly separated across training, validation, and test partitions.

Additionally, temporal post-processing was incorporated using a Kalman filter adapted to model prediction likelihoods.

---

## Dataset

The dataset used in this study was originally presented by [Chambers et al. (2020)](https://doi.org/10.1109/TNSRE.2020.3029121), and consists of video recordings of newborns collected from YouTube.

The original video URLs are available in their [GitHub repository](https://github.com/cchamber/Infant_movement_assessment).

From the original repository, 95 videos were initially available for download. However, only 59 could be successfully retrieved. Videos containing multiple newborns or incomplete frame-by-frame annotations were excluded.

The final dataset consisted of:

- 27 videos
- 26 different newborns
- only two videos belonging to the same infant

### Dataset Split

The dataset was partitioned at the video level to avoid temporal overlap:

- **80%** (21 videos) for training
- **10%** (3 videos) for validation
- **10%** (3 videos) for testing

### Anatomical Landmarks

Most anatomical landmarks were considered except for:

- eyes
- ears
- nose

This resulted in 13 body parts with higher annotation completeness and greater relevance for neonatal movement analysis.

Only frames with complete annotations for these selected landmarks were included.

### Final Dataset Statistics

- **9,552** training frames
- **741** validation frames
- **351** testing frames

All frames were resized and padded to standardized dimensions of **500 × 500 pixels**. Landmark coordinates were scaled accordingly to preserve proportionality.

---

## Ethical Considerations

This study was conducted as a retrospective data analysis using publicly available YouTube videos.

All videos were accessed exclusively for research purposes and in accordance with the platform’s terms of use.

To mitigate privacy risks:

- strict non-redistribution policies were enforced
- no personally identifiable information was collected or processed

The validity of the samples as representative of healthy neonatal movement was previously confirmed by expert physical therapists in the original dataset.

---

## Acknowledgements

We thank:

- **UNAM-PAPIIT IN102626**
- **Posgrado en Ciencia e Ingeniería de la Computación (PCIC)**

for their support in this work.
