# Browser Automation Job Runner

Kustodian.Life engineering assignment submission.

A full-stack browser automation system where users submit a URL and automation goal, the backend executes a Playwright headless browser workflow, and the frontend observes execution in real time via WebSockets.

## Tech Stack

### Backend
- FastAPI
- PostgreSQL
- SQLAlchemy
- Playwright
- WebSockets
- Docker

### Frontend
- Next.js
- React
- TypeScript
- Tailwind CSS

---

## Features

- Submit browser automation jobs
- Real-time WebSocket event streaming
- Headless browser automation with Playwright
- PostgreSQL job persistence
- Screenshot capture
- Structured data extraction
- Failure handling
- Concurrency control (max 2 jobs)

---

## Project Structure

```text
kustodian-assignment/
  backend/
  frontend/
  docs/
    reasoning.md
    schema.sql
  docker-compose.yml
  README.md