import { motion } from "framer-motion";
import { usePredictions } from "@/services/api";
import { Trophy, Loader2 } from "lucide-react";

export const HeroSection = () => {
  const { data: driversData, isLoading } = usePredictions();
  const topThree = driversData?.slice(0, 3) || [];

  if (isLoading) {
    return (
      <section className="mb-8 h-[300px] flex items-center justify-center">
        <Loader2 className="w-8 h-8 animate-spin text-primary" />
      </section>
    );
  }

  return (
    <section className="mb-8">
      <div className="bg-gradient-to-br from-card via-card to-card/50 border border-border rounded-2xl p-8 relative overflow-hidden">
        {/* Glow effect */}
        <div className="absolute top-0 right-0 w-96 h-96 bg-primary/10 rounded-full blur-[100px] pointer-events-none" />

        <div className="relative z-10">
          <div className="flex items-center gap-3 mb-6">
            <Trophy className="w-8 h-8 text-primary" />
            <h2 className="text-3xl font-heading font-bold uppercase tracking-wide">
              Championship Contenders
            </h2>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {topThree.map((driver, index) => (
              <motion.div
                key={driver.rank}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.1 }}
                className="bg-secondary/50 backdrop-blur-sm border border-border rounded-xl p-6 hover:border-primary/50 transition-all duration-300 group"
              >
                <div className="flex items-start justify-between mb-4">
                  <div className="flex items-center gap-3">
                    <div
                      className="w-12 h-12 rounded-full flex items-center justify-center font-heading font-bold text-2xl border-2"
                      style={{
                        borderColor: driver.teamColor,
                        backgroundColor: `${driver.teamColor}20`
                      }}
                    >
                      {driver.rank}
                    </div>
                    <div>
                      <h3 className="font-semibold text-lg">{driver.driver}</h3>
                      <p className="text-sm text-muted-foreground">{driver.team}</p>
                    </div>
                  </div>
                </div>

                <div className="space-y-2">
                  <div className="flex justify-between items-baseline">
                    <span className="text-sm text-muted-foreground">Win Probability</span>
                    <motion.span
                      className="text-3xl font-mono font-bold text-primary"
                      initial={{ opacity: 0 }}
                      animate={{ opacity: 1 }}
                      transition={{ delay: index * 0.1 + 0.3 }}
                    >
                      {driver.probability}%
                    </motion.span>
                  </div>

                  <div className="h-2 bg-muted rounded-full overflow-hidden">
                    <motion.div
                      className="h-full bg-gradient-to-r from-primary to-accent rounded-full"
                      initial={{ width: 0 }}
                      animate={{ width: `${driver.probability}%` }}
                      transition={{ delay: index * 0.1 + 0.5, duration: 0.8, ease: "easeOut" }}
                    />
                  </div>

                  <div className="pt-2">
                    <span className="text-xs text-muted-foreground">Current Points: </span>
                    <span className="text-sm font-mono font-semibold">{driver.points}</span>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};
