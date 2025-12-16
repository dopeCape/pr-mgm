import { gql } from '@apollo/client'

export const CREATE_COMMENT = gql`
  mutation CreateComment($input: CreateCommentInput!) {
    createComment(input: $input) {
      success
      errors
      comment {
        id
        content
        authorEmail
        createdAt
        updatedAt
      }
    }
  }
`

export const UPDATE_COMMENT = gql`
  mutation UpdateComment($input: UpdateCommentInput!) {
    updateComment(input: $input) {
      success
      errors
      comment {
        id
        content
        updatedAt
      }
    }
  }
`

export const DELETE_COMMENT = gql`
  mutation DeleteComment($id: ID!) {
    deleteComment(id: $id) {
      success
      errors
    }
  }
`
