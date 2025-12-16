import { useQuery } from '@apollo/client'
import { GET_CURRENT_ORGANIZATION } from '@/lib/graphql/queries/organization'
import { Organization } from '@/types'

export function useOrganization() {
  const { data, loading, error } = useQuery(GET_CURRENT_ORGANIZATION, {
    fetchPolicy: 'cache-and-network',
  })

  return {
    organization: data?.currentOrganization as Organization | undefined,
    loading,
    error,
  }
}

