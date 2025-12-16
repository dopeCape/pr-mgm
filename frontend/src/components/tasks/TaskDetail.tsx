import { useQuery } from '@apollo/client'
import { useState } from 'react'
import { GET_TASK } from '@/lib/graphql/queries/tasks'
import { Task } from '@/types'
import { ArrowLeft, Calendar, Edit2, User } from 'lucide-react'
import { formatDateTime } from '@/lib/utils'
import Button from '../ui/Button'
import StatusBadge from '../common/StatusBadge'
import PriorityBadge from '../common/PriorityBadge'
import Avatar from '../common/Avatar'
import TaskComments from './TaskComments'
import EditTaskModal from './EditTaskModal'
import LoadingSpinner from '../common/LoadingSpinner'
import Card, { CardHeader, CardContent } from '../ui/Card'

interface TaskDetailProps {
  taskId: string
  onBack: () => void
  onUpdate: () => void
}

export default function TaskDetail({ taskId, onBack, onUpdate }: TaskDetailProps) {
  const [isEditModalOpen, setIsEditModalOpen] = useState(false)
  const { data, loading, refetch } = useQuery(GET_TASK, {
    variables: { id: taskId },
  })

  if (loading) {
    return <LoadingSpinner size="lg" />
  }

  const task: Task = data?.task

  if (!task) {
    return <div>Task not found</div>
  }

  return (
    <div>
      <Button variant="ghost" onClick={onBack} className="mb-4">
        <ArrowLeft size={18} className="mr-2" />
        Back
      </Button>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-6">
          <Card>
            <CardHeader>
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <h1 className="text-2xl font-bold text-foreground mb-2">{task.title}</h1>
                  <div className="flex items-center gap-3">
                    <StatusBadge status={task.status} />
                    <PriorityBadge priority={task.priority} />
                  </div>
                </div>
                <Button variant="secondary" size="sm" onClick={() => setIsEditModalOpen(true)}>
                  <Edit2 size={16} className="mr-2" />
                  Edit
                </Button>
              </div>
            </CardHeader>

            <CardContent>
              <h3 className="text-sm font-medium text-foreground-muted mb-2">Description</h3>
              <p className="text-foreground-secondary">
                {task.description || 'No description provided'}
              </p>
            </CardContent>
          </Card>

          <TaskComments taskId={taskId} />
        </div>

        <div className="space-y-4">
          <Card>
            <CardContent>
              <h3 className="text-sm font-medium text-foreground-muted mb-4">Details</h3>

              <div className="space-y-3">
                <div>
                  <p className="text-xs text-foreground-muted mb-1">Assignee</p>
                  <div className="flex items-center gap-2">
                    <Avatar email={task.assigneeEmail} size="sm" />
                    <span className="text-sm text-foreground">{task.assigneeEmail}</span>
                  </div>
                </div>

                {task.dueDate && (
                  <div>
                    <p className="text-xs text-foreground-muted mb-1">Due Date</p>
                    <div className="flex items-center gap-2 text-sm text-foreground">
                      <Calendar size={14} />
                      <span>{formatDateTime(task.dueDate)}</span>
                    </div>
                  </div>
                )}

                <div>
                  <p className="text-xs text-foreground-muted mb-1">Project</p>
                  <p className="text-sm text-foreground">{task.project.name}</p>
                </div>

                <div>
                  <p className="text-xs text-foreground-muted mb-1">Created</p>
                  <p className="text-sm text-foreground-secondary">{formatDateTime(task.createdAt)}</p>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>

      <EditTaskModal
        isOpen={isEditModalOpen}
        onClose={() => setIsEditModalOpen(false)}
        task={task}
        onSuccess={() => {
          refetch()
          onUpdate()
          setIsEditModalOpen(false)
        }}
      />
    </div>
  )
}

