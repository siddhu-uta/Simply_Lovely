import { LayoutDashboard, User, Trophy, Shuffle, Settings } from "lucide-react";
import { NavLink } from "@/components/NavLink";
import { cn } from "@/lib/utils";

interface SidebarProps {
  collapsed: boolean;
}

export const Sidebar = ({ collapsed }: SidebarProps) => {
  const menuItems = [
    { icon: LayoutDashboard, label: "Dashboard", path: "/" },
    { icon: User, label: "Driver Analysis", path: "/drivers" },
    { icon: Trophy, label: "Constructors", path: "/constructors" },
    { icon: Shuffle, label: "Simulations", path: "/simulations" },
    { icon: Settings, label: "Settings", path: "/settings" },
  ];

  return (
    <aside
      className={cn(
        "bg-sidebar border-r border-sidebar-border transition-all duration-300 flex flex-col",
        collapsed ? "w-16" : "w-64"
      )}
    >
      <div className="p-6 border-b border-sidebar-border">
        <h1 className={cn(
          "font-heading font-bold text-primary uppercase tracking-wider transition-all duration-300",
          collapsed ? "text-sm" : "text-2xl"
        )}>
          {collapsed ? "F1" : "F1 PREDICTOR"}
        </h1>
      </div>

      <nav className="flex-1 p-4 space-y-2">
        {menuItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className="flex items-center gap-3 px-3 py-3 rounded-lg text-sidebar-foreground hover:bg-sidebar-accent transition-colors"
            activeClassName="bg-sidebar-accent text-primary font-semibold"
          >
            <item.icon className="w-5 h-5 flex-shrink-0" />
            {!collapsed && <span>{item.label}</span>}
          </NavLink>
        ))}
      </nav>
    </aside>
  );
};
