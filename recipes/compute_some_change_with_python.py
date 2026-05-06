# -*- coding: utf-8 -*-
import dataiku
import pandas as pd, numpy as np
from dataiku import pandasutils as pdu

# Read recipe inputs
country_gdp_prepared = dataiku.Dataset("country_gdp_prepared")
country_gdp_prepared_df = country_gdp_prepared.get_dataframe()


# Compute recipe outputs from inputs
# TODO: Replace this part by your actual code that computes the output, as a Pandas dataframe
# NB: DSS also supports other kinds of APIs for reading and writing data. Please see doc.
# blah blah blah some new comment
some_change_with_python_df = country_gdp_prepared_df # For this sample code, simply copy input to output


# Write recipe outputs
some_change_with_python = dataiku.Dataset("some_change_with_python")
some_change_with_python.write_with_schema(some_change_with_python_df)
