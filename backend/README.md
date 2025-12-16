# Project Management System - Backend

Multi-tenant project management system with GraphQL API, real-time updates, and advanced filtering.

## Tech Stack

- Django 4.2.8
- GraphQL (Graphene)
- PostgreSQL
- Redis
- Channels (WebSockets)
- pytest

## Features

- Multi-tenant architecture with organization-based isolation
- GraphQL API with queries, mutations, and subscriptions
- Real-time updates via WebSockets
- Advanced filtering, search, and pagination
- Comprehensive test coverage

## Quick Start

### Prerequisites

- Python 3.10+
- PostgreSQL 14+
- Redis 7+

### Installation

1. Clone the repository
2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Copy environment variables:
   ```bash
   cp .env.example .env
   ```

5. Update .env with your database credentials

6. Run migrations:
   ```bash
   python manage.py migrate
   ```

7. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```

8. Run development server:
   ```bash
   python manage.py runserver
   ```

9. Run Channels/WebSocket server:
   ```bash
   daphne -b 0.0.0.0 -p 8001 config.asgi:application
   ```

### Using Docker

```bash
docker-compose up -d
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

## API Endpoints

- GraphQL Playground: `http://localhost:8000/graphql`
- Admin Panel: `http://localhost:8000/admin`
- WebSocket: `ws://localhost:8001/ws/updates/`

## Running Tests

```bash
pytest
pytest --cov=apps
pytest -v -s
```

## Architecture

### Multi-tenancy

All data is scoped to organizations. Organization context is set via:
- Header: `X-Organization-Slug: your-org-slug`
- Middleware automatically filters all queries

### Data Models

- Organization: Top-level tenant entity
- Project: Organization-scoped projects
- Task: Project-scoped tasks
- TaskComment: Task-scoped comments

### GraphQL Schema

See `/graphql` for interactive documentation.

Key features:
- Advanced filtering on all list queries
- Cursor-based pagination
- Real-time subscriptions
- Optimistic updates support

## Development

### Code Structure

```
project/
├── config/          # Django settings
├── apps/
│   ├── core/        # Core models and business logic
│   ├── api/         # GraphQL schema and resolvers
│   └── realtime/    # WebSocket consumers and signals
└── tests/           # Test suite
```

### Design Decisions

1. Multi-tenancy via middleware for automatic data isolation
2. GraphQL for flexible client queries
3. Channels for real-time updates
4. Separate apps for concerns (core, api, realtime)
5. Factory Boy for test data generation

### Trade-offs

- No authentication system (uses email fields for assignees/authors)
- Redis required for WebSocket scaling
- GraphQL subscriptions require persistent connections

### Future Improvements

- Add authentication/authorization layer
- Implement caching strategies
- Add rate limiting
- Background task processing with Celery
- Add file attachments support
```
