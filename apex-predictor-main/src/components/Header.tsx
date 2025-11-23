import { Menu } from "lucide-react";
import { Button } from "@/components/ui/button";

interface HeaderProps {
  onToggleSidebar: () => void;
}

export const Header = ({ onToggleSidebar }: HeaderProps) => {
  return (
    <header className="h-16 border-b border-border bg-card/50 backdrop-blur-xl flex items-center px-6 sticky top-0 z-10">
      <Button
        variant="ghost"
        size="icon"
        onClick={onToggleSidebar}
        className="hover:bg-sidebar-accent"
      >
        <Menu className="w-5 h-5" />
      </Button>
      
      <div className="flex-1 ml-4">
        <p className="text-sm text-muted-foreground">
          Real-time Championship Analytics
        </p>
      </div>

      <div className="flex items-center gap-2">
        <div className="w-2 h-2 rounded-full bg-accent animate-pulse" />
        <span className="text-xs font-mono text-accent">LIVE</span>
      </div>
    </header>
  );
};
