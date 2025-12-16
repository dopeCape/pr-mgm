import { useTasks } from '@/hooks/useTasks'
import { Task } from '@/types'
import { Calendar, User } from 'lucide-react'
import { formatDate } from '@/lib/utils'
import StatusBadge from '../common/StatusBadge'
import PriorityBadge from '../common/PriorityBadge'
import Avatar from '../common/Avatar'
import { SkeletonTable } from '../ui/Skeleton'

interface TaskListProps {
  projectId?: string
  onTaskClick: (taskId: string) => void
}

export default function TaskList({ projectId, onTaskClick }: TaskListProps) {
  const filters = projectId ? { projectId } : {}
  const { tasks, loading } = useTasks(filters)

  if (loading) {
    return <SkeletonTable />
  }

  return (
    <div className="bg-background-surface rounded-xl border border-border overflow-hidden">
      <table className="w-full">
        <thead>
          <tr className="border-b border-border">
            <th className="h-12 px-4 text-left font-medium text-foreground-muted text-sm">Task</th>
            <th className="h-12 px-4 text-left font-medium text-foreground-muted text-sm">Status</th>
            <th className="h-12 px-4 text-left font-medium text-foreground-muted text-sm">Priority</th>
            <th className="h-12 px-4 text-left font-medium text-foreground-muted text-sm">Assignee</th>
            <th className="h-12 px-4 text-left font-medium text-foreground-muted text-sm">Due Date</th>
          </tr>
        </thead>
        <tbody>
          {tasks.map((task) => (
            <tr
              key={task.id}
              onClick={() => onTaskClick(task.id)}
              className="border-b border-border/50 hover:bg-background-hover transition-colors cursor-pointer"
            >
              <td className="p-4">
                <div>
                  <p className="font-medium text-foreground">{task.title}</p>
                  {task.description && (
                    <p className="text-sm text-foreground-muted line-clamp-1 mt-1">
                      {task.description}
                    </p>
                  )}
                </div>
              </td>
              <td className="p-4">
                <StatusBadge status={task.status} />
              </td>
              <td className="p-4">
                <PriorityBadge priority={task.priority} />
              </td>
              <td className="p-4">
                <div className="flex items-center gap-2">
                  <Avatar email={task.assigneeEmail} size="sm" />
                  <span className="text-sm text-foreground-secondary">
                    {task.assigneeEmail.split('@')[0]}
                  </span>
                </div>
              </td>
              <td className="p-4">
                <span className="text-sm text-foreground-muted">
                  {task.dueDate ? formatDate(task.dueDate) : '-'}
                </span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
