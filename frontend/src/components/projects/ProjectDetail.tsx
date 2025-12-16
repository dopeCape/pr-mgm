import { useQuery } from '@apollo/client'
import { GET_PROJECT } from '@/lib/graphql/queries/projects'
import { Project } from '@/types'
import { ArrowLeft, Calendar, Edit2 } from 'lucide-react'
import { formatDate } from '@/lib/utils'
import Button from '../ui/Button'
import StatusBadge from '../common/StatusBadge'
import ProjectStats from './ProjectStats'
import LoadingSpinner from '../common/LoadingSpinner'

interface ProjectDetailProps {
  projectId: string
  onBack: () => void
  onEdit: () => void
}

export default function ProjectDetail({ projectId, onBack, onEdit }: ProjectDetailProps) {
  const { data, loading } = useQuery(GET_PROJECT, {
    variables: { id: projectId },
  })

  if (loading) {
    return <LoadingSpinner size="lg" />
  }

  const project: Project = data?.project

  if (!project) {
    return <div>Project not found</div>
  }

  return (
    <div>
      <div className="mb-6">
        <Button variant="ghost" onClick={onBack} className="mb-4">
          <ArrowLeft size={18} className="mr-2" />
          Back to Projects
        </Button>

        <div className="flex items-start justify-between">
          <div className="flex-1">
            <div className="flex items-center gap-3 mb-2">
              <h1 className="text-3xl font-bold text-foreground">{project.name}</h1>
              <StatusBadge status={project.status} />
            </div>

            <p className="text-foreground-muted mb-4">{project.description}</p>

            {project.dueDate && (
              <div className="flex items-center gap-2 text-sm text-foreground-muted">
                <Calendar size={16} />
                <span>Due {formatDate(project.dueDate)}</span>
              </div>
            )}
          </div>

          <Button variant="secondary" onClick={onEdit}>
            <Edit2 size={18} className="mr-2" />
            Edit
          </Button>
        </div>
      </div>

      <ProjectStats stats={project.stats} />
    </div>
  )
}
