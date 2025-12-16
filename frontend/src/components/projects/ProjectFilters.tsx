import { ProjectStatus } from '@/types'
import { X } from 'lucide-react'
import Button from '../ui/Button'
import Card from '../ui/Card'

interface ProjectFiltersProps {
  filters: any
  onFiltersChange: (filters: any) => void
  onClose: () => void
}

const statusOptions: ProjectStatus[] = ['ACTIVE', 'COMPLETED', 'ON_HOLD', 'ARCHIVED']

export default function ProjectFilters({ filters, onFiltersChange, onClose }: ProjectFiltersProps) {
  const handleStatusToggle = (status: ProjectStatus) => {
    const currentStatuses = filters.status || []
    const newStatuses = currentStatuses.includes(status)
      ? currentStatuses.filter((s: ProjectStatus) => s !== status)
      : [...currentStatuses, status]

    onFiltersChange({ ...filters, status: newStatuses })
  }

  const handleClear = () => {
    onFiltersChange({})
  }

  return (
    <Card className="mb-6">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold text-foreground">Filters</h3>
        <button onClick={onClose} className="text-foreground-muted hover:text-foreground">
          <X size={20} />
        </button>
      </div>

      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-foreground-secondary mb-2">
            Status
          </label>
          <div className="flex flex-wrap gap-2">
            {statusOptions.map((status) => {
              const isSelected = (filters.status || []).includes(status)
              return (
                <button
                  key={status}
                  onClick={() => handleStatusToggle(status)}
                  className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${isSelected
                    ? 'bg-accent text-white'
                    : 'bg-background-elevated text-foreground-secondary hover:bg-background-hover'
                    }`}
                >
                  {status.replace('_', ' ')}
                </button>
              )
            })}
          </div>
        </div>

        <div className="flex justify-end">
          <Button variant="secondary" size="sm" onClick={handleClear}>
            Clear Filters
          </Button>
        </div>
      </div>
    </Card>
  )
}
