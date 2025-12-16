import { Bell, Search } from 'lucide-react'
import Avatar from '../common/Avatar'

interface HeaderProps {
  organizationName: string
  userEmail?: string
}

export default function Header({ organizationName, userEmail = 'user@example.com' }: HeaderProps) {
  return (
    <header className="h-16 bg-background-surface border-b border-border px-6 flex items-center justify-between">
      <div className="flex items-center gap-4 flex-1">
        <div className="relative flex-1 max-w-md">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-foreground-muted" size={18} />
          <input
            type="text"
            placeholder="Search projects, tasks..."
            className="w-full h-9 pl-10 pr-4 bg-background-elevated border border-border rounded-lg
                     text-foreground placeholder:text-foreground-disabled text-sm
                     focus:outline-none focus:ring-2 focus:ring-accent focus:border-transparent"
          />
        </div>
      </div>

      <div className="flex items-center gap-4">
        <button className="relative p-2 hover:bg-background-hover rounded-lg transition-colors">
          <Bell size={20} className="text-foreground-secondary" />
          <span className="absolute top-1 right-1 w-2 h-2 bg-status-blocked rounded-full" />
        </button>

        <div className="flex items-center gap-3 pl-4 border-l border-border">
          <div className="text-right">
            <p className="text-sm font-medium text-foreground">{organizationName}</p>
            <p className="text-xs text-foreground-muted">{userEmail}</p>
          </div>
          <Avatar email={userEmail} size="md" />
        </div>
      </div>
    </header>
  )
}
