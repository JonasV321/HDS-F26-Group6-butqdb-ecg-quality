# Quality assesment model trained on  butqdb-ecg quality labels

This is repository is a project for Health_Data_Science_E26 SDU 2026, working on a model to assign quality labels based on ECG signal quality in long-term wearable recordings from the Brno University of Technology ECG Quality Database (BUT QDB).
It aims to categorize ECG data-segments into useful data segments for further analysis and segments where the QRS complexes cannot be detected reliably and therefor the signal is unsuitable for analysis.

## Group members

- Andreas Sundstrøm Pedersen
- Jonas Visby Jensen
- Jonas Corluy

## Project definition

Scope has been decided to be based on the research question: How strongly is movement correlated to poor quality of data, and can it be used in addition to the ECG data to effectively assign quality labels to the data. 

Scope: 
Create a model that can group ECG signal windows into good quality(Easily useable Q1 or Q2 annotation) and poor quality(not or barely useable data Q3 annotation)
Compare Models based on purely ECG data and ECG + ACC data.
Demonstrate the use of the resulting data


workflow: Check data -> Train model based on ECG signal and annotations  -> test this model -> check if acc is correlated with poor quality -> train model on ECG signal, acc signal and annotations -> compare models

## Results

01_baseline_model.ipynb was used for the initial ECG only model, and 02_quality_model.ipynb was used for the end work which included the acc only, early fusion and late fusion models. 02_quality_model.ipynb should therefore be viewed as the end-project code.

 
Held-out test subjects 114, 124 and 125 (180 windows), threshold 0.50:
 
| Model | Accuracy | Sensitivity | Specificity | ROC-AUC |
|---|---|---|---|---|
| ECG only | 0.922 | 0.794 | 1.000 | 0.828 |
| ACC only | 0.628 | 0.015 | 1.000 | 0.814 |
| Early fusion (ECG + ACC) | 0.922 | 0.794 | 1.000 | 0.826 |
| Late fusion (ECG + ACC) | 0.917 | 0.779 | 1.000 | 0.821 |
 
Adding ACC did not improve detection of poor-quality windows.
 
## Reproduce with Docker
 
```bash
git clone https://github.com/JonasV321/HDS-F26-Group6-butqdb-ecg-quality.git
cd HDS-F26-Group6-butqdb-ecg-quality/Notebooks/docker_project
docker build -t semester-project .
docker run --rm semester-project
```
 
Expected output (early fusion model):
 
```text
Confusion Matrix on held-out test set:
                  Predicted 0  Predicted 1
Actual 0 (Clean)          112            0
Actual 1 (Noisy)           14           54
```

## Dataset

**Title:** Brno University of Technology ECG Quality Database (BUT QDB)

**PhysioNet URL:** https://physionet.org/content/butqdb/1.0.0/

**Database slug:** `butqdb`

**Version:** 1.0.0 (published 22 July 2020)

**Access type:** Open Access. Anyone can access the files, provided they conform to the license. License: Creative Commons Attribution 4.0 International (CC BY 4.0). No PhysioNet account or Data Use Agreement is required.

**DOI:** https://doi.org/10.13026/kah4-0w24

## Citation

Nemcova, A., Smisek, R., Opravilová, K., Vitek, M., Smital, L., & Maršánová, L. (2020). Brno University of Technology ECG Quality Database (BUT QDB) (version 1.0.0). PhysioNet. RRID:SCR_007345. https://doi.org/10.13026/kah4-0w24

**Related publication:** Smital, L., Felton, C. L., Gilbert, B., Holmes, D., Haider, C. R., Vitek, M., … Provaznik, I. (2020). Real-time quality assessment of long-term ECG signals recorded by wearables in free-living conditions. IEEE Transactions on Biomedical Engineering. https://doi.org/10.1109/tbme.2020.2969719

**PhysioNet platform citation:** Pollard, T., Moody, B. E., Lehman, L., Gow, B., Fernandes, C., Xie, C., Johnson, A., Mark, R. G., & Heldt, T. (2026). PhysioNet as a global platform for biomedical research. Nature Health. https://doi.org/10.1038/s44360-026-00096-z

## Contents

18 long-term (≥ 24 h) recordings from 15 subjects (9 female, 6 male), aged 21–83, collected August 2018 – October 2019 under free-living conditions with a Bittium Faros 180. 13 subjects were recorded once, one twice, one three times. ~4.2 GB uncompressed (2.2 GB ZIP).

| File | Contents |
|---|---|
| `<record>/<record>_ECG.dat` / `.hea` | Single-lead ECG, 1000 Hz, WFDB format |
| `<record>/<record>_ACC.dat` / `.hea` | 3-axis accelerometer, 100 Hz, WFDB format |
| `<record>/<record>_ANN.csv` | Signal-quality annotations, 12 columns (see below) |
| `subject-info.csv` | Demographics: sex, age, height, weight, smoking status |
| `RECORDS`, `ANNOTATORS`, `ann_reader.m` | Record list, annotator list, MATLAB annotation reader |

Record names are six digits: first three = subject ID, last three = measurement number (e.g. `103002` = subject 103, second recording).

**Annotation format:** 3 columns per annotator × 3 annotators + 3 consensus columns. Per group: start sample, end sample, quality class.

| Class | Meaning |
|---|---|
| 1 | P, QRS and T clearly visible; onsets/offsets reliably detectable |
| 2 | Increased noise; fine waveform points unreliable, but QRS reliably detectable |
| 3 | QRS not reliably detectable; unsuitable for analysis |
| 0 | Not annotated |

## Records used

We use 15 records, one per subject: 100001, 103001, 104001, 105001, 111001, 113001, 114001, 115001, 118001, 121001, 122001, 123001, 124001, 125001 and 126001.
 
Records 100002, 103002 and 103003 are excluded because they are repeated recordings of subjects 100 and 103.

Known data issues affecting selection:

- Only 3 records are fully annotated. The other 15 have two annotated 20-minute segments each; five extra segments (four of 20 min, one of 2 min) were added to increase the share of noisy data. Everything else is class 0.
- Annotation sample indices refer to the 1000 Hz ECG. Divide by 10 to align with the 100 Hz accelerometer.
- Water activities (showering, swimming) were avoided, so those conditions are not represented.
- Small sample: 15 subjects, with repeated recordings from two of them. Splits must be done by subject, not by record, to avoid leakage.

