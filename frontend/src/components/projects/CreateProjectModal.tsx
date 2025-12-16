import { useState } from 'react'
import { useMutation } from '@apollo/client'
import { CREATE_PROJECT } from '@/lib/graphql/mutations/projects'
import Modal from '../ui/Modal'
import Input from '../ui/Input'
import Button from '../ui/Button'
import { useToast } from '@/hooks/useToast'

interface CreateProjectModalProps {
  isOpen: boolean
  onClose: () => void
  onSuccess: () => void
}

export default function CreateProjectModal({ isOpen, onClose, onSuccess }: CreateProjectModalProps) {
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    dueDate: '',
  })

  const { showToast } = useToast()
  const [createProject, { loading }] = useMutation(CREATE_PROJECT)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    try {
      const result = await createProject({
        variables: {
          input: {
            name: formData.name,
            description: formData.description,
            status: 'ACTIVE',
            dueDate: formData.dueDate || null,
          },
        },
      })

      if (result.data?.createProject?.success) {
        showToast('success', 'Project created successfully')
        setFormData({ name: '', description: '', dueDate: '' })
        onSuccess()
      } else {
        showToast('error', result.data?.createProject?.errors?.join(', ') || 'Failed to create project')
      }
    } catch (error) {
      showToast('error', 'An error occurred while creating the project')
    }
  }

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title="Create New Project"
      footer={
        <>
          <Button variant="secondary" onClick={onClose}>
            Cancel
          </Button>
          <Button onClick={handleSubmit} isLoading={loading}>
            Create Project
          </Button>
        </>
      }
    >
      <form onSubmit={handleSubmit} className="space-y-4">
        <Input
          label="Project Name"
          placeholder="Enter project name"
          value={formData.name}
          onChange={(e) => setFormData({ ...formData, name: e.target.value })}
          required
        />

        <div>
          <label className="block text-sm font-medium text-foreground-secondary mb-2">
            Description
          </label>
          <textarea
            placeholder="Enter project description"
            value={formData.description}
            onChange={(e) => setFormData({ ...formData, description: e.target.value })}
            className="w-full min-h-[100px] px-4 py-2 bg-background-surface border border-border rounded-lg
                     text-foreground placeholder:text-foreground-disabled resize-none
                     focus:outline-none focus:ring-2 focus:ring-accent focus:border-transparent"
          />
        </div>

        <Input
          label="Due Date"
          type="date"
          value={formData.dueDate}
          onChange={(e) => setFormData({ ...formData, dueDate: e.target.value })}
        />
      </form>
    </Modal>
  )
}

