import { useState, useRef, useEffect } from 'react'
import { ChevronDown } from 'lucide-react'
import { cn } from '@/lib/utils'

interface DropdownOption {
  label: string
  value: string
  onClick: () => void
}

interface DropdownProps {
  trigger: React.ReactNode
  options: DropdownOption[]
  align?: 'left' | 'right'
}

export default function Dropdown({ trigger, options, align = 'right' }: DropdownProps) {
  const [isOpen, setIsOpen] = useState(false)
  const dropdownRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target as Node)) {
        setIsOpen(false)
      }
    }

    document.addEventListener('mousedown', handleClickOutside)
    return () => document.removeEventListener('mousedown', handleClickOutside)
  }, [])

  return (
    <div className="relative" ref={dropdownRef}>
      <button onClick={() => setIsOpen(!isOpen)}>
        {trigger}
      </button>

      {isOpen && (
        <div
          className={cn(
            'absolute top-full mt-2 min-w-[200px] bg-background-elevated border border-border',
            'rounded-lg shadow-xl py-2 z-50 animate-scale-in',
            align === 'right' ? 'right-0' : 'left-0'
          )}
        >
          {options.map((option) => (
            <button
              key={option.value}
              onClick={() => {
                option.onClick()
                setIsOpen(false)
              }}
              className="w-full px-4 py-2 text-left text-sm text-foreground hover:bg-background-hover transition-colors"
            >
              {option.label}
            </button>
          ))}
        </div>
      )}
    </div>
  )
}

