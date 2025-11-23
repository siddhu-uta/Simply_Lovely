export interface Driver {
  rank: number;
  driver: string;
  team: string;
  teamColor: string;
  points: number;
  probability: number;
  trend: "up" | "down" | "stable";
  recentForm: number[];
  avatar?: string;
}

export const driversData: Driver[] = [
  {
    rank: 1,
    driver: "Max Verstappen",
    team: "Red Bull Racing",
    teamColor: "#0600EF",
    points: 255,
    probability: 87.4,
    trend: "stable",
    recentForm: [25, 18, 25, 25, 15]
  },
  {
    rank: 2,
    driver: "Lando Norris",
    team: "McLaren",
    teamColor: "#FF8000",
    points: 210,
    probability: 72.1,
    trend: "up",
    recentForm: [18, 25, 15, 18, 25]
  },
  {
    rank: 3,
    driver: "Charles Leclerc",
    team: "Ferrari",
    teamColor: "#FF0000",
    points: 195,
    probability: 45.3,
    trend: "down",
    recentForm: [15, 12, 18, 0, 12]
  },
  {
    rank: 4,
    driver: "Lewis Hamilton",
    team: "Mercedes",
    teamColor: "#00D2BE",
    points: 178,
    probability: 32.8,
    trend: "stable",
    recentForm: [12, 15, 12, 18, 15]
  },
  {
    rank: 5,
    driver: "Oscar Piastri",
    team: "McLaren",
    teamColor: "#FF8000",
    points: 165,
    probability: 28.4,
    trend: "up",
    recentForm: [10, 12, 15, 18, 12]
  }
];

export const seasonStats = {
  accuracy: 91.5,
  currentLeader: "Max Verstappen",
  racesRemaining: 6,
  topTeam: "Red Bull Racing"
};
