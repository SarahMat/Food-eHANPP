# Food-eHANPP

This repository contains data and codes for the calculation of urban and rural Food-eHANPP.

READ ME:

This repository contains data and code for the calculation of urban and rural Food-eHANPP between 1990 and 2020 for 191 countries. The methods and results are presented in the manuscript “Income level and urbanization shape food-related pressures on ecosystems” (currently under review). The underlying product-level eHANPP dataset is described in a ‘Data in Brief’ (https://doi.org/10.1016/j.dib.2023.109725). Updates to the dataset are described in the above-mentioned manuscript and the code and the resulting dataset available on Zenodo (https://zenodo.org/records/17467782). The provided code in this repository explicitly refers to the differentiation between urban and rural food supply and Food-eHANPP, which is the main research presented in the manuscript. The programming language is Python (3.12.9). Required packages are dask, pandas, numpy and matplotlib.

For the reproduction of results, the Global Dietary Database (GDD; Zip-File) must be downloaded (requires a login on https://globaldietarydatabase.org/); the country-level estimates extracted and the relevant data selected by running the three "GDD_data_collection" python scripts. The uploaded code uses randomly generated data of urban and rural dietary intake that replaces the actual GGD urban and rural dietary intake data.

**GDD Data Collection Scripts:**
If you need to regenerate the GDD data, run the three collection scripts:
```
python GDD_data_collection_median.py
python GDD_data_collection_lowerci_95.py
python GDD_data_collection_upperci_95.py
```
By default, these scripts look for GDD CSV files in a `GDD_data/` subdirectory. To customize the path, edit `GDD_DATA_DIR` in `config.py`.

## Instructions:

### 1. Set up environment

To guarantee that the script correctly executes, set up a Python environment via conda from the provided environment.yml:

    conda env create -f environment.yml

    conda activate foodhanpp

You can also use a different environment manager, but be advised that the code has only been tested for correctness for the provided package versions.

### 2. Download Data

a) Product-level eHANPP dataset including end-use: embodied_HANPP_all_uses_incl_ap_all_cl_gl_resid_infra_by_animal_products_zenodo.csv (https://zenodo.org/records/17467782/files/embodied_HANPP_all_uses_incl_ap_all_cl_gl_resid_infra_by_animal_products_zenodo.csv?download=1)
  The updated code is also provided on Zenodo: https://zenodo.org/records/17467782

b) Food supply data: food_supply.csv: extracted data from the ‘Metabalances’ --> Stored as Zipfile on Github (https://github.com/lisakaufmannsec/Food-eHANPP/blob/main/food_supply.zip)
= Reconstruction of FAOSTAT food supply balances aligning old (prior to 2010) and new (2010 and later) methodology. The code for the construction of ‘Metabalances’ is part of the product-level HANPP data incl. end-uses provided on Zenodo: https://zenodo.org/records/17467782

### 3. Run the code that performs calculations and plots figures

Run the main calculation script, e.g. via

    python MAIN_CALCULATION_AND_FIGURES.PY

This is the main calculation code. Inputs are:

•	Product-level eHANPP incl. end-use dataset (see above)

•	Food supply (see above)

•	Three random GDD data collections representing the median (=here: mean), lower uncertainty interval (2.5°) for mean intake and the upper uncertainty interval (97.5°) for mean intake (replacing original data); no action required

•	Five sheets stored in look_up.xlsx containing country groups, food groups, urban and total population, dry matter content and calorie content; no action required

While the product-level eHANPP dataset (Zenodo) and food supply (Github) have to be downloaded, the remaining inputs are linked to Github and do not require any changes in the code. The script automatically detects its location and configures paths relative to the project root.

**Path Configuration:**
All file paths are centralized in `config.py`. By default:
- Input files are expected in the project root directory
- Figures are saved to the `output/` subdirectory (auto-created)
- Lookup data is fetched from GitHub if not available locally

To customize paths, edit the constants in `config.py`:
```python
EHANPP_DATA_FILE = Path('/custom/path/to/data.csv')
OUTPUT_DIR = Path('/custom/output/directory')
```

**Note:** When using randomly generated urban/rural differences, result figures will deviate from the article figures.

The expected run time is: c. 5-10 minutes
