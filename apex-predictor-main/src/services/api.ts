import { useQuery } from "@tanstack/react-query";

export interface DriverPrediction {
    rank: number;
    driver: string;
    team: string;
    teamColor: string;
    points: number;
    probability: number;
    trend: "up" | "down" | "stable";
    recentForm: number[];
}

export interface DriverStats {
    rank: number;
    driver: string;
    team: string;
    teamColor: string;
    points: number;
    wins: number;
    podiums: number;
    dnfRate: number;
    races: number;
}

export interface ConstructorStats {
    rank: number;
    team: string;
    teamColor: string;
    points: number;
    wins: number;
    podiums: number;
    drivers: string[];
}

const fetchPredictions = async (): Promise<DriverPrediction[]> => {
    const response = await fetch("/api/predictions?year=2025"); // Defaulting to 2025 for demo
    if (!response.ok) {
        throw new Error("Network response was not ok");
    }
    return response.json();
};

const fetchDrivers = async (): Promise<DriverStats[]> => {
    const response = await fetch("/api/drivers?year=2025");
    if (!response.ok) throw new Error("Network response was not ok");
    return response.json();
};

const fetchConstructors = async (): Promise<ConstructorStats[]> => {
    const response = await fetch("/api/constructors?year=2025");
    if (!response.ok) throw new Error("Network response was not ok");
    return response.json();
};

export const usePredictions = () => {
    return useQuery({
        queryKey: ["predictions"],
        queryFn: fetchPredictions,
        refetchInterval: 30000, // Refresh every 30 seconds
    });
};

export const useDrivers = () => {
    return useQuery({
        queryKey: ["drivers"],
        queryFn: fetchDrivers,
        refetchInterval: 60000,
    });
};

export const useConstructors = () => {
    return useQuery({
        queryKey: ["constructors"],
        queryFn: fetchConstructors,
        refetchInterval: 60000,
    });
};
