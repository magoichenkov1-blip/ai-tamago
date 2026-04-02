<p align="center">
  <img src="demo/screenshot.png" alt="AI Tamago Demo" width="300">
</p>

<h1 align="center">🐣 AI Tamago</h1>

<p align="center">
  <strong>Your AI pet lives in Telegram. Feed it, talk to it, watch it grow.</strong>
</p>

<p align="center">
  <a href="#-quick-start"><img src="https://img.shields.io/badge/demo-live-brightgreen?style=for-the-badge" alt="Demo"></a>
  <img src="https://img.shields.io/badge/python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/telegram-mini%20app-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram">
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="License">
</p>

<p align="center">
  An open-source AI Tamagotchi as a Telegram Mini App.<br>
  Connect any LLM — Claude, GPT, Gemini, Ollama — and raise a virtual companion<br>
  with emotions, needs, and personality.
</p>

---

## ✨ Features

- 🎮 **Tamagotchi mechanics** — Health, Energy, Mood, XP. Your pet grows and evolves
- 🧠 **Any AI backend** — Plug in Claude, GPT-4, Gemini, or local Ollama
- 💬 **Real conversations** — Your pet remembers context and develops personality
- 📱 **Telegram Mini App** — Works inside Telegram, no install needed
- 🎨 **Pixel art style** — Retro vibes, modern AI
- ⭐ **Telegram Stars** — Built-in monetization via Telegram payments
- 🔌 **Plugin architecture** — Easy to add new AI providers

## 🚀 Quick Start

### Demo (no backend needed)

```bash
cd demo && python3 -m http.server 8080
# Open http://localhost:8080
```

### Full Setup

```bash
git clone https://github.com/YOUR_USERNAME/ai-tamago.git
cd ai-tamago/backend
pip install -r requirements.txt
cp .env.example .env  # Add your API keys
python server.py
```

The server starts at `http://localhost:5000` and serves the frontend automatically.

## 🏗 Architecture

```
User (Telegram) → Mini App (Frontend) → Backend API → AI Connector → LLM
                                            ↓
                                     Pet State (JSON / PostgreSQL)
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for details.

## 🔌 Supported AI Providers

| Provider | Status | Model | Notes |
|----------|--------|-------|-------|
| Claude | ✅ Ready | claude-sonnet-4-6 | Best personality |
| OpenAI | ✅ Ready | gpt-4o | Fast responses |
| Ollama | ✅ Ready | any local model | Free, private |
| Gemini | 🔜 Soon | — | PR welcome! |

Adding a new provider takes ~30 lines of code. See [docs/CONNECTORS.md](docs/CONNECTORS.md).

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/state` | Get current pet state |
| `POST` | `/api/chat` | Send message, get AI response |
| `POST` | `/api/feed` | Feed the pet (+health) |
| `POST` | `/api/play` | Play with the pet (+mood, +xp) |

## 🎯 Roadmap

- [x] Demo UI with pixel art
- [x] Multi-provider AI connector architecture
- [x] Flask backend with state management
- [ ] Telegram Bot integration
- [ ] Pet state persistence (PostgreSQL)
- [ ] Leveling & evolution system
- [ ] Cosmetic shop (Telegram Stars)
- [ ] Multiplayer — visit friends' pets
- [ ] Live2D animated characters
- [ ] Voice messages (pet talks back)

## 💡 Why?

AI companions already exist, but they're just chatbots with avatars.

AI Tamago adds **game mechanics** — your pet has needs, grows, evolves, and **dies if you abandon it**. Emotional attachment drives retention. Game loops drive engagement.

Built for Gen Z. Built for Telegram's 900M users. Built for any AI.

## 🛠 Tech Stack

- **Frontend**: Vanilla HTML/CSS/JS (Telegram Mini App compatible)
- **Backend**: Python + Flask
- **AI**: Anthropic / OpenAI / Ollama SDKs
- **State**: JSON file (MVP) → PostgreSQL (production)
- **Deploy**: Docker Compose

## 📄 License

MIT — do whatever you want. See [LICENSE](LICENSE).

## 🤝 Contributing

PRs welcome! Check the roadmap above and pick something.

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/amazing`)
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

<p align="center">Made with 🌸 by Lana & Team</p>
