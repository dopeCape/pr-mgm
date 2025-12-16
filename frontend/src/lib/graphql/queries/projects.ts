import { gql } from '@apollo/client'

export const GET_PROJECTS = gql`
  query GetProjects($filter: ProjectFilterInput, $limit: Int, $offset: Int) {
    projects(filter: $filter, limit: $limit, offset: $offset) {
      id
      name
      description
      status
      dueDate
      taskCount
      completedTasksCount
      completionRate
      createdAt
      updatedAt
    }
  }
`

export const GET_PROJECT = gql`
  query GetProject($id: ID!) {
    project(id: $id) {
      id
      name
      description
      status
      dueDate
      taskCount
      completedTasksCount
      completionRate
      createdAt
      updatedAt
      stats {
        totalTasks
        completedTasks
        inProgressTasks
        todoTasks
        completionRate
      }
    }
  }
`

export const GET_PROJECTS_CONNECTION = gql`
  query GetProjectsConnection(
    $first: Int
    $after: String
    $filter: ProjectFilterInput
  ) {
    projectsConnection(first: $first, after: $after, filter: $filter) {
      edges {
        node {
          id
          name
          description
          status
          dueDate
          taskCount
          completedTasksCount
          completionRate
          createdAt
        }
        cursor
      }
      pageInfo {
        hasNextPage
        hasPreviousPage
        startCursor
        endCursor
      }
      totalCount
    }
  }
`

export const GET_PROJECT_STATS = gql`
  query GetProjectStats {
    projectStats {
      totalProjects
      activeProjects
      completedProjects
      onHoldProjects
    }
  }
`

