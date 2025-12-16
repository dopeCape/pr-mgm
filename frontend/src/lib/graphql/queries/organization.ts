import { gql } from '@apollo/client'

export const GET_CURRENT_ORGANIZATION = gql`
  query GetCurrentOrganization {
    currentOrganization {
      id
      name
      slug
      contactEmail
      isActive
      projectCount
      createdAt
      updatedAt
    }
  }
`

export const GET_ORGANIZATIONS = gql`
  query GetOrganizations {
    organizations {
      id
      name
      slug
      contactEmail
      isActive
      projectCount
      createdAt
    }
  }
`

export const GET_ORGANIZATION_STATS = gql`
  query GetOrganizationStats {
    organizationStats {
      projectStats {
        totalProjects
        activeProjects
        completedProjects
        onHoldProjects
      }
      taskStats {
        totalTasks
        todoTasks
        inProgressTasks
        doneTasks
        blockedTasks
        overdueTasks
      }
      completionRate
    }
  }
`

