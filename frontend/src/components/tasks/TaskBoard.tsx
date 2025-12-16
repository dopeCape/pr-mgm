import { useState } from 'react'
import { Plus, ArrowLeft, List } from 'lucide-react'
import { useTasks } from '@/hooks/useTasks'
import { TaskStatus } from '@/types'
import TaskCard from './TaskCard'
import CreateTaskModal from './CreateTaskModal'
import TaskDetail from './TaskDetail'
import Button from '../ui/Button'
import EmptyState from '../ui/EmptyState'
import { LayoutDashboard } from 'lucide-react'

interface TaskBoardProps {
  projectId: string | null
  onBack: () => void
}

const columns: { status: TaskStatus; label: string; color: string }[] = [
  { status: 'TODO', label: 'To Do', color: 'border-slate-500' },
  { status: 'IN_PROGRESS', label: 'In Progress', color: 'border-blue-500' },
  { status: 'DONE', label: 'Done', color: 'border-green-500' },
  { status: 'BLOCKED', label: 'Blocked', color: 'border-red-500' },
]

export default function TaskBoard({ projectId, onBack }: TaskBoardProps) {
  const [isCreateModalOpen, setIsCreateModalOpen] = useState(false)
  const [selectedTaskId, setSelectedTaskId] = useState<string | null>(null)

  const filters = projectId ? { projectId } : {}
  const { tasks, loading, refetch } = useTasks(filters)

  const tasksByStatus = columns.reduce((acc, col) => {
    acc[col.status] = tasks.filter((task) => task.status === col.status)
    return acc
  }, {} as Record<TaskStatus, typeof tasks>)

  if (selectedTaskId) {
    return (
      <TaskDetail
        taskId={selectedTaskId}
        onBack={() => setSelectedTaskId(null)}
        onUpdate={refetch}
      />
    )
  }

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <div>
          <Button variant="ghost" onClick={onBack} className="mb-2">
            <ArrowLeft size={18} className="mr-2" />
            Back
          </Button>
          <h1 className="text-2xl font-bold text-foreground">Task Board</h1>
        </div>

        <Button onClick={() => setIsCreateModalOpen(true)}>
          <Plus size={18} className="mr-2" />
          New Task
        </Button>
      </div>

      {loading ? (
        <div className="flex items-center justify-center py-12">
          <div className="animate-spin w-8 h-8 border-2 border-accent border-t-transparent rounded-full" />
        </div>
      ) : tasks.length === 0 ? (
        <EmptyState
          icon={LayoutDashboard}
          title="No tasks found"
          description="Create your first task to start organizing your work."
          action={{
            label: 'Create Task',
            onClick: () => setIsCreateModalOpen(true),
          }}
        />
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {columns.map((column) => (
            <div key={column.status} className="flex flex-col">
              <div className={`border-t-2 ${column.color} rounded-t-lg bg-background-surface p-3 mb-3`}>
                <h3 className="font-semibold text-foreground">
                  {column.label}
                  <span className="ml-2 text-foreground-muted text-sm">
                    {tasksByStatus[column.status]?.length || 0}
                  </span>
                </h3>
              </div>

              <div className="space-y-3 flex-1">
                {tasksByStatus[column.status]?.map((task) => (
                  <TaskCard
                    key={task.id}
                    task={task}
                    onClick={() => setSelectedTaskId(task.id)}
                  />
                ))}
              </div>
            </div>
          ))}
        </div>
      )}

      {projectId && (
        <CreateTaskModal
          isOpen={isCreateModalOpen}
          onClose={() => setIsCreateModalOpen(false)}
          projectId={projectId}
          onSuccess={() => {
            refetch()
            setIsCreateModalOpen(false)
          }}
        />
      )}
    </div>
  )
}
