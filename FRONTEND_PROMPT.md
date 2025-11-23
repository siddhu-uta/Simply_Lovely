# F1 Championship Predictor - Frontend Design Prompt

**Role:** Expert UI/UX Designer & Frontend Developer
**Project:** F1 Championship Predictor Dashboard
**Tech Stack:** React, Tailwind CSS, Framer Motion, Recharts (for data viz), Lucide React (icons)

## 🎨 Design Aesthetic: "High Performance Data"
- **Theme:** Ultra-modern Dark Mode. Think "Mercedes AMG Petronas garage meets Cyberpunk data interface."
- **Color Palette:**
  - Backgrounds: Deep rich blacks (`#0A0A0A`) and dark grays (`#121212`).
  - Primary Accent: F1 Red (`#FF1801`) for critical actions/highlights.
  - Secondary Accents: Electric Cyan (`#00F0FF`) for data trends, Neon Purple for predictions.
  - Surface: Glassmorphism effects (translucent dark layers with subtle white borders).
- **Typography:**
  - Headings: 'Inter' or 'Rajdhani' (Tech/Speed look). Uppercase, wide tracking.
  - Data: Monospace font for numbers (e.g., 'JetBrains Mono').
- **Vibe:** Fast, precise, analytical, premium. No clutter.

## 📱 Core Layout & Structure
Create a responsive dashboard with a sidebar navigation (collapsible on mobile) and a main content area.

### 1. Sidebar Navigation
- Logo: "F1 PREDICTOR" (Bold, italicized).
- Menu Items:
  - 🏎️ **Dashboard** (Home)
  - 📊 **Driver Analysis** (Deep dive)
  - 🛠️ **Constructors** (Team battle)
  - 🔮 **Simulations** (Monte Carlo results)
  - ⚙️ **Settings**

### 2. Dashboard (Home View)
**Hero Section:**
- A visually striking "Next Race Prediction" card.
- Display the top 3 predicted contenders for the championship with large probability percentages.
- **Visual:** Use a podium-style layout or horizontal progress bars.
- **Animation:** Numbers should count up (0% -> 87%) on load.

**Key Metrics Grid:**
- 4 Cards showing high-level stats:
  - "Season Accuracy" (e.g., 91.5%)
  - "Current Leader" (Driver Name)
  - "Races Remaining"
  - "Top Team"

**Main Data Table (The Grid):**
- A sleek, sortable table showing the full championship prediction.
- Columns: Rank, Driver (Avatar + Name), Team (Color-coded tag), Current Points, **Win Probability** (Progress bar), Trend (Up/Down arrow).
- **Interaction:** Hovering over a row highlights it with a "glow" effect.

### 3. Driver Details View (Modal or Separate Page)
- When a driver is clicked, show a detailed view.
- **Header:** Driver photo, huge number, team colors.
- **Charts:**
  - Line chart showing "Points Progression" vs. "Predicted Trajectory".
  - Radar chart comparing attributes: "Qualifying Pace", "Race Craft", "Consistency", "Reliability".
- **Stat Cards:** "Win Rate", "Podiums", "DNF Rate".

## 💾 Mock Data Structure (for UI generation)
Please use this structure to populate the UI:

```json
[
  {
    "rank": 1,
    "driver": "Max Verstappen",
    "team": "Red Bull Racing",
    "teamColor": "#0600EF",
    "points": 255,
    "probability": 87.4,
    "trend": "stable",
    "recentForm": [25, 18, 25, 25, 15]
  },
  {
    "rank": 2,
    "driver": "Lando Norris",
    "team": "McLaren",
    "teamColor": "#FF8000",
    "points": 210,
    "probability": 72.1,
    "trend": "up",
    "recentForm": [18, 25, 15, 18, 25]
  },
  {
    "rank": 3,
    "driver": "Charles Leclerc",
    "team": "Ferrari",
    "teamColor": "#FF0000",
    "points": 195,
    "probability": 45.3,
    "trend": "down",
    "recentForm": [15, 12, 18, 0, 12]
  }
]
```

## 🚀 Key Interactions
- **Smooth Transitions:** Page transitions should feel like a fast "swipe".
- **Data Loading:** Use skeleton loaders that shimmer before data appears.
- **Charts:** Interactive tooltips when hovering over data points.

## 📝 Instructions for AI
Generate the complete React code using Tailwind CSS. Use `framer-motion` for the entrance animations. Ensure the design is mobile-responsive. Use `recharts` for the graphs.
