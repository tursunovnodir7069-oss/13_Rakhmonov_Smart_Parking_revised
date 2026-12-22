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

Added in version 1.1.0 (round-4 revision)
  check_des.py         Sects. 2.3, 3.2, 3.5: third (check) implementation of the bay-search simulation with the explicit
                       arrival profile, and the time-dependent entry-gate queue
  sensitivity.py       Sect. 3.5: analysis of the deviation from the original implementation; guided-speed row of Table 4
  economics.py         Sect. 3.4: Monte Carlo appraisal, guidance only and with the gate; break-even income of the operator
  results_*.txt        their outputs
Run:  python3 check_des.py ; python3 sensitivity.py ; python3 economics.py   (NumPy only)
Note: the original implementation and the first re-implementation of the simulation are not part of this archive.

Added for round 5
  round5.py            Sect. 3.2: stationary and time-dependent gate waits at 237 and 258 veh/h, one entry lane;
                       Sect. 2.5: occupancy range of the fit of Eq. (6); Sect. 3.5: weekend run with 2,517 arrivals per day
  results_round5.txt   its output.   Run:  python3 round5.py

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
