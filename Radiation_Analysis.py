import pandas as pd
from pathlib import Path
import numpy as np
from math import exp, log, sin, cos, acos, tan, pi

# Load the input data
input_file_path = input("Please enter the file path: ")
file_path = Path(input_file_path)

if file_path.is_file():
    df = pd.read_excel(file_path)
else:
    print("Error: The specified file does not exist.")

# Check data types
print(df.dtypes)

# ------------------ CLEAN BSS COLUMN ------------------ #
# Convert 'BSS' column to float
df['BSS'] = df['BSS'].astype(str).str.strip()  # Remove spaces
df['BSS'] = df['BSS'].str.replace(',', '', regex=False)  # Remove commas if any
df['BSS'] = pd.to_numeric(df['BSS'], errors='coerce')  # Convert to float (invalid parsing becomes NaN)

# Constants
latitude = float(input("Please enter the site latitude in decimal degrees (e.g. 29.43 for 29°26'N): "))
phi = np.radians(latitude)
Gsc = 0.082  # Solar constant (MJ/m^2/min)
psy_const = 0.07  # Psychrometric constant

# Tmean
df['Tmean'] = (df['Tmax'] + df['Tmin']) / 2

# U2 (Wind speed correction)
df['U2(Cal)'] = (4.87 * df['WS'] * (5 / 18)) / np.log(67.8 * 3 - 5.42)

# Δ(Delta)
df['Delta'] = (4098 * 0.6108 * np.exp(17.27 * df['Tmean'] / (df['Tmean'] + 237.3))) / (df['Tmean'] + 237.3) ** 2

# e(Tmax) and e(Tmin)
df['e(Tmax)'] = 0.6108 * np.exp(17.27 * df['Tmax'] / (237.3 + df['Tmax']))
df['e(Tmin)'] = 0.6108 * np.exp(17.27 * df['Tmin'] / (237.3 + df['Tmin']))

# es(SVP) and ea(AVP)
df['es(SVP)'] = (df['e(Tmax)'] + df['e(Tmin)']) / 2
df['ea(AVP)'] = (df['e(Tmax)'] * df['Rhmin'] / 100 + df['e(Tmin)'] * df['Rhmax'] / 100) / 2

# es - ea (VPD)
df['es-ea(VPD)'] = df['es(SVP)'] - df['ea(AVP)']

# dr (Inverse relative distance Earth-Sun)
df['dr'] = 1 + 0.033 * np.cos(2 * pi * df['JD'] / 365)

# Declination
df['Declination'] = 0.409 * np.sin(2 * pi * df['JD'] / 365 - 1.39)

# Ws (Sunset hour angle)
df['Ws(Sun H A)'] = np.arccos(-np.tan(0.39) * np.tan(df['Declination']))

# sin_term, cos_term, sin_Ws
df['sin_term'] = np.sin(0.39) * np.sin(df['Declination'])
df['cos_term'] = np.cos(0.39) * np.cos(df['Declination'])
df['sin_Ws'] = np.sin(df['Ws(Sun H A)'])

# Daylight hours (N)
df['N(daylight_hours)'] = 24 / pi * df['Ws(Sun H A)']

# Ra (Extraterrestrial radiation)
df['Ra'] = 24 * (60 / pi) * Gsc * df['dr'] * (df['Ws(Sun H A)'] * df['sin_term'] + df['cos_term'] * df['sin_Ws'])

# Rs (Shortwave radiation)
df['Rs'] = (0.35 + 0.5 * df['BSS'] / df['N(daylight_hours)']) * df['Ra']

# Rso (Clear-sky radiation)
df['Rso'] = (0.3 + 0.5) * df['N(daylight_hours)']

# Rns (Net shortwave radiation)
df['Rns'] = (1 - 0.23) * df['Rs']

# Rnl (Net longwave radiation)
df['Rnl'] = (4.903 * 10 ** -9) * (((df['Tmax'] + 273.16) ** 4 + (df['Tmin'] + 273.16) ** 4) / 2) * \
            (0.34 - 0.14 * np.sqrt(df['ea(AVP)'])) * (1.35 * df['Rs'] / df['Rso'] - 0.35)

# Rnet (Net radiation)
df['Rnet'] = df['Rns'] - df['Rnl']

# Evapotranspiration (et)
df['et'] = (0.408 * df['Delta'] * df['Rnet'] + (psy_const * (900 / (df['Tmean'] + 273)) * df['U2(Cal)'] * df['es-ea(VPD)'])) / \
           (df['Delta'] + psy_const * (1 + 0.34 * df['U2(Cal)']))

# PAR (Photosynthetically active radiation)
df['PAR(MJ)'] = 0.47 * df['Rns']

# Save to Excel
output_file = file_path.parent / (file_path.stem + '_Computed.xlsx')
df.to_excel(output_file, index=False)

print(f"✅ Data processed and saved to {output_file}")
