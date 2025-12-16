import { useState } from 'react'
import { Search, X } from 'lucide-react'
import { debounce } from '@/lib/utils'
import { cn } from '@/lib/utils'

interface SearchBarProps {
  onSearch: (query: string) => void
  placeholder?: string
  className?: string
}

export default function SearchBar({ onSearch, placeholder = 'Search...', className }: SearchBarProps) {
  const [query, setQuery] = useState('')

  const debouncedSearch = debounce((value: string) => {
    onSearch(value)
  }, 300)

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value
    setQuery(value)
    debouncedSearch(value)
  }

  const handleClear = () => {
    setQuery('')
    onSearch('')
  }

  return (
    <div className={cn('relative', className)}>
      <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-foreground-muted" size={18} />
      <input
        type="text"
        placeholder={placeholder}
        value={query}
        onChange={handleChange}
        className="w-full h-10 pl-10 pr-10 bg-background-surface border border-border rounded-lg
                 text-foreground placeholder:text-foreground-disabled
                 focus:outline-none focus:ring-2 focus:ring-accent focus:border-transparent"
      />
      {query && (
        <button
          onClick={handleClear}
          className="absolute right-3 top-1/2 -translate-y-1/2 text-foreground-muted hover:text-foreground"
        >
          <X size={18} />
        </button>
      )}
    </div>
  )
}
