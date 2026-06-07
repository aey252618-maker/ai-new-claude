# AI New Claude — Claude Code Workspace

> Next.js AI platform ที่ใช้ Claude API + Supabase เป็น backend
> พัฒนาด้วย App Router, TypeScript, Tailwind CSS

---

## 🏗️ Project Stack

| Layer | Technology |
|-------|-----------|
| Framework | Next.js 15 (App Router) |
| Language | TypeScript |
| Styling | Tailwind CSS |
| Database | Supabase (PostgreSQL) |
| AI | Claude API (Anthropic) |
| Deploy | Vercel |

---

## 📁 Project Structure

```
src/
├── app/                    # Next.js App Router pages
│   ├── api/               # API routes
│   │   ├── chat/          # Claude chat endpoint
│   │   └── auth/          # Auth callbacks
│   ├── (auth)/            # Auth pages (login, signup)
│   ├── dashboard/         # Main dashboard
│   └── layout.tsx         # Root layout
├── components/            # Shared UI components
├── lib/
│   ├── supabase/          # Supabase client (browser + server)
│   ├── anthropic.ts       # Anthropic client
│   └── utils.ts           # Utility functions
└── types/                 # TypeScript types
```

---

## 🤖 Sub-Agents (project-scoped)

| Agent | Role |
|-------|------|
| `nextjs-dev` | Next.js App Router, RSC, API routes |
| `supabase-dev` | Schema design, RLS policies, migrations |
| `claude-integrator` | Claude API streaming, tool use, prompts |
| `ui-builder` | Tailwind components, responsive design |
| `deploy-checker` | Vercel config, env vars, build issues |

---

## ⚡ Slash Commands

### `/dev [feature]`
เริ่มพัฒนา feature ใหม่ — scaffold components + API route + DB migration

### `/db <action>`
จัดการ Supabase — migration, RLS, types generation
```
/db migrate    → apply pending migrations
/db types      → generate TypeScript types from schema
/db rls        → review RLS policies
```

### `/deploy`
ตรวจสอบ pre-deploy checklist — env vars, build, types

### `/review`
Code review focused on security, performance, Next.js best practices

---

## 🔔 Hooks (อัตโนมัติ)

### ⚠️ Token Alert — `token-alert.py`
**Event:** `Stop` (หลังทุก response)
แจ้งเตือนเมื่อ context ≥ 60% 🟡 หรือ ≥ 85% 🔴 — log ที่ `.claude/hooks/token_usage.log`

### 📋 Session Logger — `session-logger.py`
**Event:** `PostToolUse` — บันทึก tool calls (ยกเว้น Read/Grep/Glob) ไว้ที่ `.claude/logs/session_YYYY-MM-DD.log`

### 🛡️ Pre-Bash Safety — `pre-bash-safety.py`
**Event:** `PreToolUse` (Bash/PowerShell) — บล็อก destructive commands:
`rm -rf`, `git push --force`, `DROP TABLE`, `supabase db reset`, etc.

---

## 🗄️ Supabase Config

- **Project:** ai-new-claude
- **Project ID:** swdjqojbpmgnxwgwveig
- **Region:** ap-southeast-1 (Singapore)
- **URL:** https://swdjqojbpmgnxwgwveig.supabase.co
- **Org:** aey252618-maker's Org

เรียกใช้ผ่าน Supabase MCP เสมอสำหรับ schema changes และ migrations

---

## 🔧 Dev Commands

```bash
npm run dev          # Start dev server
npm run build        # Production build
npm run type-check   # TypeScript check
npm run lint         # ESLint
```

---

## 📋 Conventions

- **Components:** PascalCase, one per file
- **API routes:** `src/app/api/[name]/route.ts`
- **Server components** by default — add `"use client"` only when needed
- **Supabase mutations** always go through API routes (never direct from client)
- **Env vars:** `NEXT_PUBLIC_` prefix only for truly public values

---

## 🔒 Security Rules

- Never expose `ANTHROPIC_API_KEY` to client — always call from API routes
- RLS must be enabled on all Supabase tables
- Validate all user input at API route level
- Use `@supabase/ssr` for server-side auth, never JWT manually

---

## 🔄 Workflow

1. `/dev <feature>` → scaffold
2. `npm run dev` → test locally
3. `/db migrate` → apply schema changes
4. `/review` → pre-commit check
5. `git push` → Vercel auto-deploys
