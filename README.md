# Supplementary Material S1

**Paper:** Discrete-Event Simulation of Guided and Unguided Bay Search in a Multi-Storey Car Park in Tashkent with an Arduino Proof-of-Concept

**Authors:** Azimjon Rakhmonov, Nodir Tursunov, Gulirano Khalilova and Marufjon Akhmedov

Submitted to the International Conference on Applied Innovations in IT (ICAIIT).

Python script for the analytical upper bound of the effect of the guided search speed (Sect. 3.5, Table 5) and for the share of the saving that does not depend on ANPR (Sect. 3.4) in the discrete-event simulation study of bay search with and without guidance.

## Contents and how to run

The full list of files, what each one reproduces and the run commands are in [README.txt](README.txt) (also reproduced below).

```text
Supplementary Material S1
Paper:   Discrete-Event Simulation of Guided and Unguided Bay Search in a Multi-Storey Car Park in Tashkent with an Arduino Proof-of-Concept
Authors: Azimjon Rakhmonov, Nodir Tursunov, Gulirano Khalilova and Marufjon Akhmedov
Submitted to the International Conference on Applied Innovations in IT (ICAIIT).

Contents and what each file reproduces
  vg_bound_and_scaling.py   Sect. 3.5 and Table 5: analytical upper bound of the effect of the guided speed v_g
                            (guided weekend mean <= 1.05 / 1.47 min, reduction >= 81% / 73% for v_g = 2.0 / 1.35 m/s);
                            Sect. 3.4: share of the saving that does not depend on ANPR (82%, about 4,100 L fuel per month)
Run:  python3 vg_bound_and_scaling.py

Requirements: Python 3.10 or later and the packages in requirements.txt
(tested with Python 3.13, numpy 2.5, scipy 1.18, pandas 3.0, statsmodels 0.15).
Section, table and equation numbers refer to the revised version of the paper.

License: code under the MIT License, data files under CC BY 4.0 (see LICENSE).
Please cite the paper and this record (DOI on the Zenodo page).
```

## License

Code (`*.py`) is released under the MIT License; data files (`*.csv`, `*.json`) under CC BY 4.0. See [LICENSE](LICENSE).

## How to cite

Please cite the paper and the archived version of this repository on Zenodo (DOI shown on the Zenodo record).
