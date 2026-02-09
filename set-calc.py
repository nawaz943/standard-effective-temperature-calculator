import pandas as pd
from pythermalcomfort.models import set_tmp

# 1. Load the Excel file
# Replace 'your_file.xlsx' with your actual filename
df = pd.read_excel("input-file.xlsx")

# 2. Calculate SET for all rows at once
# Ensure the column names in [''] match your Excel headers exactly
results = set_tmp(
    tdb=df['temp_c'].values, 
    tr=df['radiant_temp_c'].values, 
    v=df['velocity'].values, 
    rh=df['humidity'].values, 
    met=df['met'].values,  # You can also use a column like df['met'].values
    clo=df['clo'].values,   # You can also use a column like df['clo'].values
    limit_inputs=False      # This allows calculations outside ASHRAE limits
)

# 3. Add the result back to a new column
df['SET_Celsius'] = results.set

# 4. Save back to Excel
df.to_excel("calculated_results.xlsx", index=False)
print("Done! Saved to calculated_results.xlsx")
