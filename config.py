# -*- coding: utf-8 -*-
"""
Configuration module for Food-eHANPP project.
Centralizes all file paths and data source configurations.
"""

import os
from pathlib import Path

# Base directory (repository root)
BASE_DIR = Path(__file__).parent.resolve()

# ============================================================================
# Data Input Paths (relative to project root)
# ============================================================================

# Main eHANPP dataset from Zenodo
EHANPP_DATA_FILE = BASE_DIR / 'embodied_HANPP_all_uses_incl_ap_all_cl_gl_resid_infra_by_animal_products_zenodo.csv'

# Food supply data
FOOD_SUPPLY_FILE = BASE_DIR / 'food_supply.csv'

# Look-up Excel file (from GitHub raw or local copy)
LOOKUP_FILE_URL = 'https://raw.githubusercontent.com/lisakaufmannsec/Food-eHANPP/main/look_up.xlsx'
LOOKUP_FILE_LOCAL = BASE_DIR / 'look_up.xlsx'

# GDD data files (extracted from downloaded archives)
GDD_DATA_DIR = BASE_DIR / 'GDD_data'

# Pre-computed GDD data files (from GitHub or local)
GDD_DATA_MEDIAN_FILE = BASE_DIR / 'GDD_data_collection_median_random.csv'
GDD_DATA_UPPER_FILE = BASE_DIR / 'GDD_data_collection_upperci_95_random.csv'
GDD_DATA_LOWER_FILE = BASE_DIR / 'GDD_data_collection_lowerci_95_random.csv'

# ============================================================================
# Output Configuration
# ============================================================================

# Output directory for figures
OUTPUT_DIR = BASE_DIR / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)

# ============================================================================
# Remote Data Sources
# ============================================================================

DATA_SOURCE_URL = 'https://raw.githubusercontent.com/lisakaufmannsec/Food-eHANPP/main'

# ============================================================================
# Helper Functions
# ============================================================================

def get_gdd_file(filename):
    """Get path to GDD data file (for extracted v*_cnty.csv files).
    
    Falls back to just the filename if GDD_DATA_DIR doesn't exist,
    allowing scripts to use their current working directory.
    """
    if GDD_DATA_DIR.exists():
        return GDD_DATA_DIR / filename
    return Path(filename)  # Fallback to relative path

def get_output_path(filename):
    """Get path for output file (figures, data exports)."""
    return OUTPUT_DIR / filename

def get_lookup_file():
    """Return path to lookup file for pandas.read_excel.
    
    Prefers local file if it exists, otherwise returns URL for remote access.
    """
    if LOOKUP_FILE_LOCAL.exists():
        return str(LOOKUP_FILE_LOCAL)
    return LOOKUP_FILE_URL

# Backward compatibility alias
def ensure_lookup_file():
    """Alias for get_lookup_file() for backward compatibility."""
    return get_lookup_file()

def get_gdd_precomputed_path(variant='median'):
    """Get path to pre-computed GDD data by variant.
    
    Args:
        variant: 'median', 'upper', or 'lower' for confidence intervals
    """
    variants = {
        'median': GDD_DATA_MEDIAN_FILE,
        'upper': GDD_DATA_UPPER_FILE,
        'lower': GDD_DATA_LOWER_FILE,
    }
    return variants.get(variant.lower(), GDD_DATA_MEDIAN_FILE)

# ============================================================================
# Legacy Compatibility (for existing code)
# ============================================================================

# For code using `path = os.getcwd()`
path = str(BASE_DIR)

# For code using `link = r'https://...'`
link = DATA_SOURCE_URL

# For code using relative filenames for output (GDD collection scripts)
def get_local_output(filename):
    """Get path for output file in current working directory (backward compat)."""
    return BASE_DIR / filename