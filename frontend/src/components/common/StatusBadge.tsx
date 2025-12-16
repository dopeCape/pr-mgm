import { TaskStatus, ProjectStatus } from '@/types'
import { Circle, CheckCircle, Clock, Ban } from 'lucide-react'
import { cn } from '@/lib/utils'

interface StatusBadgeProps {
  status: TaskStatus | ProjectStatus
  showIcon?: boolean
}

const taskConfig = {
  TODO: {
    label: 'To Do',
    color: 'bg-slate-500/20 text-slate-400',
    icon: Circle,
  },
  IN_PROGRESS: {
    label: 'In Progress',
    color: 'bg-blue-500/20 text-blue-400',
    icon: Clock,
  },
  DONE: {
    label: 'Done',
    color: 'bg-green-500/20 text-green-400',
    icon: CheckCircle,
  },
  BLOCKED: {
    label: 'Blocked',
    color: 'bg-red-500/20 text-red-400',
    icon: Ban,
  },
}

const projectConfig = {
  ACTIVE: {
    label: 'Active',
    color: 'bg-blue-500/20 text-blue-400',
    icon: Clock,
  },
  COMPLETED: {
    label: 'Completed',
    color: 'bg-green-500/20 text-green-400',
    icon: CheckCircle,
  },
  ON_HOLD: {
    label: 'On Hold',
    color: 'bg-amber-500/20 text-amber-400',
    icon: Clock,
  },
  ARCHIVED: {
    label: 'Archived',
    color: 'bg-slate-500/20 text-slate-400',
    icon: Circle,
  },
}

export default function StatusBadge({ status, showIcon = true }: StatusBadgeProps) {
  const config = { ...taskConfig, ...projectConfig }[status]
  const Icon = config.icon

  return (
    <span className={cn('inline-flex items-center gap-1.5 px-2 py-1 rounded text-xs font-medium', config.color)}>
      {showIcon && <Icon size={12} />}
      {config.label}
    </span>
  )
}

