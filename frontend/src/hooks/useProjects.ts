import { useQuery } from '@apollo/client'
import { GET_PROJECTS } from '@/lib/graphql/queries/projects'
import { Project } from '@/types'

export function useProjects(filters: any = {}) {
  const { data, loading, error, refetch } = useQuery(GET_PROJECTS, {
    variables: {
      filter: filters,
      limit: 50,
      offset: 0,
    },
    fetchPolicy: 'cache-and-network',
  })

  return {
    projects: (data?.projects || []) as Project[],
    loading,
    error,
    refetch,
  }
}

