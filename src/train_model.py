"""
Model Training Module
Trains ML models to predict F1 championship outcomes
"""

import pandas as pd
import numpy as np
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns


class F1ModelTrainer:
    """Handles ML model training for championship prediction"""
    
    def __init__(self):
        self.models = {}
        self.best_model = None
        self.feature_columns = None
    
    def create_championship_targets(self, df: pd.DataFrame, races_ahead: int = 5) -> pd.DataFrame:
        """
        Create target variable: Will driver be in top 3 after N races?
        
        Args:
            df: Enriched DataFrame with features
            races_ahead: Number of races to look ahead
            
        Returns:
            DataFrame with target variable
        """
        print(f"\n🎯 Creating championship targets ({races_ahead} races ahead)...")
        
        df = df.copy()
        df = df.sort_values(['Year', 'Round'])
        
        # Calculate future points
        df['future_points'] = df.groupby(['Year', 'DriverNumber'])['cumulative_points'].shift(-races_ahead)
        
        # Rank drivers by future points
        df['future_rank'] = df.groupby(['Year', 'Round'])['future_points'].rank(
            ascending=False, method='min'
        )
        
        # Binary target: Top 3 championship contender
        df['is_top3_contender'] = (df['future_rank'] <= 3).astype(int)
        
        # Remove rows without future data
        df_clean = df[df['future_points'].notna()].copy()
        
        print(f"✓ Created targets for {len(df_clean)} samples")
        print(f"   Top 3 contenders: {df_clean['is_top3_contender'].sum()}")
        print(f"   Others: {(1 - df_clean['is_top3_contender']).sum()}")
        
        return df_clean
    
    def prepare_data(self, df: pd.DataFrame, feature_columns: list):
        """
        Prepare training and test datasets
        
        Args:
            df: DataFrame with features and targets
            feature_columns: List of feature column names
            
        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        print("\n📊 Preparing training/test datasets...")
        
        # Remove rows with missing features
        df_clean = df[feature_columns + ['is_top3_contender']].dropna()
        
        X = df_clean[feature_columns]
        y = df_clean['is_top3_contender']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        print(f"✓ Training set: {len(X_train)} samples")
        print(f"✓ Test set: {len(X_test)} samples")
        print(f"   Train class distribution: {y_train.value_counts().to_dict()}")
        print(f"   Test class distribution: {y_test.value_counts().to_dict()}")
        
        self.feature_columns = feature_columns
        
        return X_train, X_test, y_train, y_test
    
    def train_models(self, X_train, y_train, X_test, y_test):
        """
        Train multiple ML models and compare performance
        
        Args:
            X_train, y_train: Training data
            X_test, y_test: Test data
        """
        print("\n🤖 Training models...")
        print("=" * 60)
        
        # Define models
        model_configs = {
            'Random Forest': RandomForestClassifier(
                n_estimators=200,
                max_depth=10,
                min_samples_split=10,
                random_state=42,
                n_jobs=-1
            ),
            'Gradient Boosting': GradientBoostingClassifier(
                n_estimators=200,
                max_depth=5,
                learning_rate=0.1,
                random_state=42
            ),
            'XGBoost': XGBClassifier(
                n_estimators=200,
                max_depth=5,
                learning_rate=0.1,
                random_state=42,
                eval_metric='logloss'
            )
        }
        
        results = {}
        
        for name, model in model_configs.items():
            print(f"\n🔧 Training {name}...")
            
            # Train model
            model.fit(X_train, y_train)
            
            # Make predictions
            y_pred = model.predict(X_test)
            y_pred_proba = model.predict_proba(X_test)[:, 1]
            
            # Calculate metrics
            accuracy = accuracy_score(y_test, y_pred)
            auc = roc_auc_score(y_test, y_pred_proba)
            
            results[name] = {
                'accuracy': accuracy,
                'auc': auc,
                'model': model
            }
            
            print(f"  ✓ Accuracy: {accuracy:.3f}")
            print(f"  ✓ AUC-ROC: {auc:.3f}")
            print(f"\n  Classification Report:")
            print(classification_report(y_test, y_pred, target_names=['Not Top 3', 'Top 3']))
            
            self.models[name] = model
        
        # Select best model based on AUC
        best_name = max(results.items(), key=lambda x: x[1]['auc'])[0]
        self.best_model = results[best_name]['model']
        
        print(f"\n🏆 Best model: {best_name} (AUC: {results[best_name]['auc']:.3f})")
        
        return results
    
    def plot_feature_importance(self, save_path='models/feature_importance.png'):
        """Plot and save feature importance"""
        if self.best_model is None:
            print("⚠️  No model trained yet!")
            return
        
        print("\n📊 Generating feature importance plot...")
        
        # Get feature importances
        importances = self.best_model.feature_importances_
        indices = np.argsort(importances)[::-1]
        
        # Plot
        plt.figure(figsize=(12, 8))
        plt.title("Feature Importances - Championship Prediction", fontsize=16, fontweight='bold')
        
        # Create bar plot
        positions = range(len(importances))
        plt.bar(positions, importances[indices], color='steelblue', alpha=0.8, edgecolor='black')
        
        plt.xticks(
            positions,
            [self.feature_columns[i] for i in indices],
            rotation=45,
            ha='right'
        )
        plt.xlabel('Features', fontsize=12)
        plt.ylabel('Importance', fontsize=12)
        plt.tight_layout()
        
        # Save
        os.makedirs('models', exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved to: {save_path}")
        
        plt.close()
        
        # Print top features
        print("\n🔝 Top 10 Most Important Features:")
        for i, idx in enumerate(indices[:10], 1):
            print(f"   {i}. {self.feature_columns[idx]}: {importances[idx]:.4f}")
    
    def save_model(self, model_path='models/f1_championship_model.pkl'):
        """Save best model to disk"""
        if self.best_model is None:
            print("⚠️  No model to save!")
            return
        
        os.makedirs('models', exist_ok=True)
        
        # Save model and feature columns
        model_data = {
            'model': self.best_model,
            'feature_columns': self.feature_columns
        }
        
        with open(model_path, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"\n💾 Model saved to: {model_path}")
    
    def load_model(self, model_path='models/f1_championship_model.pkl'):
        """Load trained model from disk"""
        with open(model_path, 'rb') as f:
            model_data = pickle.load(f)
        
        self.best_model = model_data['model']
        self.feature_columns = model_data['feature_columns']
        
        print(f"✓ Model loaded from: {model_path}")


def main():
    """Main execution function"""
    from feature_engineering import F1FeatureEngineer
    
    print("🤖 F1 Championship Predictor - Model Training")
    print("=" * 60)
    
    # Load enriched data
    data_path = 'data/f1_enriched_data.csv'
    
    if not os.path.exists(data_path):
        print(f"❌ Error: {data_path} not found!")
        print("Please run feature_engineering.py first.")
        return
    
    print(f"📂 Loading enriched data from {data_path}...")
    df = pd.read_csv(data_path)
    print(f"✓ Loaded {len(df)} entries")
    
    # Initialize trainer
    trainer = F1ModelTrainer()
    
    # Create targets
    df_with_targets = trainer.create_championship_targets(df, races_ahead=5)
    
    # Get feature list
    engineer = F1FeatureEngineer()
    feature_columns = engineer.get_feature_list()
    
    # Prepare data
    X_train, X_test, y_train, y_test = trainer.prepare_data(df_with_targets, feature_columns)
    
    # Train models
    results = trainer.train_models(X_train, y_train, X_test, y_test)
    
    # Plot feature importance
    trainer.plot_feature_importance()
    
    # Save best model
    trainer.save_model()
    
    print("\n✅ Model training complete!")
    print("\nNext steps:")
    print("  1. Review feature importance plot in models/")
    print("  2. Run predict.py to make predictions")
    print("  3. Launch dashboard with: streamlit run app.py")


if __name__ == '__main__':
    main()
