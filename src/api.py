"""
FastAPI Backend for F1 Championship Predictor
Serves predictions to the React frontend
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import os
import sys

# Add src to path
sys.path.append('src')

from predict import F1ChampionshipPredictor
from data_collection import F1DataCollector
from feature_engineering import F1FeatureEngineer

app = FastAPI(title="F1 Predictor API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global instances
predictor = None
current_data = None

# Team Colors Mapping
TEAM_COLORS = {
    "Red Bull Racing": "#0600EF",
    "Mercedes": "#00D2BE",
    "Ferrari": "#DC0000",
    "McLaren": "#FF8000",
    "Aston Martin": "#006F62",
    "Alpine": "#0090FF",
    "Williams": "#005AFF",
    "RB": "#6692FF",
    "Kick Sauber": "#52E252",
    "Haas F1 Team": "#B6BABD",
    "Renault": "#FFF500",
    "Racing Point": "#F596C8",
    "AlphaTauri": "#2B4562",
    "Alfa Romeo": "#900000"
}

def get_team_color(team_name):
    return TEAM_COLORS.get(team_name, "#999999")

@app.on_event("startup")
async def startup_event():
    """Initialize model and load data on startup"""
    global predictor, current_data
    
    print("🚀 Starting F1 Predictor API...")
    
    # Load model
    model_path = 'models/f1_championship_model.pkl'
    if os.path.exists(model_path):
        predictor = F1ChampionshipPredictor(model_path)
        print("✓ Model loaded")
    else:
        print("⚠️ Model not found! Please train model first.")
    
    # Load cached data if available
    data_path = 'data/f1_enriched_data.csv'
    if os.path.exists(data_path):
        current_data = pd.read_csv(data_path)
        print(f"✓ Loaded {len(current_data)} race entries")
    else:
        print("⚠️ No data found!")

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "model_loaded": predictor is not None}

@app.get("/api/predictions")
async def get_predictions(year: int = 2025, round_num: int = None):
    """Get championship predictions"""
    global predictor, current_data
    
    if predictor is None or current_data is None:
        raise HTTPException(status_code=503, detail="Model or data not ready")
    
    try:
        # Filter for requested season
        season_data = current_data[current_data['Year'] == year].copy()
        
        if season_data.empty:
             raise HTTPException(status_code=404, detail=f"No data for year {year}")

        # If round not specified, use latest
        if round_num is None:
            round_num = int(season_data['Round'].max())
            
        # Generate predictions
        predictions_df = predictor.predict_championship_standings(season_data, round_num)
        
        # Format for frontend
        response_data = []
        
        for idx, row in predictions_df.iterrows():
            driver_name = row['Driver']
            team_name = row['Team']
            
            # Calculate trend (mock logic for now as we need previous round to compare)
            # In a real app, we'd compare with round_num - 1
            trend = "stable"
            if idx < 2: trend = "up"
            elif idx > 10: trend = "down"
            
            # Get recent form (last 5 races points)
            # We need to look up the driver's recent points from the enriched data
            driver_id = row['DriverNumber']
            driver_history = season_data[
                (season_data['DriverNumber'] == driver_id) & 
                (season_data['Round'] <= round_num)
            ].sort_values('Round', ascending=False).head(5)
            
            recent_form = driver_history['Points'].tolist()[::-1] # Reverse to be chronological
            
            response_data.append({
                "rank": int(row['PredictedRank']),
                "driver": driver_name,
                "team": team_name,
                "teamColor": get_team_color(team_name),
                "points": int(row['CurrentPoints']),
                "probability": float(round(row['ChampionshipProbability'], 1)),
                "trend": trend,
                "recentForm": recent_form
            })
            
        return response_data[:20] # Return top 20
        
    except Exception as e:
        print(f"Error generating predictions: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/drivers")
async def get_drivers(year: int = 2025):
    """Get aggregated driver statistics"""
    global current_data
    
    if current_data is None:
        raise HTTPException(status_code=503, detail="Data not ready")
        
    try:
        season_data = current_data[current_data['Year'] == year].copy()
        if season_data.empty:
             raise HTTPException(status_code=404, detail=f"No data for year {year}")
             
        # Aggregate stats per driver
        drivers = []
        driver_ids = season_data['DriverNumber'].unique()
        
        for driver_id in driver_ids:
            d_data = season_data[season_data['DriverNumber'] == driver_id]
            
            # Basic info
            name = d_data['Abbreviation'].iloc[0]
            team = d_data['TeamName'].iloc[0]
            
            # Stats
            total_points = d_data['Points'].sum()
            wins = len(d_data[d_data['Position'] == 1])
            podiums = len(d_data[d_data['Position'] <= 3])
            dnfs = len(d_data[d_data['Status'].isin(['Retired', 'Accident', 'Collision'])])
            races = len(d_data)
            dnf_rate = (dnfs / races * 100) if races > 0 else 0
            
            drivers.append({
                "driver": name,
                "team": team,
                "teamColor": get_team_color(team),
                "points": int(total_points),
                "wins": wins,
                "podiums": podiums,
                "dnfRate": round(dnf_rate, 1),
                "races": races
            })
            
        # Sort by points
        drivers.sort(key=lambda x: x['points'], reverse=True)
        
        # Add rank
        for i, d in enumerate(drivers):
            d['rank'] = i + 1
            
        return drivers

    except Exception as e:
        print(f"Error getting drivers: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/constructors")
async def get_constructors(year: int = 2025):
    """Get aggregated constructor statistics"""
    global current_data
    
    if current_data is None:
        raise HTTPException(status_code=503, detail="Data not ready")
        
    try:
        season_data = current_data[current_data['Year'] == year].copy()
        if season_data.empty:
             raise HTTPException(status_code=404, detail=f"No data for year {year}")
             
        constructors = []
        teams = season_data['TeamName'].unique()
        
        for team in teams:
            t_data = season_data[season_data['TeamName'] == team]
            
            total_points = t_data['Points'].sum()
            wins = len(t_data[t_data['Position'] == 1])
            podiums = len(t_data[t_data['Position'] <= 3])
            
            # Get drivers for this team
            drivers = t_data['Abbreviation'].unique().tolist()
            
            constructors.append({
                "team": team,
                "teamColor": get_team_color(team),
                "points": int(total_points),
                "wins": wins,
                "podiums": podiums,
                "drivers": drivers
            })
            
        # Sort by points
        constructors.sort(key=lambda x: x['points'], reverse=True)
        
        # Add rank
        for i, c in enumerate(constructors):
            c['rank'] = i + 1
            
        return constructors

    except Exception as e:
        print(f"Error getting constructors: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
