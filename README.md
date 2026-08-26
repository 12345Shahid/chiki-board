# Chiki-Board (Real-Time Kanban Platform)

Chiki-Board is a highly interactive, real-time Kanban board application. Engineered with a robust Django REST and Django Channels backend paired with a dynamic React frontend, it provides seamless task management that synchronizes instantly across multiple clients.

## 🎯 Purpose
To showcase advanced asynchronous backend capabilities—specifically using WebSockets via Django Channels—alongside a complex 3-tier hierarchical relational database model (Board → Column → Task) and strict JWT-based user authentication.

## 📸 Architecture & Workflow

```mermaid
sequenceDiagram
    participant UI as "React Frontend (App.jsx)"
    participant REST as "DRF Endpoints (ChikiMaathList)"
    participant WS as "Django Channels (ChikiConsumer)"
    participant Group as "Board Room Group (chiki_maath_id)"
    
    UI->>REST: "POST Login Credentials"
    REST-->>UI: "Return JWT Token"
    UI->>REST: "GET Boards (Auth Bearer)"
    REST-->>UI: "Return Board List"
    
    Note over UI, WS: "User opens a specific Board"
    UI->>WS: "WebSocket Connect (ws://../maath_id)"
    WS->>Group: "group_add(channel_name)"
    
    Note over UI, WS: "User updates a Task"
    UI->>WS: "send(JSON { 'updated_task': ... })"
    WS->>Group: "group_send(chiki_message)"
    Group-->>WS: "Receive broadcast"
    WS-->>UI: "Broadcast updated state to all clients"
```

## ✨ Features

- **Real-Time WebSocket Sync**: Utilizes Django Channels' `AsyncWebsocketConsumer` to create isolated channel groups for each board. When a user updates a task, the payload is broadcast to the group, ensuring all connected clients instantly reflect the changes.
- **Hierarchical Kanban Database**: Implements a strict 3-tier schema: Workspace/Board (`MaathMara`), Column/Pillar (`Thambee`), and Task (`KaamKaaj`). Each layer maintains data integrity via `ForeignKey` cascading constraints.
- **Ordered Execution Logic**: Models implement native Django Meta `ordering` based on `koto_numbure` (position), which guarantees that lists and tasks are reliably sorted on every fetch.
- **Secure Token Architecture**: Complete implementation of JWT authentication, securing both REST endpoints via DRF `IsAuthenticated` and dynamically scoping database queries to the current user's ownership.

> [!NOTE]
> *Code Style Note: You may occasionally notice unconventional or non-English variable naming conventions (e.g., `MaathMara` for Board, `Thambee` for Column, `KaamKaaj` for Task) throughout my repositories. This is an intentional stylistic experiment—a personal signature that adds a layer of character to the underlying robust logic.*

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js 18+
- Redis (for Channel Layer backing in production)

### Backend Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/12345Shahid/chiki-board.git
   cd chiki-board/backend
   ```
2. **Install Dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install django djangorestframework channels channels_redis djangorestframework-simplejwt
   ```
3. **Run Migrations & Server**:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

### Frontend Setup
1. **Navigate to the frontend**:
   ```bash
   cd ../frontend
   ```
2. **Install & Run**:
   ```bash
   npm install
   npm run dev
   ```

## 📜 License
MIT License
