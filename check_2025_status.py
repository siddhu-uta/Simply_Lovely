import pandas as pd

try:
    df = pd.read_csv('data/f1_historical_data.csv')
    df_2025 = df[df['Year'] == 2025]
    
    if df_2025.empty:
        print("No data found for 2025.")
    else:
        max_round = df_2025['Round'].max()
        latest_race = df_2025[df_2025['Round'] == max_round]['RaceName'].iloc[0]
        print(f"Latest 2025 Data: Round {max_round} - {latest_race}")
        print("\nRaces included in 2025:")
        races = df_2025[['Round', 'RaceName']].drop_duplicates().sort_values('Round')
        print(races.to_string(index=False))

except Exception as e:
    print(f"Error: {e}")
