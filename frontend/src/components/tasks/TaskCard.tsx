import { Task } from '@/types'
import { Calendar, MessageSquare } from 'lucide-react'
import { formatDate } from '@/lib/utils'
import PriorityBadge from '../common/PriorityBadge'
import Avatar from '../common/Avatar'
import Card from '../ui/Card'
import { cn } from '@/lib/utils'

interface TaskCardProps {
  task: Task
  onClick: () => void
}

export default function TaskCard({ task, onClick }: TaskCardProps) {
  return (
    <Card
      hover
      onClick={onClick}
      className={cn(
        'cursor-pointer',
        task.isOverdue && 'border-status-blocked'
      )}
    >
      <div className="space-y-3">
        <div className="flex items-start justify-between gap-2">
          <h4 className="font-medium text-foreground line-clamp-2 flex-1">
            {task.title}
          </h4>
          <PriorityBadge priority={task.priority} showIcon />
        </div>

        {task.description && (
          <p className="text-sm text-foreground-muted line-clamp-2">
            {task.description}
          </p>
        )}

        <div className="flex items-center justify-between pt-2 border-t border-border">
          <div className="flex items-center gap-2">
            <Avatar email={task.assigneeEmail} size="sm" />
            {task.commentCount > 0 && (
              <div className="flex items-center gap-1 text-foreground-muted text-xs">
                <MessageSquare size={14} />
                <span>{task.commentCount}</span>
              </div>
            )}
          </div>

          {task.dueDate && (
            <div className={cn(
              'flex items-center gap-1 text-xs',
              task.isOverdue ? 'text-status-blocked' : 'text-foreground-muted'
            )}>
              <Calendar size={12} />
              <span>{formatDate(task.dueDate)}</span>
            </div>
          )}
        </div>
      </div>
    </Card>
  )
}

