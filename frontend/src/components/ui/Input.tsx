import { InputHTMLAttributes, forwardRef } from 'react'
import { cn } from '@/lib/utils'

interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string
  error?: string
  icon?: React.ReactNode
}

const Input = forwardRef<HTMLInputElement, InputProps>(
  ({ className, label, error, icon, ...props }, ref) => {
    return (
      <div className="w-full">
        {label && (
          <label className="block text-sm font-medium text-foreground-secondary mb-2">
            {label}
          </label>
        )}
        <div className="relative">
          {icon && (
            <div className="absolute left-3 top-1/2 -translate-y-1/2 text-foreground-muted">
              {icon}
            </div>
          )}
          <input
            ref={ref}
            className={cn(
              'w-full h-10 px-4 py-2 bg-background-surface border border-border rounded-lg',
              'text-foreground placeholder:text-foreground-disabled',
              'focus:outline-none focus:ring-2 focus:ring-accent focus:border-transparent',
              'transition-colors disabled:opacity-50 disabled:cursor-not-allowed',
              error && 'border-status-blocked focus:ring-status-blocked',
              icon && 'pl-10',
              className
            )}
            {...props}
          />
        </div>
        {error && (
          <p className="mt-1 text-sm text-status-blocked">{error}</p>
        )}
      </div>
    )
  }
)

Input.displayName = 'Input'

export default Input

