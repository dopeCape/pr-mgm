import { ReactNode } from 'react'
import Sidebar from './Sidebar'
import Header from './Header'

interface MainLayoutProps {
  children: ReactNode
  currentView: string
  onNavigate: (view: string) => void
  organizationName: string
}

export default function MainLayout({ children, currentView, onNavigate, organizationName }: MainLayoutProps) {
  return (
    <div className="flex h-screen bg-background">
      <Sidebar currentView={currentView} onNavigate={onNavigate} />

      <div className="flex-1 flex flex-col overflow-hidden">
        <Header organizationName={organizationName} />

        <main className="flex-1 overflow-auto">
          <div className="max-w-7xl mx-auto p-6">
            {children}
          </div>
        </main>
      </div>
    </div>
  )
}

