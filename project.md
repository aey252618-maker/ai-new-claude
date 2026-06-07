# AI New Claude — Project Overview

## Vision
แพลตฟอร์ม AI chat ที่ขับเคลื่อนด้วย Claude API พัฒนาด้วย Next.js และ Supabase
เน้น real-time streaming, multi-conversation management, และ tool use

## Goals
- [ ] Chat interface ที่ streaming ด้วย Claude API
- [ ] Authentication ด้วย Supabase Auth
- [ ] บันทึก conversation history ใน Supabase
- [ ] Dashboard จัดการ conversations
- [ ] Deploy บน Vercel พร้อม production-ready

## Tech Stack
- **Frontend:** Next.js 15, TypeScript, Tailwind CSS
- **Backend:** Next.js API Routes (serverless)
- **Database:** Supabase (PostgreSQL + Auth + Realtime)
- **AI:** Anthropic Claude API (claude-sonnet-4-6)
- **Deploy:** Vercel (auto-deploy from GitHub)

## Infrastructure
| Service | Status | Details |
|---------|--------|---------|
| Supabase | ✅ Active | swdjqojbpmgnxwgwveig, Singapore |
| GitHub | ✅ Live | https://github.com/aey252618-maker/ai-new-claude |
| Vercel | ⏳ Pending | Import from GitHub → vercel.com/new |
| Domain | ⏳ TBD | Via Vercel |

## Architecture

```
User → Vercel (Next.js)
         ├── App Router (RSC)
         ├── API Routes → Claude API
         └── Supabase Client
                ├── Auth
                ├── Database (conversations, messages)
                └── Realtime (live updates)
```

## Database Schema (planned)

```sql
-- Users managed by Supabase Auth

-- Conversations
conversations (
  id uuid PK,
  user_id uuid FK → auth.users,
  title text,
  model text,
  created_at timestamptz,
  updated_at timestamptz
)

-- Messages
messages (
  id uuid PK,
  conversation_id uuid FK → conversations,
  role text,  -- 'user' | 'assistant'
  content text,
  tokens_used int,
  created_at timestamptz
)
```

## Milestones

### Phase 1 — Foundation (Week 1)
- [x] Next.js project scaffold
- [x] Supabase project created
- [ ] Supabase schema + RLS
- [ ] Auth flow (login/signup)
- [ ] Basic chat UI

### Phase 2 — Core Features (Week 2)
- [ ] Claude API streaming chat
- [ ] Conversation history
- [ ] Dashboard UI
- [ ] GitHub push + Vercel deploy

### Phase 3 — Polish (Week 3)
- [ ] Model selector (Haiku / Sonnet / Opus)
- [ ] Token usage display
- [ ] Export conversation
- [ ] Error handling + loading states

## Team
- Developer: aey252618 (aey.252618@gmail.com)
- AI Partner: Claude Code (claude-sonnet-4-6)
