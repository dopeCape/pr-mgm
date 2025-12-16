import { TaskPriority } from '@/types'
import { ArrowUp, Minus, ArrowDown, AlertTriangle } from 'lucide-react'
import { cn } from '@/lib/utils'

interface PriorityBadgeProps {
  priority: TaskPriority
  showIcon?: boolean
}

const config = {
  0: {
    label: 'Low',
    color: 'text-slate-400',
    icon: ArrowDown,
  },
  1: {
    label: 'Medium',
    color: 'text-blue-400',
    icon: Minus,
  },
  2: {
    label: 'High',
    color: 'text-amber-400',
    icon: ArrowUp,
  },
  3: {
    label: 'Urgent',
    color: 'text-red-400',
    icon: AlertTriangle,
  },
}

export default function PriorityBadge({ priority, showIcon = true }: PriorityBadgeProps) {
  const { label, color, icon: Icon } = config[priority]

  return (
    <span className={cn('inline-flex items-center gap-1 text-xs font-medium', color)}>
      {showIcon && <Icon size={12} />}
      {label}
    </span>
  )
}

