# Radiation Analysis — Reference ET₀ Computation

Computes reference evapotranspiration (ET₀) and related radiation parameters from daily meteorological data using the **FAO-56 Penman-Monteith method**.

---

## Requirements

```
pip install -r requirements.txt
```

## Running the Script

```
python Radiation_Analysis.py
```

You will be prompted for two inputs:

1. **File path** — full path to your input `.xlsx` file (e.g. `D:/data/Book1.xlsx`)
2. **Site latitude** — in decimal degrees (e.g. `29.43`)

The output is saved in the **same directory as the input file**, with `_Computed` appended to the filename (e.g. `Book1_Computed.xlsx`).

---

## Input File Format

The input must be an **Excel file (`.xlsx`)** with the following **8 columns** in any order:

| Column | Description | Unit | Example |
|--------|-------------|------|---------|
| `DATE` | Calendar date | `YYYY-MM-DD` | `2021-01-01` |
| `JD` | Julian day (day of year) | Integer, 1–365 | `1` |
| `Tmax` | Daily maximum air temperature | °C | `16.0` |
| `Tmin` | Daily minimum air temperature | °C | `0.0` |
| `Rhmax` | Daily maximum relative humidity | % (0–100) | `100.0` |
| `Rhmin` | Daily minimum relative humidity | % (0–100) | `73.8` |
| `BSS` | Bright sunshine hours (actual sunshine duration) | Hours/day | `4.0` |
| `WS` | Wind speed measured at **3 m** height | km/h | `1.1` |

> **Note:** The script assumes wind speed (`WS`) is recorded at a **3-metre** measurement height and converts it internally to the standard 2-metre height required by FAO-56.

### Data Quality Notes

- `BSS` values are cleaned automatically (commas stripped, non-numeric values become `NaN`).
- Rows with `NaN` in any column may produce `NaN` in computed outputs — clean your data before running.
- All rows must represent **daily** observations.

### Site Latitude

The script prompts for the site latitude at startup:

```
Please enter the site latitude in decimal degrees (e.g. 29.43 for 29°26'N):
```

Enter a positive value for the Northern Hemisphere and a negative value for the Southern Hemisphere (e.g. `-33.87` for Sydney).

---

## Computed Output Columns

The output file contains all original columns plus the following computed fields:

| Column | Description | Unit |
|--------|-------------|------|
| `Tmean` | Mean daily temperature | °C |
| `U2(Cal)` | Wind speed adjusted to 2 m height | m/s |
| `Delta` | Slope of saturation vapour pressure curve | kPa/°C |
| `e(Tmax)` | Saturation vapour pressure at Tmax | kPa |
| `e(Tmin)` | Saturation vapour pressure at Tmin | kPa |
| `es(SVP)` | Mean saturation vapour pressure | kPa |
| `ea(AVP)` | Actual vapour pressure | kPa |
| `es-ea(VPD)` | Vapour pressure deficit | kPa |
| `dr` | Inverse relative distance Earth-Sun | — |
| `Declination` | Solar declination | radians |
| `Ws(Sun H A)` | Sunset hour angle | radians |
| `sin_term` | sin(φ)·sin(δ) intermediate term | — |
| `cos_term` | cos(φ)·cos(δ) intermediate term | — |
| `sin_Ws` | sin(Ws) intermediate term | — |
| `N(daylight_hours)` | Maximum possible sunshine duration | hours |
| `Ra` | Extraterrestrial radiation | MJ/m²/day |
| `Rs` | Incoming solar (shortwave) radiation | MJ/m²/day |
| `Rso` | Clear-sky solar radiation | MJ/m²/day |
| `Rns` | Net shortwave radiation | MJ/m²/day |
| `Rnl` | Net longwave radiation | MJ/m²/day |
| `Rnet` | Net radiation | MJ/m²/day |
| `et` | Reference evapotranspiration (ET₀) | mm/day |
| `PAR(MJ)` | Photosynthetically active radiation | MJ/m²/day |

---

## Sample Input Data

See `Book1.xlsx` for a reference dataset (117 daily records, Jan–Apr 2021, Kaul station).
