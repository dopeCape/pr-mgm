import { useState, useEffect } from 'react'
import { useMutation } from '@apollo/client'
import { UPDATE_TASK } from '@/lib/graphql/mutations/tasks'
import { Task, TaskStatus, TaskPriority } from '@/types'
import Modal from '../ui/Modal'
import Input from '../ui/Input'
import Button from '../ui/Button'
import { useToast } from '@/hooks/useToast'

interface EditTaskModalProps {
  isOpen: boolean
  onClose: () => void
  task: Task
  onSuccess: () => void
}

const statusOptions: TaskStatus[] = ['TODO', 'IN_PROGRESS', 'DONE', 'BLOCKED']

export default function EditTaskModal({ isOpen, onClose, task, onSuccess }: EditTaskModalProps) {
  const [formData, setFormData] = useState({
    title: task.title,
    description: task.description,
    status: task.status,
    assigneeEmail: task.assigneeEmail,
    priority: task.priority,
    dueDate: task.dueDate || '',
  })

  const { showToast } = useToast()
  const [updateTask, { loading }] = useMutation(UPDATE_TASK)

  useEffect(() => {
    setFormData({
      title: task.title,
      description: task.description,
      status: task.status,
      assigneeEmail: task.assigneeEmail,
      priority: task.priority,
      dueDate: task.dueDate || '',
    })
  }, [task])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    try {
      const result = await updateTask({
        variables: {
          input: {
            id: task.id,
            title: formData.title,
            description: formData.description,
            status: formData.status,
            assigneeEmail: formData.assigneeEmail,
            priority: formData.priority,
            dueDate: formData.dueDate || null,
          },
        },
      })

      if (result.data?.updateTask?.success) {
        showToast('success', 'Task updated successfully')
        onSuccess()
      } else {
        showToast('error', result.data?.updateTask?.errors?.join(', ') || 'Failed to update task')
      }
    } catch (error) {
      showToast('error', 'An error occurred while updating the task')
    }
  }

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title="Edit Task"
      footer={
        <>
          <Button variant="secondary" onClick={onClose}>
            Cancel
          </Button>
          <Button onClick={handleSubmit} isLoading={loading}>
            Save Changes
          </Button>
        </>
      }
    >
      <form onSubmit={handleSubmit} className="space-y-4">
        <Input
          label="Task Title"
          placeholder="Enter task title"
          value={formData.title}
          onChange={(e) => setFormData({ ...formData, title: e.target.value })}
          required
        />

        <div>
          <label className="block text-sm font-medium text-foreground-secondary mb-2">
            Description
          </label>
          <textarea
            placeholder="Enter task description"
            value={formData.description}
            onChange={(e) => setFormData({ ...formData, description: e.target.value })}
            className="w-full min-h-[100px] px-4 py-2 bg-background-surface border border-border rounded-lg
                     text-foreground placeholder:text-foreground-disabled resize-none
                     focus:outline-none focus:ring-2 focus:ring-accent focus:border-transparent"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-foreground-secondary mb-2">
            Status
          </label>
          <select
            value={formData.status}
            onChange={(e) => setFormData({ ...formData, status: e.target.value as TaskStatus })}
            className="w-full h-10 px-4 bg-background-surface border border-border rounded-lg
                     text-foreground focus:outline-none focus:ring-2 focus:ring-accent"
          >
            {statusOptions.map((status) => (
              <option key={status} value={status}>
                {status.replace('_', ' ')}
              </option>
            ))}
          </select>
        </div>

        <Input
          label="Assignee Email"
          type="email"
          placeholder="assignee@example.com"
          value={formData.assigneeEmail}
          onChange={(e) => setFormData({ ...formData, assigneeEmail: e.target.value })}
        />

        <div>
          <label className="block text-sm font-medium text-foreground-secondary mb-2">
            Priority
          </label>
          <select
            value={formData.priority}
            onChange={(e) => setFormData({ ...formData, priority: Number(e.target.value) as TaskPriority })}
            className="w-full h-10 px-4 bg-background-surface border border-border rounded-lg
                     text-foreground focus:outline-none focus:ring-2 focus:ring-accent"
          >
            <option value={0}>Low</option>
            <option value={1}>Medium</option>
            <option value={2}>High</option>
            <option value={3}>Urgent</option>
          </select>
        </div>

        <Input
          label="Due Date"
          type="datetime-local"
          value={formData.dueDate}
          onChange={(e) => setFormData({ ...formData, dueDate: e.target.value })}
        />
      </form>
    </Modal>
  )
}
