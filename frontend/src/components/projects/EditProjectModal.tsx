import { useState, useEffect } from 'react'
import { useMutation } from '@apollo/client'
import { UPDATE_PROJECT } from '@/lib/graphql/mutations/projects'
import { Project, ProjectStatus } from '@/types'
import Modal from '../ui/Modal'
import Input from '../ui/Input'
import Button from '../ui/Button'
import { useToast } from '@/hooks/useToast'

interface EditProjectModalProps {
  isOpen: boolean
  onClose: () => void
  project: Project
  onSuccess: () => void
}

const statusOptions: ProjectStatus[] = ['ACTIVE', 'COMPLETED', 'ON_HOLD', 'ARCHIVED']

export default function EditProjectModal({ isOpen, onClose, project, onSuccess }: EditProjectModalProps) {
  const [formData, setFormData] = useState({
    name: project.name,
    description: project.description,
    status: project.status,
    dueDate: project.dueDate || '',
  })

  const { showToast } = useToast()
  const [updateProject, { loading }] = useMutation(UPDATE_PROJECT)

  useEffect(() => {
    setFormData({
      name: project.name,
      description: project.description,
      status: project.status,
      dueDate: project.dueDate || '',
    })
  }, [project])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    try {
      const result = await updateProject({
        variables: {
          input: {
            id: project.id,
            name: formData.name,
            description: formData.description,
            status: formData.status,
            dueDate: formData.dueDate || null,
          },
        },
      })

      if (result.data?.updateProject?.success) {
        showToast('success', 'Project updated successfully')
        onSuccess()
      } else {
        showToast('error', result.data?.updateProject?.errors?.join(', ') || 'Failed to update project')
      }
    } catch (error) {
      showToast('error', 'An error occurred while updating the project')
    }
  }

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title="Edit Project"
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

        <div>
          <label className="block text-sm font-medium text-foreground-secondary mb-2">
            Status
          </label>
          <select
            value={formData.status}
            onChange={(e) => setFormData({ ...formData, status: e.target.value as ProjectStatus })}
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
          label="Due Date"
          type="date"
          value={formData.dueDate}
          onChange={(e) => setFormData({ ...formData, dueDate: e.target.value })}
        />
      </form>
    </Modal>
  )
}

