"""
F1 Championship Predictor - Streamlit Dashboard
Interactive web interface for championship predictions
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import sys

# Add src to path
sys.path.append('src')

from data_collection import F1DataCollector
from feature_engineering import F1FeatureEngineer
from predict import F1ChampionshipPredictor


# Page configuration
st.set_page_config(
    page_title="F1 Championship Predictor",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
    }
    h1 {
        color: #E10600;
    }
    </style>
    """, unsafe_allow_html=True)


@st.cache_data
def load_enriched_data():
    """Load pre-processed enriched data"""
    data_path = 'data/f1_enriched_data.csv'
    if os.path.exists(data_path):
        return pd.read_csv(data_path)
    return None


@st.cache_resource
def load_predictor():
    """Load trained model"""
    model_path = 'models/f1_championship_model.pkl'
    if os.path.exists(model_path):
        return F1ChampionshipPredictor(model_path)
    return None


def main():
    # Header
    st.title("🏎️ F1 Championship Predictor")
    st.markdown("### AI-Powered F1 Championship Outcome Predictions")
    
    # Sidebar
    st.sidebar.header("⚙️ Settings")
    
    # Check for required files
    enriched_data = load_enriched_data()
    predictor = load_predictor()
    
    if enriched_data is None or predictor is None:
        st.error("🚨 Required data or model not found!")
        st.info("""
        Please run the following commands first:
        1. `python src/data_collection.py` - Collect historical data
        2. `python src/feature_engineering.py` - Engineer features
        3. `python src/train_model.py` - Train models
        """)
        return
    
    # Sidebar inputs
    available_years = sorted(enriched_data['Year'].unique(), reverse=True)
    selected_year = st.sidebar.selectbox("📅 Season", available_years, index=0)
    
    year_data = enriched_data[enriched_data['Year'] == selected_year]
    max_round = int(year_data['Round'].max())
    
    selected_round = st.sidebar.slider(
        "🏁 Race Round",
        min_value=1,
        max_value=max_round,
        value=min(10, max_round)
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("**📊 Data Statistics**")
    st.sidebar.metric("Total Races", enriched_data['RaceName'].nunique())
    st.sidebar.metric("Drivers Analyzed", enriched_data['DriverNumber'].nunique())
    st.sidebar.metric("Teams", enriched_data['TeamName'].nunique())
    
    # Main content
    tab1, tab2, tab3, tab4 = st.tabs([
        "🏆 Championship Predictions",
        "📈 Driver Performance",
        "🏁 Team Analysis",
        "📊 Historical Data"
    ])
    
    # Tab 1: Championship Predictions
    with tab1:
        st.header(f"Championship Predictions - {selected_year} Round {selected_round}")
        
        with st.spinner("🔮 Generating predictions..."):
            predictions = predictor.predict_championship_standings(year_data, selected_round)
        
        # Display top predictions
        col1, col2, col3 = st.columns(3)
        
        top3 = predictions.head(3)
        
        with col1:
            st.metric(
                "🥇 1st Place Favorite",
                top3.iloc[0]['Driver'],
                f"{top3.iloc[0]['ChampionshipProbability']:.1f}%"
            )
            st.caption(f"{top3.iloc[0]['Team']} • {int(top3.iloc[0]['CurrentPoints'])} pts")
        
        with col2:
            st.metric(
                "🥈 2nd Place Contender",
                top3.iloc[1]['Driver'],
                f"{top3.iloc[1]['ChampionshipProbability']:.1f}%"
            )
            st.caption(f"{top3.iloc[1]['Team']} • {int(top3.iloc[1]['CurrentPoints'])} pts")
        
        with col3:
            st.metric(
                "🥉 3rd Place Contender",
                top3.iloc[2]['Driver'],
                f"{top3.iloc[2]['ChampionshipProbability']:.1f}%"
            )
            st.caption(f"{top3.iloc[2]['Team']} • {int(top3.iloc[2]['CurrentPoints'])} pts")
        
        st.markdown("---")
        
        # Full predictions table
        st.subheader("Full Championship Predictions")
        
        display_df = predictions[['PredictedRank', 'Driver', 'Team', 'CurrentPoints', 
                                   'ChampionshipProbability', 'CurrentPosition']].copy()
        display_df.columns = ['Predicted Rank', 'Driver', 'Team', 'Points', 
                               'Win Probability (%)', 'Current Position']
        display_df['Win Probability (%)'] = display_df['Win Probability (%)'].round(2)
        
        st.dataframe(display_df, use_container_width=True, hide_index=True)
        
        # Probability chart
        st.subheader("Championship Probability Distribution")
        
        fig = px.bar(
            predictions.head(10),
            x='Driver',
            y='ChampionshipProbability',
            color='Team',
            title=f'Top 10 Championship Contenders - Round {selected_round}',
            labels={'ChampionshipProbability': 'Probability (%)', 'Driver': 'Driver'},
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig.update_layout(showlegend=True, height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Tab 2: Driver Performance
    with tab2:
        st.header("Driver Performance Analysis")
        
        # Driver selection
        all_drivers = sorted(year_data['Abbreviation'].unique())
        selected_driver = st.selectbox("Select Driver", all_drivers)
        
        driver_data = year_data[year_data['Abbreviation'] == selected_driver].sort_values('Round')
        
        if len(driver_data) > 0:
            # Driver stats
            col1, col2, col3, col4 = st.columns(4)
            
            latest = driver_data.iloc[-1]
            
            with col1:
                st.metric("Current Position", int(latest['championship_position']))
            with col2:
                st.metric("Total Points", int(latest['cumulative_points']))
            with col3:
                st.metric("Avg Finish Position", f"{latest['avg_position_last_5']:.1f}")
            with col4:
                st.metric("Podiums", int((driver_data['Position'] <= 3).sum()))
            
            # Points progression
            st.subheader("Points Progression")
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=driver_data['Round'],
                y=driver_data['cumulative_points'],
                mode='lines+markers',
                name='Cumulative Points',
                line=dict(color='#E10600', width=3),
                marker=dict(size=8)
            ))
            
            fig.update_layout(
                title=f'{selected_driver} - Season Points Progression',
                xaxis_title='Race Round',
                yaxis_title='Points',
                hovermode='x unified',
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Race-by-race results
            st.subheader("Race-by-Race Results")
            
            race_results = driver_data[['Round', 'RaceName', 'GridPosition', 
                                         'Position', 'Points']].copy()
            race_results.columns = ['Round', 'Race', 'Grid', 'Finish', 'Points']
            
            st.dataframe(race_results, use_container_width=True, hide_index=True)
    
    # Tab 3: Team Analysis
    with tab3:
        st.header("Team Performance Analysis")
        
        # Team selection
        all_teams = sorted(year_data['TeamName'].unique())
        selected_team = st.selectbox("Select Team", all_teams)
        
        team_data = year_data[year_data['TeamName'] == selected_team]
        
        # Team stats
        team_points = team_data.groupby('Round')['Points'].sum().reset_index()
        team_cumulative = team_points['Points'].cumsum()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Points", int(team_cumulative.iloc[-1]))
        with col2:
            st.metric("Drivers", team_data['Abbreviation'].nunique())
        with col3:
            avg_finish = team_data['Position'].mean()
            st.metric("Avg Finish Position", f"{avg_finish:.1f}")
        
        # Team points progression
        st.subheader("Team Points Progression")
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=team_points['Round'],
            y=team_cumulative,
            mode='lines+markers',
            name='Team Points',
            line=dict(width=3),
            marker=dict(size=8),
            fill='tozeroy'
        ))
        
        fig.update_layout(
            title=f'{selected_team} - Constructor Points',
            xaxis_title='Race Round',
            yaxis_title='Cumulative Points',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Driver comparison
        st.subheader("Driver Comparison")
        
        driver_comparison = team_data.groupby('Abbreviation').agg({
            'Points': 'sum',
            'Position': 'mean'
        }).reset_index()
        driver_comparison.columns = ['Driver', 'Total Points', 'Avg Position']
        
        st.dataframe(driver_comparison, use_container_width=True, hide_index=True)
    
    # Tab 4: Historical Data
    with tab4:
        st.header("Historical Data Explorer")
        
        # Season comparison
        st.subheader("Championship Winners by Year")
        
        champions = []
        for year in available_years:
            year_final = enriched_data[
                (enriched_data['Year'] == year) & 
                (enriched_data['Round'] == enriched_data[enriched_data['Year'] == year]['Round'].max())
            ]
            champion = year_final.nlargest(1, 'cumulative_points')
            if len(champion) > 0:
                champions.append({
                    'Year': year,
                    'Champion': champion.iloc[0]['Abbreviation'],
                    'Team': champion.iloc[0]['TeamName'],
                    'Points': int(champion.iloc[0]['cumulative_points'])
                })
        
        champions_df = pd.DataFrame(champions)
        st.dataframe(champions_df, use_container_width=True, hide_index=True)
        
        # Circuit statistics
        st.subheader("Most Successful Circuits")
        
        circuit_stats = enriched_data.groupby('Circuit').agg({
            'RaceName': 'count',
            'Points': 'sum'
        }).reset_index()
        circuit_stats.columns = ['Circuit', 'Races Held', 'Total Points Awarded']
        circuit_stats = circuit_stats.sort_values('Races Held', ascending=False).head(10)
        
        st.dataframe(circuit_stats, use_container_width=True, hide_index=True)


if __name__ == '__main__':
    main()
