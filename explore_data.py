"""
Initial Data Exploration Script
Quick script to test FastF1 connection and explore available data
"""

import fastf1
import pandas as pd

# Enable cache
fastf1.Cache.enable_cache('data/cache/')

print("🏎️  F1 Data Exploration")
print("=" * 60)

# Load a recent race session
print("\n📊 Loading 2024 Bahrain Grand Prix...")
session = fastf1.get_session(2024, 'Bahrain', 'R')
session.load()

print("\n✓ Session loaded successfully!")

# Explore drivers
print("\n🏁 Drivers in this race:")
print(f"   Total drivers: {len(session.drivers)}")
print(f"   Driver numbers: {sorted(session.drivers)}")

# Explore results
print("\n🏆 Race Results:")
results = session.results[['DriverNumber', 'Abbreviation', 'TeamName', 'Position', 'Points']]
print(results.to_string(index=False))

# Laps data
print(f"\n📈 Total laps recorded: {len(session.laps)}")
print(f"   Lap data shape: {session.laps.shape}")

# Weather info
if hasattr(session, 'weather_data'):
    print("\n🌤️  Weather data available")

print("\n✅ Exploration complete!")
print("\nNext steps:")
print("  1. Run: python src/data_collection.py")
print("  2. Run: python src/feature_engineering.py")
print("  3. Run: python src/train_model.py")
