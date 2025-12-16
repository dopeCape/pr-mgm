import { useState } from 'react'
import { useQuery, useMutation } from '@apollo/client'
import { GET_TASK_COMMENTS } from '@/lib/graphql/queries/tasks'
import { CREATE_COMMENT } from '@/lib/graphql/mutations/comments'
import { TaskComment } from '@/types'
import { Send } from 'lucide-react'
import { getRelativeTime } from '@/lib/utils'
import Button from '../ui/Button'
import Avatar from '../common/Avatar'
import Card, { CardHeader, CardContent } from '../ui/Card'
import { useToast } from '@/hooks/useToast'

interface TaskCommentsProps {
  taskId: string
}

export default function TaskComments({ taskId }: TaskCommentsProps) {
  const [newComment, setNewComment] = useState('')
  const { showToast } = useToast()

  const { data, loading, refetch } = useQuery(GET_TASK_COMMENTS, {
    variables: { taskId },
  })

  const [createComment, { loading: creating }] = useMutation(CREATE_COMMENT)

  const comments: TaskComment[] = data?.taskComments || []

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    if (!newComment.trim()) return

    try {
      const result = await createComment({
        variables: {
          input: {
            taskId,
            content: newComment,
            authorEmail: 'user@example.com',
          },
        },
      })

      if (result.data?.createComment?.success) {
        setNewComment('')
        refetch()
        showToast('success', 'Comment added')
      } else {
        showToast('error', 'Failed to add comment')
      }
    } catch (error) {
      showToast('error', 'An error occurred')
    }
  }

  return (
    <Card>
      <CardHeader>
        <h3 className="text-lg font-semibold text-foreground">
          Comments ({comments.length})
        </h3>
      </CardHeader>

      <CardContent>
        <form onSubmit={handleSubmit} className="mb-4">
          <div className="flex gap-3">
            <Avatar email="user@example.com" size="sm" />
            <div className="flex-1 flex gap-2">
              <input
                type="text"
                placeholder="Add a comment..."
                value={newComment}
                onChange={(e) => setNewComment(e.target.value)}
                className="flex-1 h-10 px-4 bg-background-elevated border border-border rounded-lg
                         text-foreground placeholder:text-foreground-disabled
                         focus:outline-none focus:ring-2 focus:ring-accent focus:border-transparent"
              />
              <Button type="submit" size="sm" isLoading={creating} disabled={!newComment.trim()}>
                <Send size={16} />
              </Button>
            </div>
          </div>
        </form>

        <div className="space-y-4">
          {loading ? (
            <p className="text-center text-foreground-muted py-4">Loading comments...</p>
          ) : comments.length === 0 ? (
            <p className="text-center text-foreground-muted py-4">No comments yet</p>
          ) : (
            comments.map((comment) => (
              <div key={comment.id} className="flex gap-3">
                <Avatar email={comment.authorEmail} size="sm" />
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-1">
                    <span className="text-sm font-medium text-foreground">
                      {comment.authorEmail.split('@')[0]}
                    </span>
                    <span className="text-xs text-foreground-muted">
                      {getRelativeTime(comment.createdAt)}
                    </span>
                  </div>
                  <p className="text-sm text-foreground-secondary">{comment.content}</p>
                </div>
              </div>
            ))
          )}
        </div>
      </CardContent>
    </Card>
  )
}
