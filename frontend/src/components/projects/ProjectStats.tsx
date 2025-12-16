import { ProjectStats as IProjectStats } from '@/types'
import { CheckCircle2, Circle, Clock, ListTodo } from 'lucide-react'
import Card, { CardContent } from '../ui/Card'

interface ProjectStatsProps {
  stats: IProjectStats
}

export default function ProjectStats({ stats }: ProjectStatsProps) {
  const statItems = [
    {
      label: 'Total Tasks',
      value: stats.totalTasks,
      icon: ListTodo,
      color: 'text-foreground-secondary',
    },
    {
      label: 'To Do',
      value: stats.todoTasks,
      icon: Circle,
      color: 'text-slate-400',
    },
    {
      label: 'In Progress',
      value: stats.inProgressTasks,
      icon: Clock,
      color: 'text-blue-400',
    },
    {
      label: 'Completed',
      value: stats.completedTasks,
      icon: CheckCircle2,
      color: 'text-green-400',
    },
  ]

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
      {statItems.map((item) => {
        const Icon = item.icon
        return (
          <Card key={item.label}>
            <CardContent>
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-foreground-muted text-sm mb-1">{item.label}</p>
                  <p className="text-2xl font-bold text-foreground">{item.value}</p>
                </div>
                <div className={`${item.color}`}>
                  <Icon size={32} strokeWidth={1.5} />
                </div>
              </div>
            </CardContent>
          </Card>
        )
      })}
    </div>
  )
}

