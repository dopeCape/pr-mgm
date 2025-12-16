export interface Organization {
  id: string
  name: string
  slug: string
  contactEmail: string
  isActive: boolean
  createdAt: string
  updatedAt: string
  projectCount: number
}

export interface Project {
  id: string
  name: string
  description: string
  status: ProjectStatus
  dueDate?: string
  createdAt: string
  updatedAt: string
  taskCount: number
  completedTasksCount: number
  completionRate: number
  stats: ProjectStats
}

export interface ProjectStats {
  totalTasks: number
  completedTasks: number
  inProgressTasks: number
  todoTasks: number
  completionRate: number
}

export type ProjectStatus = 'ACTIVE' | 'COMPLETED' | 'ON_HOLD' | 'ARCHIVED'

export interface Task {
  id: string
  project: Project
  title: string
  description: string
  status: TaskStatus
  assigneeEmail: string
  dueDate?: string
  priority: TaskPriority
  createdAt: string
  updatedAt: string
  commentCount: number
  isOverdue: boolean
}

export type TaskStatus = 'TODO' | 'IN_PROGRESS' | 'DONE' | 'BLOCKED'
export type TaskPriority = 0 | 1 | 2 | 3

export interface TaskComment {
  id: string
  content: string
  authorEmail: string
  createdAt: string
  updatedAt: string
}

export interface OrganizationStats {
  projectStats: {
    totalProjects: number
    activeProjects: number
    completedProjects: number
    onHoldProjects: number
  }
  taskStats: {
    totalTasks: number
    todoTasks: number
    inProgressTasks: number
    doneTasks: number
    blockedTasks: number
    overdueTasks: number
  }
  completionRate: number
}

export interface PageInfo {
  hasNextPage: boolean
  hasPreviousPage: boolean
  startCursor?: string
  endCursor?: string
}

export interface ProjectConnection {
  edges: Array<{
    node: Project
    cursor: string
  }>
  pageInfo: PageInfo
  totalCount?: number
}

export interface TaskConnection {
  edges: Array<{
    node: Task
    cursor: string
  }>
  pageInfo: PageInfo
  totalCount?: number
}
