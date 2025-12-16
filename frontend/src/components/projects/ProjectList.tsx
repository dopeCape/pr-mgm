import { useState } from 'react'
import { Plus, Filter } from 'lucide-react'
import { useProjects } from '@/hooks/useProjects'
import ProjectCard from './ProjectCard'
import CreateProjectModal from './CreateProjectModal'
import ProjectFilters from './ProjectFilters'
import Button from '../ui/Button'
import EmptyState from '../ui/EmptyState'
import { SkeletonCard } from '../ui/Skeleton'
import { FolderKanban } from 'lucide-react'

interface ProjectListProps {
  onSelectProject: (id: string) => void
}

export default function ProjectList({ onSelectProject }: ProjectListProps) {
  const [isCreateModalOpen, setIsCreateModalOpen] = useState(false)
  const [isFilterOpen, setIsFilterOpen] = useState(false)
  const [filters, setFilters] = useState({})

  const { projects, loading, refetch } = useProjects(filters)

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <div>
          <h1 className="text-2xl font-bold text-foreground mb-1">Projects</h1>
          <p className="text-foreground-muted">Manage your projects and track progress</p>
        </div>

        <div className="flex items-center gap-3">
          <Button
            variant="secondary"
            onClick={() => setIsFilterOpen(!isFilterOpen)}
          >
            <Filter size={18} className="mr-2" />
            Filters
          </Button>

          <Button onClick={() => setIsCreateModalOpen(true)}>
            <Plus size={18} className="mr-2" />
            New Project
          </Button>
        </div>
      </div>

      {isFilterOpen && (
        <ProjectFilters
          filters={filters}
          onFiltersChange={setFilters}
          onClose={() => setIsFilterOpen(false)}
        />
      )}

      {loading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {[...Array(6)].map((_, i) => (
            <SkeletonCard key={i} />
          ))}
        </div>
      ) : projects.length === 0 ? (
        <EmptyState
          icon={FolderKanban}
          title="No projects found"
          description="Create your first project to start tracking tasks and managing your work."
          action={{
            label: 'Create Project',
            onClick: () => setIsCreateModalOpen(true),
          }}
        />
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {projects.map((project) => (
            <ProjectCard
              key={project.id}
              project={project}
              onClick={() => onSelectProject(project.id)}
            />
          ))}
        </div>
      )}

      <CreateProjectModal
        isOpen={isCreateModalOpen}
        onClose={() => setIsCreateModalOpen(false)}
        onSuccess={() => {
          refetch()
          setIsCreateModalOpen(false)
        }}
      />
    </div>
  )
}

