import { Home, FolderKanban, LayoutDashboard, Settings } from 'lucide-react'
import { cn } from '@/lib/utils'

interface SidebarProps {
  currentView: string
  onNavigate: (view: string) => void
}

const navItems = [
  { id: 'dashboard', label: 'Dashboard', icon: Home },
  { id: 'projects', label: 'Projects', icon: FolderKanban },
  { id: 'tasks', label: 'Tasks', icon: LayoutDashboard },
]

export default function Sidebar({ currentView, onNavigate }: SidebarProps) {
  return (
    <aside className="w-64 h-screen bg-background-surface border-r border-border flex flex-col">
      <div className="p-6">
        <h1 className="text-xl font-bold text-foreground">Project Hub</h1>
      </div>

      <nav className="flex-1 px-3">
        {navItems.map((item) => {
          const Icon = item.icon
          const isActive = currentView === item.id

          return (
            <button
              key={item.id}
              onClick={() => onNavigate(item.id)}
              className={cn(
                'w-full flex items-center gap-3 px-3 py-2 rounded-lg mb-1',
                'transition-colors text-sm font-medium',
                isActive
                  ? 'bg-accent text-white'
                  : 'text-foreground-secondary hover:bg-background-hover hover:text-foreground'
              )}
            >
              <Icon size={20} />
              <span>{item.label}</span>
            </button>
          )
        })}
      </nav>

      <div className="p-3 border-t border-border">
        <button
          className="w-full flex items-center gap-3 px-3 py-2 rounded-lg
                   text-sm font-medium text-foreground-secondary
                   hover:bg-background-hover hover:text-foreground transition-colors"
        >
          <Settings size={20} />
          <span>Settings</span>
        </button>
      </div>
    </aside>
  )
}
