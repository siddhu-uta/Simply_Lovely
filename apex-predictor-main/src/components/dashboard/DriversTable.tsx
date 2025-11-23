import { motion } from "framer-motion";
import { usePredictions } from "@/services/api";
import { TrendingUp, TrendingDown, Minus, Loader2 } from "lucide-react";

export const DriversTable = () => {
  const { data: driversData, isLoading, error } = usePredictions();

  const getTrendIcon = (trend: string) => {
    switch (trend) {
      case "up":
        return <TrendingUp className="w-4 h-4 text-accent" />;
      case "down":
        return <TrendingDown className="w-4 h-4 text-destructive" />;
      default:
        return <Minus className="w-4 h-4 text-muted-foreground" />;
    }
  };

  if (isLoading) {
    return (
      <section className="bg-card border border-border rounded-2xl overflow-hidden h-[400px] flex items-center justify-center">
        <Loader2 className="w-8 h-8 animate-spin text-primary" />
      </section>
    );
  }

  if (error) {
    return (
      <section className="bg-card border border-border rounded-2xl overflow-hidden h-[200px] flex items-center justify-center text-destructive">
        Error loading predictions. Is the backend running?
      </section>
    );
  }

  return (
    <section className="bg-card border border-border rounded-2xl overflow-hidden">
      <div className="p-6 border-b border-border">
        <h2 className="text-2xl font-heading font-bold uppercase tracking-wide">
          Championship Standings
        </h2>
        <p className="text-sm text-muted-foreground mt-1">
          Live predictions based on current season data
        </p>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-border bg-muted/30">
              <th className="text-left p-4 text-sm font-semibold uppercase tracking-wide">Rank</th>
              <th className="text-left p-4 text-sm font-semibold uppercase tracking-wide">Driver</th>
              <th className="text-left p-4 text-sm font-semibold uppercase tracking-wide">Team</th>
              <th className="text-left p-4 text-sm font-semibold uppercase tracking-wide">Points</th>
              <th className="text-left p-4 text-sm font-semibold uppercase tracking-wide">Win Probability</th>
              <th className="text-center p-4 text-sm font-semibold uppercase tracking-wide">Trend</th>
            </tr>
          </thead>
          <tbody>
            {driversData?.map((driver, index) => (
              <motion.tr
                key={driver.rank}
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: index * 0.05 }}
                className="border-b border-border hover:bg-muted/50 transition-all duration-200 cursor-pointer group"
              >
                <td className="p-4">
                  <div
                    className="w-10 h-10 rounded-lg flex items-center justify-center font-heading font-bold text-lg border-2"
                    style={{
                      borderColor: driver.teamColor,
                      backgroundColor: `${driver.teamColor}15`
                    }}
                  >
                    {driver.rank}
                  </div>
                </td>
                <td className="p-4">
                  <div className="font-semibold">{driver.driver}</div>
                </td>
                <td className="p-4">
                  <span
                    className="px-3 py-1 rounded-full text-xs font-semibold border"
                    style={{
                      borderColor: driver.teamColor,
                      backgroundColor: `${driver.teamColor}20`,
                      color: driver.teamColor
                    }}
                  >
                    {driver.team}
                  </span>
                </td>
                <td className="p-4">
                  <span className="font-mono font-semibold text-lg">{driver.points}</span>
                </td>
                <td className="p-4">
                  <div className="space-y-2">
                    <div className="flex items-center gap-2">
                      <span className="font-mono font-bold text-primary">{driver.probability}%</span>
                    </div>
                    <div className="w-full h-2 bg-muted rounded-full overflow-hidden">
                      <div
                        className="h-full bg-gradient-to-r from-primary to-accent rounded-full transition-all duration-500"
                        style={{ width: `${driver.probability}%` }}
                      />
                    </div>
                  </div>
                </td>
                <td className="p-4 text-center">
                  {getTrendIcon(driver.trend)}
                </td>
              </motion.tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
};
