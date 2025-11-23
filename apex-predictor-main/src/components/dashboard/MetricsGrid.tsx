import { motion } from "framer-motion";
import { seasonStats } from "@/data/mockData";
import { Target, Trophy, Calendar, Award } from "lucide-react";

export const MetricsGrid = () => {
  const metrics = [
    {
      label: "Season Accuracy",
      value: `${seasonStats.accuracy}%`,
      icon: Target,
      color: "text-accent",
      bgColor: "bg-accent/10",
    },
    {
      label: "Current Leader",
      value: seasonStats.currentLeader,
      icon: Trophy,
      color: "text-primary",
      bgColor: "bg-primary/10",
    },
    {
      label: "Races Remaining",
      value: seasonStats.racesRemaining,
      icon: Calendar,
      color: "text-purple",
      bgColor: "bg-purple/10",
    },
    {
      label: "Top Team",
      value: seasonStats.topTeam,
      icon: Award,
      color: "text-accent",
      bgColor: "bg-accent/10",
    },
  ];

  return (
    <section className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
      {metrics.map((metric, index) => (
        <motion.div
          key={metric.label}
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: index * 0.05 }}
          className="bg-card border border-border rounded-xl p-6 hover:border-primary/30 transition-all duration-300"
        >
          <div className="flex items-start justify-between mb-4">
            <div className={`p-3 rounded-lg ${metric.bgColor}`}>
              <metric.icon className={`w-6 h-6 ${metric.color}`} />
            </div>
          </div>
          
          <h3 className="text-sm text-muted-foreground mb-2">{metric.label}</h3>
          <p className="text-2xl font-mono font-bold">{metric.value}</p>
        </motion.div>
      ))}
    </section>
  );
};
