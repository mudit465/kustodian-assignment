# Design Reasoning

## Architecture
The system is split into a frontend and backend.

- Frontend: Next.js + React + TypeScript
- Backend: FastAPI + PostgreSQL + Playwright
- Real-time communication: WebSockets

This separation keeps responsibilities clean:
frontend handles user interaction, backend handles automation execution.

---

## Why FastAPI
FastAPI was chosen because:

- native async support
- WebSocket support
- automatic API docs
- fast development speed

Since browser automation and database operations are asynchronous, FastAPI fits well.

---

## Why PostgreSQL
PostgreSQL was chosen because the assignment explicitly required it.

It stores:

- job metadata
- job status
- extracted result
- errors
- screenshot path

Persistent storage allows job recovery and observability.

---

## Why Playwright
Playwright was selected because:

- assignment requirement
- modern browser automation
- reliable headless browser control
- async Python API

It performs real browser actions instead of simulated HTTP scraping.

---

## Why WebSockets
Polling would create unnecessary repeated requests.

WebSockets allow:

- real-time event streaming
- immediate frontend updates
- lower latency

This matches the assignment requirement for live observability.

---

## Concurrency Handling
Concurrency is controlled using:

```python
asyncio.Semaphore(2)