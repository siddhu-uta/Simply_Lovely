import { useDrivers } from "@/services/api";
import { Loader2, Trophy, AlertTriangle } from "lucide-react";
import { motion } from "framer-motion";

const Drivers = () => {
    const { data: drivers, isLoading, error } = useDrivers();

    if (isLoading) {
        return (
            <div className="flex items-center justify-center h-[50vh]">
                <Loader2 className="w-8 h-8 animate-spin text-primary" />
            </div>
        );
    }

    if (error) {
        return (
            <div className="flex items-center justify-center h-[50vh] text-destructive">
                Error loading driver statistics.
            </div>
        );
    }

    return (
        <div className="space-y-8 animate-fade-in">
            <div className="flex items-center justify-between">
                <div>
                    <h1 className="text-3xl font-heading font-bold uppercase tracking-wide">Driver Analysis</h1>
                    <p className="text-muted-foreground mt-2">Detailed performance metrics for the 2025 season</p>
                </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {drivers?.map((driver, index) => (
                    <motion.div
                        key={driver.driver}
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        transition={{ delay: index * 0.05 }}
                        className="bg-card border border-border rounded-xl p-6 hover:border-primary/50 transition-all duration-300 group"
                    >
                        <div className="flex items-start justify-between mb-6">
                            <div className="flex items-center gap-4">
                                <div
                                    className="w-12 h-12 rounded-lg flex items-center justify-center font-heading font-bold text-xl border-2"
                                    style={{
                                        borderColor: driver.teamColor,
                                        backgroundColor: `${driver.teamColor}15`
                                    }}
                                >
                                    {driver.rank}
                                </div>
                                <div>
                                    <h3 className="font-bold text-lg">{driver.driver}</h3>
                                    <span
                                        className="text-xs font-semibold px-2 py-0.5 rounded-full border"
                                        style={{
                                            borderColor: driver.teamColor,
                                            color: driver.teamColor,
                                            backgroundColor: `${driver.teamColor}10`
                                        }}
                                    >
                                        {driver.team}
                                    </span>
                                </div>
                            </div>
                            <div className="text-right">
                                <div className="text-2xl font-mono font-bold">{driver.points}</div>
                                <div className="text-xs text-muted-foreground">PTS</div>
                            </div>
                        </div>

                        <div className="grid grid-cols-3 gap-4 pt-4 border-t border-border">
                            <div className="text-center">
                                <div className="flex items-center justify-center gap-1 text-muted-foreground mb-1">
                                    <Trophy className="w-3 h-3 text-yellow-500" />
                                    <span className="text-xs">Wins</span>
                                </div>
                                <div className="font-mono font-bold">{driver.wins}</div>
                            </div>
                            <div className="text-center">
                                <div className="flex items-center justify-center gap-1 text-muted-foreground mb-1">
                                    <Trophy className="w-3 h-3 text-gray-400" />
                                    <span className="text-xs">Podiums</span>
                                </div>
                                <div className="font-mono font-bold">{driver.podiums}</div>
                            </div>
                            <div className="text-center">
                                <div className="flex items-center justify-center gap-1 text-muted-foreground mb-1">
                                    <AlertTriangle className="w-3 h-3 text-destructive" />
                                    <span className="text-xs">DNF%</span>
                                </div>
                                <div className="font-mono font-bold">{driver.dnfRate}%</div>
                            </div>
                        </div>
                    </motion.div>
                ))}
            </div>
        </div>
    );
};

export default Drivers;
