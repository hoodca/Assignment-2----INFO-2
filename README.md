# Assignment-2----INFO-2
# Basketball Player Stats Analysis

## Overview

This Python script uses the NumPy library to analyze basketball player statistics from a CSV file. It calculates key performance metrics for each player in each season, including field goal accuracy, points per minute (scaled to a standard 48-minute game), blocks per game, and steals per game.

The script handles raw CSV data, extracts relevant columns, performs numerical computations, and prints a formatted summary of these statistics for each player-season combination.

---

## Detailed Description

### 1. Data Input

- Reads data from a CSV file located at:
```
C:\Users\camjh\Downloads\stats\full_stats.csv
```
- Uses `np.genfromtxt` to load specific columns from the CSV:
- Season (column index 1)
- Player name (column index 3)
- Minutes played (column index 6)
- Field goals made (FGM) (column index 7)
- Field goals attempted (FGA) (column index 8)
- Steals (column index 19)
- Blocks (column index 20)
- Points scored (column index 21)
- Data is loaded as strings initially, then converted to appropriate numeric types for calculations.

### 2. Data Extraction and Conversion

- Extracts arrays for:
- Seasons
- Player names
- Minutes played (converted to float)
- Field goals made and attempted (converted to float)
- Steals, blocks, and points (converted to float)

### 3. Calculations

- **Field Goal Accuracy (FG%)**  
Calculated as the ratio of field goals made to field goals attempted.  
Formula:  
```
python FG% = FGM / FGA
```

- Handles division by zero safely by outputting zero where attempts are zero.

### Points Per Minute (PPM) scaled to 48 minutes

Measures scoring efficiency normalized to a full game length (48 minutes).  
**Formula:**

```
python PPM = (Points / Minutes) * 48
```
Division by Zero Handling
When minutes played = 0, all per‑minute or per‑48‑minute statistics are safely set to 0 to avoid division errors.

Blocks Per Game (BPG) & Steals Per Game (SPG)
These values are taken directly from the dataset’s blocks and steals columns.

Output Format
The program prints a formatted table to the console.
Each row represents a player-season record with the following fields:

- Field	Description	Formatting
- Player Name	Full player name	Left‑aligned, 30 characters wide\
- Season	Season label (e.g., 2018-19)	10 characters wide
- Field Goal Percentage	Computed FG%	3 decimal places
- Points Per 48 Minutes	Scaled scoring rate	2 decimal places
- Blocks Per Game (BPG)	Blocks per game	2 decimal places
- Steals Per Game (SPG)	Steals per game	2 decimal places
