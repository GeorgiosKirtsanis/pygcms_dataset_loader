# Py-GC/MS Dataset Loader

Python-based dataset loader for Py-GC/MS dataset of bacterial species stored in HDF5 format.



---



## Dataset Information

* **Name:** Py-GC/MS Dataset for the Classification of Bacterial Species
* **Version:** 1.0
* **Date:** 2026-04
* **Source:** Zenodo
* **DOI:** [https://doi.org/10.5281/zenodo.19659865](https://doi.org/10.5281/zenodo.19659865)
* **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)



---



## Main Script Features

- Load 2D GCxMS chromatograms
- Load 26 FAME features
- Extract structured labels:
  - bacterial class
  - Gram type
  - concentration level
- Generate dataset summary (attributes, samples, classes, distributions)
- Visualize random chromatogram samples
- Return ready-to-use arrays (X, y) for ML/DL pipelines



---



## File Structure

```bash
pygcms_dataset_loader/
│
├── pygcms_dataset/
│   ├── __init__.py
│   ├── loader.py
│   └── visualization.py
│
├── main.py
├── requirements.txt
├── py_gc_ms_dataset_bacterial_species_v1.h5  ← HD5F dataset file must be placed here
├── .gitignore
└── README.md
```



---



## Conda Environment Setup 

1. Download Anaconda ([https://anaconda.org/](https://anaconda.org/))
2. Open Anaconda Prompt
3. Run the following commands

```bash
# create environment
conda create -n pygcms_env python=3.10
# activate environment
conda activate pygcms_env
```



---



## Requiremets Installation

```bash
# navigate to pygcms_dataset_loader folder
cd path/to/pygcms_dataset_loader 
# install requirements
pip install -r requirements.txt
```



---



## Usage

```bash
# run main 
python main.py
```



---



## Developers

* Georgios Kirtsanis, [https://github.com/GeorgiosKirtsanis](https://github.com/GeorgiosKirtsanis)
* Georgios Dolias, [https://github.com/GeorgiosDolias](https://github.com/GeorgiosDolias)
* Konstantinos Ioannidis, [https://github.com/kioannid-iti](https://github.com/kioannid-iti)



---
