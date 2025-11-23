import fastf1
import pandas as pd

print(f"FastF1 Version: {fastf1.__version__}")

def check_season(year):
    print(f"\nChecking {year} season...")
    try:
        schedule = fastf1.get_event_schedule(year)
        print(f"Schedule found: {len(schedule)} events")
        if not schedule.empty:
            print(schedule[['RoundNumber', 'EventName', 'EventDate']].head())
            
            # Try to load one race
            print(f"Attempting to load {year} Round 1...")
            race = fastf1.get_session(year, 1, 'R')
            race.load(laps=False, telemetry=False, weather=False, messages=False)
            print("Session loaded successfully")
            print(race.results.head(2))
    except Exception as e:
        print(f"Error checking {year}: {e}")

check_season(2024)
check_season(2025)
