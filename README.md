# Automated In Silico Primer Design & Visualization Pipeline 

## Project Overview
This project demonstrates an end-to-end, dual-language bioinformatics workflow for designing and evaluating PCR primers. By transitioning from manual graphical interfaces to automated scripts, this pipeline ensures reproducibility, high-throughput capability, and clear data visualization.

**Target Gene:** Human *TP53* (Cellular Tumor Antigen p53), a vital tumor suppressor gene.

---

## Repository Contents
* **`primer_design.py`**: The core Python automation script utilizing `primer3-py` to calculate optimal primer pairs based on strict thermodynamic parameters.
* **`primer_viz.R`**: The R script utilizing `ggplot2` to visualize and compare candidate melting temperatures.
* **`TP53_Primer_Tm_Plot.png`**: High-resolution visualization of the primer melting temperatures ($T_m$).

---

## Technical Skills Demonstrated
* **Bioinformatics:** Algorithmic primer design, melting temperature ($T_m$) optimization, GC content regulation, and amplicon sizing.
* **Programming & Automation:** Python scripting (`primer3-py`, dictionary data structures) and R data visualization (`ggplot2`).

---

## 1. Python Automation Script (`primer_design.py`)
This script loads a target sequence fragment of the human *TP53* gene, applies stringent thermodynamic rules, and outputs a formatted report of the best primer pair.

### Installation & Execution
1. Install the required Python package:
   ```bash
   pip install primer3-py