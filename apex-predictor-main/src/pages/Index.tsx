import { motion } from "framer-motion";
import { HeroSection } from "@/components/dashboard/HeroSection";
import { MetricsGrid } from "@/components/dashboard/MetricsGrid";
import { DriversTable } from "@/components/dashboard/DriversTable";

const Index = () => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <HeroSection />
      <MetricsGrid />
      <DriversTable />
    </motion.div>
  );
};

export default Index;
