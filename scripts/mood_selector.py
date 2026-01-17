# mood_selector.py
import pandas as pd

# Load the dataset
df = pd.read_parquet(r"C:\OpenAI\data\train-00000-of-00001.parquet")  # Use full path   df = your complete kural dataset in memory.

# Function to find Kurals by mood keyword in the "Couplet" or "Vilakam"
def find_kurals_by_mood(mood):
    results = df[df['Couplet'].str.contains(mood, case=False, na=False)] # results = rows matching the mood.
    return results[['Kural', 'Vilakam']]

# Ask user for mood
mood = input("Enter a mood: ").strip()

kurals = find_kurals_by_mood(mood)

if kurals.empty:
    print(f"No Kurals found for mood '{mood}'.")
else:
    for idx, row in kurals.iterrows(): #iterrows()=> loop through each row in the table  one by one and gives the idx = row number (0,1,2,3,…)   row = the actual data in that row  
        print(f"\nKural: {row['Kural']}\nVilakam: {row['Vilakam']}")
