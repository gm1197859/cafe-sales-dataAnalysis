"""Compatibility wrapper: standardization occurs in clean_data before analysis."""
from .data_cleaning import clean_data

def standardize_data(df):
    """Return standardized data and its cleaning audit."""
    return clean_data(df)
