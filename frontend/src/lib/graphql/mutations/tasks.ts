import { gql } from '@apollo/client'

export const CREATE_TASK = gql`
  mutation CreateTask($input: CreateTaskInput!) {
    createTask(input: $input) {
      success
      errors
      task {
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
        project {
          id
          name
        }
      }
    }
  }
`

export const UPDATE_TASK = gql`
  mutation UpdateTask($input: UpdateTaskInput!) {
    updateTask(input: $input) {
      success
      errors
      task {
        id
        title
        description
        status
        assigneeEmail
        priority
        dueDate
        commentCount
        isOverdue
        updatedAt
        project {
          id
          name
        }
      }
    }
  }
`

export const DELETE_TASK = gql`
  mutation DeleteTask($id: ID!) {
    deleteTask(id: $id) {
      success
      errors
    }
  }
`

