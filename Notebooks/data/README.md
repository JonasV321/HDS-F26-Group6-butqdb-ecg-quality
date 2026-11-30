# Data

This project uses the **Brno University of Technology ECG Quality Database (BUT QDB)**, version 1.0.0, from PhysioNet.

- **URL:** https://physionet.org/content/butqdb/1.0.0/
- **PhysioNet identifier:** `butqdb`
- **Access type:** Open Access, CC BY 4.0 (no account or data use agreement needed)
- **DOI:** https://doi.org/10.13026/kah4-0w24

The data are **not included in this repository** (~4.2 GB). All files in `data/` folders except this README are git-ignored.

## Contents

18 recordings (~24 h each) from 15 subjects, recorded with a Bittium Faros 180 chest sensor:

- `<record>_ECG`: single-lead ECG, 1000 Hz, µV (WFDB format)
- `<record>_ACC`: 3-axis accelerometer, 100 Hz, mg (WFDB format)
- `<record>_ANN.csv`: quality labels (3 annotators + consensus); the consensus is in the last 3 columns (start sample, end sample, class)
- `subject-info.csv`: sex, age, height, weight, smoker (semicolon-separated)

Quality classes: 1 = clean, 2 = noisy but QRS visible, 3 = unusable, 0 = not annotated.

## How our code gets the data

- `Notebooks/butqdb.ipynb` downloads all files into `Notebooks/data/`.
- `Notebooks/ECG_quality_Statistics.ipynb` streams the needed segments directly from PhysioNet with WFDB:

```python
import wfdb

ecg = wfdb.rdrecord("100001_ECG", pn_dir="butqdb/100001", sampfrom=0, sampto=10000)
```

## Citation

Nemcova, A., Smisek, R., Opravilová, K., Vitek, M., Smital, L., & Maršánová, L. (2020). Brno University of Technology ECG Quality Database (BUT QDB) (version 1.0.0). PhysioNet. https://doi.org/10.13026/kah4-0w24