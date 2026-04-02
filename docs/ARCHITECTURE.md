# Architecture

## Overview

AI Tamago follows a simple three-layer architecture:

```
┌─────────────────────────────────────────────┐
│           Telegram Mini App (Frontend)       │
│         Vanilla HTML / CSS / JS              │
└──────────────────┬──────────────────────────┘
                   │ HTTP / JSON
┌──────────────────▼──────────────────────────┐
│              Flask Backend                   │
│                                              │
│  ┌──────────┐  ┌──────────┐  ┌───────────┐  │
│  │ /api/chat│  │/api/feed │  │ /api/play  │  │
│  └────┬─────┘  └────┬─────┘  └─────┬─────┘  │
│       │              │              │         │
│  ┌────▼──────────────▼──────────────▼─────┐  │
│  │           Pet State Manager            │  │
│  │        (JSON file / PostgreSQL)        │  │
│  └────────────────┬───────────────────────┘  │
│                   │                          │
│  ┌────────────────▼───────────────────────┐  │
│  │         AI Connector Layer             │  │
│  │  Claude │ OpenAI │ Ollama │ ...        │  │
│  └────────────────────────────────────────┘  │
└──────────────────────────────────────────────┘
```

## Components

### Frontend (`frontend/`)

A single-page app designed to run as a Telegram Mini App. No build step, no framework — just HTML, CSS, and vanilla JavaScript.

- Communicates with backend via `fetch()` calls
- Displays pet state (health, energy, mood, XP)
- Chat interface for talking to the AI pet
- Action buttons for feeding and playing

### Backend (`backend/`)

A Flask server that handles:

1. **State management** — Pet stats are stored in a JSON file (MVP) with plans to migrate to PostgreSQL for production.
2. **AI routing** — Chat messages are forwarded to the configured AI provider through the connector layer.
3. **Game mechanics** — Feeding, playing, XP gain, and leveling logic.

### AI Connectors (`backend/connectors/`)

A pluggable system for AI providers. Each connector implements the `AIConnector` abstract base class:

```python
class AIConnector(ABC):
    def send_message(self, messages: list[dict], system_prompt: str) -> str: ...
    def name(self) -> str: ...
```

Adding a new provider means creating a single file with ~30 lines of code.

## Data Flow

### Chat

1. User types message in frontend
2. `POST /api/chat` sends message to backend
3. Backend appends to conversation history
4. Last 20 messages sent to AI connector
5. AI response returned to frontend
6. Pet gains XP

### Actions (Feed / Play)

1. User taps action button
2. `POST /api/feed` or `/api/play`
3. Backend checks cooldown (30s)
4. Stats updated, XP gained
5. Updated stats returned to frontend

## Deployment

For production, the recommended setup is:

```yaml
# docker-compose.yml
services:
  app:
    build: ./backend
    ports: ["5000:5000"]
    env_file: .env
  db:
    image: postgres:16
    volumes: ["pgdata:/var/lib/postgresql/data"]
```

The Telegram Bot + Mini App registration is done through [@BotFather](https://t.me/BotFather).
