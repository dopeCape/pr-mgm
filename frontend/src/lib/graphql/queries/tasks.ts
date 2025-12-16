import { gql } from '@apollo/client'

export const GET_TASKS = gql`
  query GetTasks($filter: TaskFilterInput, $orderBy: TaskOrderInput, $limit: Int) {
    tasks(filter: $filter, orderBy: $orderBy, limit: $limit) {
      id
      title
      description
      status
      assigneeEmail
      priority
      dueDate
      commentCount
      isOverdue
      createdAt
      updatedAt
      project {
        id
        name
      }
    }
  }
`

export const GET_TASK = gql`
  query GetTask($id: ID!) {
    task(id: $id) {
      id
      title
      description
      status
      assigneeEmail
      priority
      dueDate
      commentCount
      isOverdue
      createdAt
      updatedAt
      project {
        id
        name
        status
      }
    }
  }
`

export const GET_TASKS_CONNECTION = gql`
  query GetTasksConnection(
    $first: Int
    $after: String
    $filter: TaskFilterInput
  ) {
    tasksConnection(first: $first, after: $after, filter: $filter) {
      edges {
        node {
          id
          title
          description
          status
          assigneeEmail
          priority
          dueDate
          isOverdue
          commentCount
          project {
            id
            name
          }
        }
        cursor
      }
      pageInfo {
        hasNextPage
        endCursor
      }
      totalCount
    }
  }
`

export const GET_TASK_COMMENTS = gql`
  query GetTaskComments($taskId: ID!) {
    taskComments(taskId: $taskId) {
      id
      content
      authorEmail
      createdAt
      updatedAt
    }
  }
`

export const GET_TASK_STATS = gql`
  query GetTaskStats {
    taskStats {
      totalTasks
      todoTasks
      inProgressTasks
      doneTasks
      blockedTasks
      overdueTasks
    }
  }
`

