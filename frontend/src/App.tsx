import { useState } from 'react'
import MainLayout from './components/layout/MainLayout'
import Dashboard from './components/Dashboard'
import ProjectList from './components/projects/ProjectList'
import TaskBoard from './components/tasks/TaskBoard'
import { useOrganization } from './hooks/useOrganization'
import LoadingSpinner from './components/common/LoadingSpinner'

type View = 'dashboard' | 'projects' | 'tasks'

function App() {
  const [currentView, setCurrentView] = useState<View>('dashboard')
  const [selectedProjectId, setSelectedProjectId] = useState<string | null>(null)
  const { organization, loading } = useOrganization()

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen bg-background">
        <LoadingSpinner size="lg" />
      </div>
    )
  }

  if (!organization) {
    return (
      <div className="flex items-center justify-center h-screen bg-background">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-foreground mb-2">No Organization Found</h1>
          <p className="text-foreground-muted">Please create an organization to continue</p>
        </div>
      </div>
    )
  }

  const renderView = () => {
    switch (currentView) {
      case 'dashboard':
        return <Dashboard onNavigateToProjects={() => setCurrentView('projects')} />
      case 'projects':
        return (
          <ProjectList
            onSelectProject={(id) => {
              setSelectedProjectId(id)
              setCurrentView('tasks')
            }}
          />
        )
      case 'tasks':
        return (
          <TaskBoard
            projectId={selectedProjectId}
            onBack={() => setCurrentView('projects')}
          />
        )
      default:
        return <Dashboard onNavigateToProjects={() => setCurrentView('projects')} />
    }
  }

  return (
    <MainLayout
      currentView={currentView}
      onNavigate={setCurrentView}
      organizationName={organization.name}
    >
      {renderView()}
    </MainLayout>
  )
}

export default App

