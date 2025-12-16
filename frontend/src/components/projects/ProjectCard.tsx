import { Project } from '@/types'
import { Calendar, CheckCircle2 } from 'lucide-react'
import { formatDate } from '@/lib/utils'
import StatusBadge from '../common/StatusBadge'
import Card from '../ui/Card'

interface ProjectCardProps {
  project: Project
  onClick: () => void
}

export default function ProjectCard({ project, onClick }: ProjectCardProps) {
  const completionPercentage = Math.round(project.completionRate)

  return (
    <Card hover onClick={onClick}>
      <div className="flex items-start justify-between mb-3">
        <h3 className="text-lg font-semibold text-foreground line-clamp-1">
          {project.name}
        </h3>
        <StatusBadge status={project.status} showIcon={false} />
      </div>

      <p className="text-sm text-foreground-muted line-clamp-2 mb-4">
        {project.description || 'No description'}
      </p>

      <div className="space-y-3">
        <div className="flex items-center justify-between text-sm">
          <span className="text-foreground-muted">Progress</span>
          <span className="text-foreground font-medium">{completionPercentage}%</span>
        </div>

        <div className="w-full bg-background-elevated rounded-full h-2 overflow-hidden">
          <div
            className="h-full bg-accent transition-all duration-300"
            style={{ width: `${completionPercentage}%` }}
          />
        </div>

        <div className="flex items-center justify-between text-sm pt-2">
          <div className="flex items-center gap-1 text-foreground-muted">
            <CheckCircle2 size={14} />
            <span>{project.completedTasksCount} / {project.taskCount} tasks</span>
          </div>

          {project.dueDate && (
            <div className="flex items-center gap-1 text-foreground-muted">
              <Calendar size={14} />
              <span>{formatDate(project.dueDate)}</span>
            </div>
          )}
        </div>
      </div>
    </Card>
  )
}
