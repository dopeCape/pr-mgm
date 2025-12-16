import { ORGANIZATION_SLUG } from './apollo'

export interface WebSocketEventHandler {
  onProjectCreated?: (data: any) => void
  onProjectUpdated?: (data: any) => void
  onProjectDeleted?: (data: any) => void
  onTaskCreated?: (data: any) => void
  onTaskUpdated?: (data: any) => void
  onTaskDeleted?: (data: any) => void
  onCommentCreated?: (data: any) => void
}

export class WebSocketClient {
  private ws: WebSocket | null = null
  private handlers: WebSocketEventHandler
  private reconnectAttempts = 0
  private maxReconnectAttempts = 5
  private reconnectDelay = 1000

  constructor(handlers: WebSocketEventHandler) {
    this.handlers = handlers
  }

  connect() {
    try {
      this.ws = new WebSocket(`ws://localhost:8001/ws/updates/${ORGANIZATION_SLUG}/`)

      this.ws.onopen = () => {
        console.log('WebSocket connected')
        this.reconnectAttempts = 0
      }

      this.ws.onmessage = (event) => {
        try {
          const message = JSON.parse(event.data)
          this.handleMessage(message)
        } catch (error) {
          console.error('Failed to parse WebSocket message:', error)
        }
      }

      this.ws.onerror = (error) => {
        console.error('WebSocket error:', error)
      }

      this.ws.onclose = () => {
        console.log('WebSocket disconnected')
        this.attemptReconnect()
      }
    } catch (error) {
      console.error('Failed to connect WebSocket:', error)
      this.attemptReconnect()
    }
  }

  private handleMessage(message: { event_type: string; data: any }) {
    const { event_type, data } = message

    switch (event_type) {
      case 'project.created':
        this.handlers.onProjectCreated?.(data)
        break
      case 'project.updated':
        this.handlers.onProjectUpdated?.(data)
        break
      case 'project.deleted':
        this.handlers.onProjectDeleted?.(data)
        break
      case 'task.created':
        this.handlers.onTaskCreated?.(data)
        break
      case 'task.updated':
        this.handlers.onTaskUpdated?.(data)
        break
      case 'task.deleted':
        this.handlers.onTaskDeleted?.(data)
        break
      case 'comment.created':
        this.handlers.onCommentCreated?.(data)
        break
    }
  }

  private attemptReconnect() {
    if (this.reconnectAttempts >= this.maxReconnectAttempts) {
      console.error('Max reconnection attempts reached')
      return
    }

    this.reconnectAttempts++
    const delay = this.reconnectDelay * Math.pow(2, this.reconnectAttempts - 1)

    console.log(`Attempting to reconnect in ${delay}ms...`)
    setTimeout(() => this.connect(), delay)
  }

  disconnect() {
    if (this.ws) {
      this.ws.close()
      this.ws = null
    }
  }
}
