# Data – BUT QDB

## 1. Dataset Description

This project uses the Brno University of Technology ECG Quality Database (BUT QDB), version 1.0.0, obtained from PhysioNet.

The dataset contains 18 long-term single-lead ECG recordings from 15 subjects, accompanied by three-axis accelerometer (ACC) measurements. Recordings were collected under free-living conditions, with each recording lasting at least 24 hours.

The dataset includes expert annotations of ECG signal quality, divided into three classes:

- **Class 1:** High-quality ECG signals where all significant waveforms can be reliably identified.
- **Class 2:** Increased noise levels, but QRS complexes remain sufficiently visible for reliable detection.
- **Class 3:** Poor-quality signals where QRS complexes cannot be reliably detected.

For this project, Classes 1 and 2 are grouped as usable ECG data, while Class 3 is classified as poor-quality data.

## 2. Official Data Source

The dataset is publicly available through PhysioNet:

- **Dataset:** Brno University of Technology ECG Quality Database (BUT QDB)
- **Version:** 1.0.0
- **Authors:** Andrea Nemcova et al.
- **Publication date:** July 22, 2020
- **Official website:** https://physionet.org/content/butqdb/1.0.0/
- **DOI:** https://doi.org/10.13026/kah4-0w24

## 3. Access and Download Instructions

The original dataset is not included in this repository due to its relatively large size (approximately 4.2 GB uncompressed).

To obtain the data, visit the official PhysioNet repository and download version 1.0.0.

The dataset can be downloaded using one of the following methods:

**Option 1 – Direct download**

Download the ZIP archive directly from the PhysioNet website:

https://physionet.org/content/butqdb/1.0.0/

**Option 2 – PhysioNet Python package**

Run the following command in a terminal:

`physionet download butqdb --version 1.0.0`

** How our code gets the data**

Nothing is downloaded. Our notebooks stream only the segments they need directly from PhysioNet with WFDB:

```python
import wfdb

ecg = wfdb.rdrecord("100001_ECG", pn_dir="butqdb/100001", sampfrom=0, sampto=10000)
```


## 4. Dataset Structure

The dataset contains the following components:

- **ECG recordings:** Single-lead ECG signals sampled at 1,000 Hz, provided in WFDB format (`.dat` and `.hea` files).
- **Accelerometer recordings:** Three-axis ACC signals sampled at 100 Hz, also provided in WFDB format.
- **Quality annotations:** CSV files containing annotations from three ECG experts and their consensus. Each annotator provides segment start samples, end samples, and a quality classification.
- **Subject information:** `subject-info.csv`, containing demographic information about the participants.
- **Additional files:** `RECORDS`, `ANNOTATORS`, `LICENSE.txt`, and `SHA256SUMS.txt`.

The database contains 18 recordings identified by the following record IDs:

`100001, 100002, 103001, 103002, 103003, 104001, 105001, 111001, 113001, 114001, 115001, 118001, 121001, 122001, 123001, 124001, 125001, 126001`.

## 5. Data Processing

The raw dataset is processed using the scripts provided in this repository.

The processing pipeline includes:
- Loading ECG, accelerometer, and annotation data.
- Dividing recordings into 10-second windows.
- Matching signal segments with their corresponding quality annotations.
- Converting the original three-class quality annotations into a binary classification problem, where Classes 1 and 2 represent usable signals and Class 3 represents poor-quality signals.

Further details regarding preprocessing, model development, and evaluation can be found in the project's source code.

## 6. Licensing and Citation

BUT QDB is distributed under the Creative Commons Attribution 4.0 International (CC BY 4.0) license.

Users must comply with the dataset's licensing conditions and provide appropriate attribution when using or redistributing the data.

**Dataset citation:**

Nemcova, A., Smisek, R., Opravilová, K., Vitek, M., Smital, L., & Maršánová, L. (2020). Brno University of Technology ECG Quality Database (BUT QDB) (version 1.0.0). PhysioNet. https://doi.org/10.13026/kah4-0w24

**Original publication:**

Smital, L., Nemcova, A., Saclova, L., Smisek, R., Opravilova, K., Filipenska, M., & Vitek, M. (2026). Real-world 24h+ ECG dataset with quality annotations and motion context. *Scientific Data*. https://doi.org/10.1038/s41597-026-07905-w
