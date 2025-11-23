"""
F1 Data Collection Module
Collects historical F1 race data using the FastF1 API
"""

import fastf1
import pandas as pd
import os
from typing import List
import warnings
warnings.filterwarnings('ignore')


class F1DataCollector:
    """Handles F1 data collection from FastF1 API"""
    
    def __init__(self, cache_dir='data/cache'):
        """Initialize data collector with cache directory"""
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
        fastf1.Cache.enable_cache(cache_dir)
        print(f"✓ FastF1 cache enabled at: {cache_dir}")
    
    def collect_season_data(self, year: int) -> pd.DataFrame:
        """
        Collect comprehensive data for an entire F1 season
        
        Args:
            year: Season year (e.g., 2024)
            
        Returns:
            DataFrame with race results and metadata
        """
        print(f"\n📊 Collecting data for {year} season...")
        
        schedule = fastf1.get_event_schedule(year)
        all_races = []
        
        for idx, event in schedule.iterrows():
            # Skip testing sessions
            if event['EventFormat'] == 'testing':
                continue
            
            try:
                print(f"  → Loading {event['EventName']}...", end=' ')
                
                # Get race session
                race = fastf1.get_session(year, event['EventName'], 'R')
                race.load()
                
                # Extract race results
                results = race.results[[
                    'DriverNumber', 'Abbreviation', 'TeamName', 
                    'Position', 'Points', 'GridPosition', 'Status'
                ]].copy()
                
                # Add race metadata
                results['Year'] = year
                results['Round'] = event['RoundNumber']
                results['Circuit'] = event['Location']
                results['RaceName'] = event['EventName']
                results['Country'] = event['Country']
                
                all_races.append(results)
                print(f"✓ ({len(results)} drivers)")
                
            except Exception as e:
                print(f"✗ Error: {str(e)}")
                continue
        
        if not all_races:
            raise ValueError(f"No race data collected for {year}")
        
        season_df = pd.concat(all_races, ignore_index=True)
        print(f"\n✓ Collected {len(season_df)} race entries from {len(all_races)} races")
        
        return season_df
    
    def collect_multiple_seasons(self, years: List[int]) -> pd.DataFrame:
        """
        Collect data for multiple seasons
        
        Args:
            years: List of season years
            
        Returns:
            Combined DataFrame with all seasons
        """
        all_seasons = []
        
        for year in years:
            try:
                season_df = self.collect_season_data(year)
                all_seasons.append(season_df)
            except Exception as e:
                print(f"⚠️  Failed to collect {year} season: {e}")
                continue
        
        if not all_seasons:
            raise ValueError("No data collected for any season")
        
        historical_data = pd.concat(all_seasons, ignore_index=True)
        print(f"\n✅ Total historical data: {len(historical_data)} entries")
        
        return historical_data
    
    def save_data(self, df: pd.DataFrame, filename: str):
        """Save DataFrame to CSV"""
        filepath = os.path.join('data', filename)
        os.makedirs('data', exist_ok=True)
        df.to_csv(filepath, index=False)
        print(f"💾 Saved to: {filepath}")
        

def main():
    """Main execution function"""
    print("🏎️  F1 Championship Predictor - Data Collection")
    print("=" * 60)
    
    # Initialize collector
    collector = F1DataCollector()
    
    # Define seasons to collect
    seasons = [2024, 2025]
    
    # Collect historical data
    historical_data = collector.collect_multiple_seasons(seasons)
    
    # Display summary
    print("\n📈 Data Summary:")
    print(f"   Total races: {historical_data['RaceName'].nunique()}")
    print(f"   Total drivers: {historical_data['DriverNumber'].nunique()}")
    print(f"   Total teams: {historical_data['TeamName'].nunique()}")
    print(f"   Years covered: {sorted(historical_data['Year'].unique())}")
    
    # Save collected data
    collector.save_data(historical_data, 'f1_historical_data.csv')
    
    # Display sample
    print("\n📋 Sample data:")
    print(historical_data.head(10))
    
    print("\n✅ Data collection complete!")


if __name__ == '__main__':
    main()
