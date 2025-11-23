"""
Prediction Module
Makes real-time championship predictions using trained models
"""

import pandas as pd
import numpy as np
import pickle
from typing import Dict
from train_model import F1ModelTrainer


class F1ChampionshipPredictor:
    """Handles championship predictions"""
    
    def __init__(self, model_path='models/f1_championship_model.pkl'):
        """Load trained model"""
        self.trainer = F1ModelTrainer()
        self.trainer.load_model(model_path)
    
    def predict_championship_standings(
        self,
        current_data: pd.DataFrame,
        current_round: int = None
    ) -> pd.DataFrame:
        """
        Predict championship standings based on current state
        
        Args:
            current_data: DataFrame with current season data (enriched)
            current_round: Current round number (if None, uses latest)
            
        Returns:
            DataFrame with predictions sorted by probability
        """
        if current_round is None:
            current_round = current_data['Round'].max()
        
        print(f"\n🔮 Predicting championship standings after Round {current_round}...")
        
        # Filter to current round
        latest_standings = current_data[current_data['Round'] == current_round].copy()
        
        # Prepare features
        X_current = latest_standings[self.trainer.feature_columns]
        
        # Make predictions
        probabilities = self.trainer.best_model.predict_proba(X_current)[:, 1]
        
        # Create results DataFrame
        predictions = pd.DataFrame({
            'DriverNumber': latest_standings['DriverNumber'].values,
            'Driver': latest_standings['Abbreviation'].values,
            'Team': latest_standings['TeamName'].values,
            'CurrentPoints': latest_standings['cumulative_points'].values,
            'ChampionshipProbability': probabilities * 100,  # Convert to percentage
            'CurrentPosition': latest_standings['championship_position'].values
        })
        
        predictions = predictions.sort_values('ChampionshipProbability', ascending=False)
        predictions['PredictedRank'] = range(1, len(predictions) + 1)
        
        print(f"✓ Predictions generated for {len(predictions)} drivers")
        
        return predictions
    
    def simulate_race_outcome(
        self,
        driver_stats: pd.Series,
        num_simulations: int = 1000
    ) -> Dict:
        """
        Monte Carlo simulation for single race outcome
        
        Args:
            driver_stats: Driver statistics for the race
            num_simulations: Number of simulations to run
            
        Returns:
            Dictionary with simulation results
        """
        positions = []
        
        for _ in range(num_simulations):
            # Simulate position based on historical performance
            mean_pos = driver_stats.get('avg_position_last_5', 10)
            std_dev = 3.0
            
            simulated_pos = np.random.normal(mean_pos, std_dev)
            simulated_pos = max(1, min(20, int(simulated_pos)))
            
            positions.append(simulated_pos)
        
        # Calculate statistics
        return {
            'expected_position': np.mean(positions),
            'std_dev': np.std(positions),
            'podium_probability': (np.array(positions) <= 3).mean() * 100,
            'points_probability': (np.array(positions) <= 10).mean() * 100
        }
    
    def display_predictions(self, predictions: pd.DataFrame):
        """Display predictions in a formatted table"""
        print("\n" + "=" * 90)
        print("🏆 F1 CHAMPIONSHIP PREDICTIONS")
        print("=" * 90)
        print(f"{'Rank':<6} {'Driver':<10} {'Team':<25} {'Points':<8} {'Probability':<12} {'Current Pos'}")
        print("-" * 90)
        
        for _, row in predictions.head(10).iterrows():
            print(
                f"{int(row['PredictedRank']):<6} "
                f"{row['Driver']:<10} "
                f"{row['Team'][:24]:<25} "
                f"{int(row['CurrentPoints']):<8} "
                f"{row['ChampionshipProbability']:>6.2f}%     "
                f"{int(row['CurrentPosition'])}"
            )
        
        print("=" * 90)


def main():
    """Main execution function"""
    import os
    from data_collection import F1DataCollector
    from feature_engineering import F1FeatureEngineer
    
    print("🔮 F1 Championship Predictor - Predictions")
    print("=" * 60)
    
    # Check if model exists
    model_path = 'models/f1_championship_model.pkl'
    if not os.path.exists(model_path):
        print(f"❌ Error: Model not found at {model_path}")
        print("Please run train_model.py first.")
        return
    
    # Ask for prediction year and round
    print("\nEnter prediction parameters:")
    year = int(input("  Year (e.g., 2024): ") or 2024)
    round_num = int(input("  Round number (e.g., 10): ") or 10)
    
    print(f"\n📊 Collecting data for {year} season...")
    
    # Collect current season data
    collector = F1DataCollector()
    try:
        current_data = collector.collect_season_data(year)
    except Exception as e:
        print(f"❌ Error collecting data: {e}")
        return
    
    # Engineer features
    print("\n🔧 Engineering features...")
    engineer = F1FeatureEngineer()
    current_data = engineer.engineer_features(current_data)
    
    # Make predictions
    predictor = F1ChampionshipPredictor(model_path)
    predictions = predictor.predict_championship_standings(current_data, round_num)
    
    # Display results
    predictor.display_predictions(predictions)
    
    # Save predictions
    output_path = f'data/predictions_{year}_round_{round_num}.csv'
    predictions.to_csv(output_path, index=False)
    print(f"\n💾 Predictions saved to: {output_path}")
    
    print("\n✅ Prediction complete!")


if __name__ == '__main__':
    main()
