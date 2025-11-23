"""
Feature Engineering Module
Creates meaningful features from raw F1 race data for ML modeling
"""

import pandas as pd
import numpy as np


class F1FeatureEngineer:
    """Handles feature engineering for F1 prediction models"""
    
    def __init__(self):
        self.feature_columns = []
    
    def engineer_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Create comprehensive features from raw race data
        
        Args:
            df: Raw race results DataFrame
            
        Returns:
            DataFrame with engineered features
        """
        print("\n🔧 Engineering features...")
        
        df = df.copy()
        df = df.sort_values(['Year', 'Round'])
        
        # Convert numeric columns
        df['Position'] = pd.to_numeric(df['Position'], errors='coerce')
        df['GridPosition'] = pd.to_numeric(df['GridPosition'], errors='coerce')
        df['Points'] = pd.to_numeric(df['Points'], errors='coerce').fillna(0)
        
        # Rolling performance metrics
        df = self._add_rolling_metrics(df)
        
        # DNF analysis
        df = self._add_reliability_metrics(df)
        
        # Team performance
        df = self._add_team_metrics(df)
        
        # Circuit-specific performance
        df = self._add_circuit_metrics(df)
        
        # Qualifying performance
        df = self._add_qualifying_metrics(df)
        
        # Championship metrics
        df = self._add_championship_metrics(df)
        
        print(f"✓ Created {len(df.columns)} total columns")
        
        return df
    
    def _add_rolling_metrics(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add rolling statistics for recent performance"""
        print("  → Adding rolling metrics...")
        
        # Points trajectory (last 5 races)
        df['points_last_5'] = df.groupby('DriverNumber')['Points'].transform(
            lambda x: x.rolling(5, min_periods=1).mean()
        )
        
        df['points_last_3'] = df.groupby('DriverNumber')['Points'].transform(
            lambda x: x.rolling(3, min_periods=1).mean()
        )
        
        # Finishing position trend
        df['avg_position_last_5'] = df.groupby('DriverNumber')['Position'].transform(
            lambda x: x.rolling(5, min_periods=1).mean()
        )
        
        df['avg_position_last_3'] = df.groupby('DriverNumber')['Position'].transform(
            lambda x: x.rolling(3, min_periods=1).mean()
        )
        
        # Best position in last 5 races
        df['best_position_last_5'] = df.groupby('DriverNumber')['Position'].transform(
            lambda x: x.rolling(5, min_periods=1).min()
        )
        
        return df
    
    def _add_reliability_metrics(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add DNF and reliability metrics"""
        print("  → Adding reliability metrics...")
        
        # Mark DNFs
        df['is_dnf'] = df['Status'].apply(
            lambda x: 0 if 'Finished' in str(x) or '+' in str(x) else 1
        )
        
        # DNF rate (last 10 races)
        df['dnf_rate_last_10'] = df.groupby('DriverNumber')['is_dnf'].transform(
            lambda x: x.rolling(10, min_periods=1).mean()
        )
        
        # Career reliability
        df['career_completion_rate'] = df.groupby('DriverNumber')['is_dnf'].transform(
            lambda x: 1 - x.expanding().mean()
        )
        
        return df
    
    def _add_team_metrics(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add team-level performance metrics"""
        print("  → Adding team metrics...")
        
        # Team average points per race
        df['team_avg_points'] = df.groupby(['Year', 'Round', 'TeamName'])['Points'].transform('mean')
        
        # Team best position in race
        df['team_best_position'] = df.groupby(['Year', 'Round', 'TeamName'])['Position'].transform('min')
        
        # Team points trend
        df['team_points_last_5'] = df.groupby('TeamName')['Points'].transform(
            lambda x: x.rolling(5, min_periods=1).mean()
        )
        
        return df
    
    def _add_circuit_metrics(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add circuit-specific performance history"""
        print("  → Adding circuit-specific metrics...")
        
        # Wins at this circuit
        df['wins_at_circuit'] = df.groupby(['DriverNumber', 'Circuit'])['Position'].transform(
            lambda x: (x == 1).cumsum().shift(1).fillna(0)
        )
        
        # Average finish at this circuit
        df['avg_finish_at_circuit'] = df.groupby(['DriverNumber', 'Circuit'])['Position'].transform(
            lambda x: x.shift(1).expanding().mean()
        )
        
        # Podiums at this circuit
        df['podiums_at_circuit'] = df.groupby(['DriverNumber', 'Circuit'])['Position'].transform(
            lambda x: (x <= 3).cumsum().shift(1).fillna(0)
        )
        
        # Points at this circuit
        df['avg_points_at_circuit'] = df.groupby(['DriverNumber', 'Circuit'])['Points'].transform(
            lambda x: x.shift(1).expanding().mean().fillna(0)
        )
        
        return df
    
    def _add_qualifying_metrics(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add qualifying and race craft metrics"""
        print("  → Adding qualifying metrics...")
        
        # Grid position gain/loss
        df['grid_position_gain'] = df['GridPosition'] - df['Position']
        df['grid_position_gain'] = df['grid_position_gain'].fillna(0)
        
        # Average position gain
        df['avg_position_gain_last_5'] = df.groupby('DriverNumber')['grid_position_gain'].transform(
            lambda x: x.rolling(5, min_periods=1).mean()
        )
        
        # Average grid position
        df['avg_grid_last_5'] = df.groupby('DriverNumber')['GridPosition'].transform(
            lambda x: x.rolling(5, min_periods=1).mean()
        )
        
        return df
    
    def _add_championship_metrics(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add championship standing metrics"""
        print("  → Adding championship metrics...")
        
        # Cumulative season points
        df['cumulative_points'] = df.groupby(['Year', 'DriverNumber'])['Points'].cumsum()
        
        # Championship position
        df['championship_position'] = df.groupby(['Year', 'Round'])['cumulative_points'].rank(
            ascending=False, method='min'
        )
        
        # Points from leader
        df['points_from_leader'] = df.groupby(['Year', 'Round'])['cumulative_points'].transform(
            lambda x: x.max() - x
        )
        
        # Rate of points accumulation
        df['points_per_race'] = df['cumulative_points'] / df.groupby(['Year', 'DriverNumber']).cumcount().add(1)
        
        return df
    
    def get_feature_list(self) -> list:
        """Return list of engineered feature column names"""
        return [
            'points_last_5', 'points_last_3',
            'avg_position_last_5', 'avg_position_last_3',
            'best_position_last_5',
            'dnf_rate_last_10', 'career_completion_rate',
            'team_avg_points', 'team_best_position', 'team_points_last_5',
            'wins_at_circuit', 'avg_finish_at_circuit', 'podiums_at_circuit',
            'avg_points_at_circuit',
            'grid_position_gain', 'avg_position_gain_last_5', 'avg_grid_last_5',
            'cumulative_points', 'championship_position', 'points_from_leader',
            'points_per_race', 'GridPosition'
        ]


def main():
    """Main execution function"""
    import os
    
    print("🔧 F1 Championship Predictor - Feature Engineering")
    print("=" * 60)
    
    # Load raw data
    data_path = 'data/f1_historical_data.csv'
    
    if not os.path.exists(data_path):
        print(f"❌ Error: {data_path} not found!")
        print("Please run data_collection.py first.")
        return
    
    print(f"📂 Loading data from {data_path}...")
    df = pd.read_csv(data_path)
    print(f"✓ Loaded {len(df)} race entries")
    
    # Engineer features
    engineer = F1FeatureEngineer()
    enriched_df = engineer.engineer_features(df)
    
    # Save enriched data
    output_path = 'data/f1_enriched_data.csv'
    enriched_df.to_csv(output_path, index=False)
    print(f"\n💾 Saved enriched data to: {output_path}")
    
    # Display summary
    print("\n📊 Feature Engineering Summary:")
    print(f"   Total features: {len(enriched_df.columns)}")
    print(f"   ML features: {len(engineer.get_feature_list())}")
    print(f"   Data shape: {enriched_df.shape}")
    
    print("\n✅ Feature engineering complete!")


if __name__ == '__main__':
    main()
