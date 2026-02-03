# Assignment 2 - Numpy
import numpy as np

# Read the CSV
# Specify file name and delimiter (comma, duh)
import numpy as np

# Include columns for player name (3), season (1), and field goal stats (7, 8)
data = np.genfromtxt(r"C:\Users\camjh\Downloads\stats\full_stats.csv", delimiter=",", dtype=str, skip_header=1, usecols=(1, 3, 6, 7, 8, 19, 20, 21))

# Extract player names and seasons, other necessary stats
seasons = data[:, 0]
player_names = data[:, 1]

minutes = data[:, 2].astype(float) 
fgm = data[:, 3].astype(float) 
fga = data[:, 4].astype(float) 

steals = data[:, 5].astype(float) 
blocks = data[:, 6].astype(float)
points = data[:, 7].astype(float)
# Determine field goal accuracy for each player in each season
# Field Goal Accuracy = Field Goals Made / Field Goals Attempted
field_goal_accuracy = np.divide(fgm, fga, out=np.zeros_like(fgm), where=fga!=0)

# Determine average PPM for each player in each season
# PPM = (Points Scored / Minutes Played) * 48
ppm = np.divide(points, minutes, out=np.zeros_like(points), where=minutes!=0) * 48

# Determine block and steal per game for each player in each season
blocks_per_game = blocks 
steals_per_game = steals

print("\nAverage FG Accuracy, PPM, Blocks per Game, and Steals per Game for each player in each season:")
print("-" * 100)
for i in range(len(player_names)):
    print(f"{player_names[i]:30s} | {seasons[i]:10s} | FG%: {field_goal_accuracy[i]:.3f} | PPM: {ppm[i]:.2f} | BPG: {blocks_per_game[i]:.2f} | SPG: {steals_per_game[i]:.2f}")
print("-" * 100)