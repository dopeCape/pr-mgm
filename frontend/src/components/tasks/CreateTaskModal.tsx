import { useState } from 'react'
import { useMutation } from '@apollo/client'
import { CREATE_TASK } from '@/lib/graphql/mutations/tasks'
import { TaskPriority } from '@/types'
import Modal from '../ui/Modal'
import Input from '../ui/Input'
import Button from '../ui/Button'
import { useToast } from '@/hooks/useToast'

interface CreateTaskModalProps {
  isOpen: boolean
  onClose: () => void
  projectId: string
  onSuccess: () => void
}

export default function CreateTaskModal({ isOpen, onClose, projectId, onSuccess }: CreateTaskModalProps) {
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    assigneeEmail: '',
    dueDate: '',
    priority: 1 as TaskPriority,
  })

  const { showToast } = useToast()
  const [createTask, { loading }] = useMutation(CREATE_TASK)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    try {
      const result = await createTask({
        variables: {
          input: {
            projectId,
            title: formData.title,
            description: formData.description,
            assigneeEmail: formData.assigneeEmail,
            status: 'TODO',
            priority: formData.priority,
            dueDate: formData.dueDate || null,
          },
        },
      })

      if (result.data?.createTask?.success) {
        showToast('success', 'Task created successfully')
        setFormData({
          title: '',
          description: '',
          assigneeEmail: '',
          dueDate: '',
          priority: 1,
        })
        onSuccess()
      } else {
        showToast('error', result.data?.createTask?.errors?.join(', ') || 'Failed to create task')
      }
    } catch (error) {
      showToast('error', 'An error occurred while creating the task')
    }
  }

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title="Create New Task"
      footer={
        <>
          <Button variant="secondary" onClick={onClose}>
            Cancel
          </Button>
          <Button onClick={handleSubmit} isLoading={loading}>
            Create Task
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

