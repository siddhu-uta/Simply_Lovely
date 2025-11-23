import { useConstructors } from "@/services/api";
import { Loader2, Trophy, Users } from "lucide-react";
import { motion } from "framer-motion";

const Constructors = () => {
    const { data: constructors, isLoading, error } = useConstructors();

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
                Error loading constructor statistics.
            </div>
        );
    }

    return (
        <div className="space-y-8 animate-fade-in">
            <div className="flex items-center justify-between">
                <div>
                    <h1 className="text-3xl font-heading font-bold uppercase tracking-wide">Constructors Championship</h1>
                    <p className="text-muted-foreground mt-2">Team standings and performance for 2025</p>
                </div>
            </div>

            <div className="grid grid-cols-1 gap-4">
                {constructors?.map((team, index) => (
                    <motion.div
                        key={team.team}
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: index * 0.05 }}
                        className="bg-card border border-border rounded-xl p-6 hover:border-primary/50 transition-all duration-300 group"
                    >
                        <div className="flex items-center justify-between">
                            <div className="flex items-center gap-6">
                                <div
                                    className="w-16 h-16 rounded-lg flex items-center justify-center font-heading font-bold text-3xl border-2"
                                    style={{
                                        borderColor: team.teamColor,
                                        backgroundColor: `${team.teamColor}15`
                                    }}
                                >
                                    {team.rank}
                                </div>

                                <div>
                                    <h3 className="font-bold text-2xl mb-2">{team.team}</h3>
                                    <div className="flex items-center gap-4 text-sm text-muted-foreground">
                                        <div className="flex items-center gap-1">
                                            <Users className="w-4 h-4" />
                                            <span>{team.drivers.join(" / ")}</span>
                                        </div>
                                    </div>
                                </div>
                            </div>

                            <div className="flex items-center gap-8">
                                <div className="text-center hidden md:block">
                                    <div className="flex items-center justify-center gap-1 text-muted-foreground mb-1">
                                        <Trophy className="w-4 h-4 text-yellow-500" />
                                        <span className="text-xs">Wins</span>
                                    </div>
                                    <div className="font-mono font-bold text-xl">{team.wins}</div>
                                </div>

                                <div className="text-center hidden md:block">
                                    <div className="flex items-center justify-center gap-1 text-muted-foreground mb-1">
                                        <Trophy className="w-4 h-4 text-gray-400" />
                                        <span className="text-xs">Podiums</span>
                                    </div>
                                    <div className="font-mono font-bold text-xl">{team.podiums}</div>
                                </div>

                                <div className="text-right pl-8 border-l border-border">
                                    <div className="text-4xl font-mono font-bold text-primary">{team.points}</div>
                                    <div className="text-xs text-muted-foreground">PTS</div>
                                </div>
                            </div>
                        </div>
                    </motion.div>
                ))}
            </div>
        </div>
    );
};

export default Constructors;
