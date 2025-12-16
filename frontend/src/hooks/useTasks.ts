import { useQuery } from '@apollo/client'
import { GET_TASKS } from '@/lib/graphql/queries/tasks'
import { Task } from '@/types'

export function useTasks(filters: any = {}) {
  const { data, loading, error, refetch } = useQuery(GET_TASKS, {
    variables: {
      filter: filters,
      orderBy: { field: 'priority', direction: 'DESC' },
      limit: 100,
    },
    fetchPolicy: 'cache-and-network',
  })

  return {
    tasks: (data?.tasks || []) as Task[],
    loading,
    error,
    refetch,
  }
}
