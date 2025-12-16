import { useQuery } from '@apollo/client'
import { GET_ORGANIZATION_STATS } from '@/lib/graphql/queries/organization'
import { OrganizationStats } from '@/types'
import { FolderKanban, CheckCircle2, Clock, AlertTriangle } from 'lucide-react'
import Card, { CardContent } from './ui/Card'
import LoadingSpinner from './common/LoadingSpinner'
import Button from './ui/Button'

interface DashboardProps {
  onNavigateToProjects: () => void
}

export default function Dashboard({ onNavigateToProjects }: DashboardProps) {
  const { data, loading } = useQuery(GET_ORGANIZATION_STATS)

  if (loading) {
    return (
      <div className="flex items-center justify-center py-12">
        <LoadingSpinner size="lg" />
      </div>
    )
  }

  const stats: OrganizationStats = data?.organizationStats

  if (!stats) {
    return <div>No data available</div>
  }

  const projectStats = [
    {
      label: 'Total Projects',
      value: stats.projectStats.totalProjects,
      icon: FolderKanban,
      color: 'text-blue-400',
      bgColor: 'bg-blue-500/10',
    },
    {
      label: 'Active Projects',
      value: stats.projectStats.activeProjects,
      icon: Clock,
      color: 'text-green-400',
      bgColor: 'bg-green-500/10',
    },
    {
      label: 'Completed',
      value: stats.projectStats.completedProjects,
      icon: CheckCircle2,
      color: 'text-emerald-400',
      bgColor: 'bg-emerald-500/10',
    },
    {
      label: 'On Hold',
      value: stats.projectStats.onHoldProjects,
      icon: AlertTriangle,
      color: 'text-amber-400',
      bgColor: 'bg-amber-500/10',
    },
  ]

  const taskStats = [
    {
      label: 'Total Tasks',
      value: stats.taskStats.totalTasks,
      color: 'text-foreground',
    },
    {
      label: 'To Do',
      value: stats.taskStats.todoTasks,
      color: 'text-slate-400',
    },
    {
      label: 'In Progress',
      value: stats.taskStats.inProgressTasks,
      color: 'text-blue-400',
    },
    {
      label: 'Done',
      value: stats.taskStats.doneTasks,
      color: 'text-green-400',
    },
    {
      label: 'Blocked',
      value: stats.taskStats.blockedTasks,
      color: 'text-red-400',
    },
    {
      label: 'Overdue',
      value: stats.taskStats.overdueTasks,
      color: 'text-amber-400',
    },
  ]

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <div>
          <h1 className="text-2xl font-bold text-foreground mb-1">Dashboard</h1>
          <p className="text-foreground-muted">Overview of your projects and tasks</p>
        </div>
        <Button onClick={onNavigateToProjects}>
          View All Projects
        </Button>
      </div>

      <div className="space-y-8">
        <div>
          <h2 className="text-lg font-semibold text-foreground mb-4">Projects Overview</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            {projectStats.map((stat) => {
              const Icon = stat.icon
              return (
                <Card key={stat.label}>
                  <CardContent>
                    <div className="flex items-center justify-between">
                      <div>
                        <p className="text-foreground-muted text-sm mb-1">{stat.label}</p>
                        <p className="text-3xl font-bold text-foreground">{stat.value}</p>
                      </div>
                      <div className={`w-12 h-12 rounded-lg flex items-center justify-center ${stat.bgColor}`}>
                        <Icon size={24} className={stat.color} strokeWidth={2} />
                      </div>
                    </div>
                  </CardContent>
                </Card>
              )
            })}
          </div>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-foreground mb-4">Tasks Overview</h2>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
            {taskStats.map((stat) => (
              <Card key={stat.label}>
                <CardContent>
                  <p className="text-foreground-muted text-sm mb-2">{stat.label}</p>
                  <p className={`text-2xl font-bold ${stat.color}`}>{stat.value}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>

        <div>
          <Card>
            <CardContent>
              <h3 className="text-lg font-semibold text-foreground mb-2">
                Overall Completion Rate
              </h3>
              <div className="flex items-center gap-4">
                <div className="flex-1">
                  <div className="w-full bg-background-elevated rounded-full h-4 overflow-hidden">
                    <div
                      className="h-full bg-gradient-to-r from-blue-500 to-green-500 transition-all duration-300"
                      style={{ width: `${stats.completionRate}%` }}
                    />
                  </div>
                </div>
                <span className="text-2xl font-bold text-foreground">
                  {Math.round(stats.completionRate)}%
                </span>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  )
}
