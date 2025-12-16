import { TaskPriority, TaskStatus, ProjectStatus } from '@/types'

export const formatDate = (date: string | undefined): string => {
  if (!date) return 'No date'
  const d = new Date(date)
  return d.toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
  })
}

export const formatDateTime = (date: string | undefined): string => {
  if (!date) return 'No date'
  const d = new Date(date)
  return d.toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  })
}

export const getRelativeTime = (date: string): string => {
  const now = new Date()
  const then = new Date(date)
  const diff = now.getTime() - then.getTime()

  const minutes = Math.floor(diff / 60000)
  const hours = Math.floor(diff / 3600000)
  const days = Math.floor(diff / 86400000)

  if (minutes < 1) return 'Just now'
  if (minutes < 60) return `${minutes}m ago`
  if (hours < 24) return `${hours}h ago`
  if (days < 7) return `${days}d ago`

  return formatDate(date)
}

export const getPriorityLabel = (priority: TaskPriority): string => {
  const labels: Record<TaskPriority, string> = {
    0: 'Low',
    1: 'Medium',
    2: 'High',
    3: 'Urgent',
  }
  return labels[priority]
}

export const getStatusColor = (status: TaskStatus | ProjectStatus): string => {
  const colors: Record<string, string> = {
    TODO: 'status-todo',
    IN_PROGRESS: 'status-progress',
    DONE: 'status-done',
    BLOCKED: 'status-blocked',
    ACTIVE: 'status-progress',
    COMPLETED: 'status-done',
    ON_HOLD: 'status-warning',
    ARCHIVED: 'status-todo',
  }
  return colors[status] || 'status-todo'
}

export const cn = (...classes: (string | undefined | null | false)[]): string => {
  return classes.filter(Boolean).join(' ')
}

export const truncate = (str: string, length: number): string => {
  if (str.length <= length) return str
  return str.slice(0, length) + '...'
}

export const debounce = <T extends (...args: any[]) => any>(
  func: T,
  wait: number
): ((...args: Parameters<T>) => void) => {
  let timeout: NodeJS.Timeout | null = null

  return (...args: Parameters<T>) => {
    if (timeout) clearTimeout(timeout)
    timeout = setTimeout(() => func(...args), wait)
  }
}

export const getInitials = (email: string): string => {
  const parts = email.split('@')[0].split('.')
  if (parts.length >= 2) {
    return (parts[0][0] + parts[1][0]).toUpperCase()
  }
  return email.slice(0, 2).toUpperCase()
}

export const calculateCompletionRate = (completed: number, total: number): number => {
  if (total === 0) return 0
  return Math.round((completed / total) * 100)
}

export const isOverdue = (dueDate: string | undefined): boolean => {
  if (!dueDate) return false
  return new Date(dueDate) < new Date()
}
