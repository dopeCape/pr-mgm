import { useEffect } from 'react'
import { CheckCircle, AlertTriangle, XCircle, Info, X } from 'lucide-react'
import { cn } from '@/lib/utils'

export type ToastType = 'success' | 'error' | 'warning' | 'info'

interface ToastProps {
  type: ToastType
  message: string
  onClose: () => void
  duration?: number
}

const icons = {
  success: CheckCircle,
  error: XCircle,
  warning: AlertTriangle,
  info: Info,
}

const styles = {
  success: 'bg-green-900/20 border-green-500/50 text-green-500',
  error: 'bg-red-900/20 border-red-500/50 text-red-500',
  warning: 'bg-amber-900/20 border-amber-500/50 text-amber-500',
  info: 'bg-blue-900/20 border-blue-500/50 text-blue-500',
}

export default function Toast({ type, message, onClose, duration = 5000 }: ToastProps) {
  useEffect(() => {
    const timer = setTimeout(onClose, duration)
    return () => clearTimeout(timer)
  }, [duration, onClose])

  const Icon = icons[type]

  return (
    <div
      className={cn(
        'flex items-center gap-3 p-4 rounded-lg border backdrop-blur-sm',
        'animate-slide-in min-w-[320px] max-w-md',
        styles[type]
      )}
    >
      <Icon size={20} className="flex-shrink-0" />
      <p className="flex-1 text-sm text-foreground">{message}</p>
      <button
        onClick={onClose}
        className="text-foreground-muted hover:text-foreground transition-colors"
      >
        <X size={16} />
      </button>
    </div>
  )
}

export function ToastContainer({ toasts, onRemove }: {
  toasts: Array<{ id: string; type: ToastType; message: string }>
  onRemove: (id: string) => void
}) {
  return (
    <div className="fixed top-4 right-4 z-50 flex flex-col gap-2">
      {toasts.map((toast) => (
        <Toast
          key={toast.id}
          type={toast.type}
          message={toast.message}
          onClose={() => onRemove(toast.id)}
        />
      ))}
    </div>
  )
}

