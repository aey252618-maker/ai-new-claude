# Task Board — AI New Claude

> อัปเดตล่าสุด: 2026-06-07

## 🔴 In Progress

- [ ] สร้าง Supabase schema (conversations + messages tables)
- [ ] สร้าง RLS policies สำหรับทุก table

## 🟡 Todo — Phase 1: Foundation

### Infrastructure
- [x] สร้าง Next.js project (TypeScript + Tailwind + App Router)
- [x] สร้าง Supabase project (swdjqojbpmgnxwgwveig)
- [x] ตั้งค่า .env.local
- [x] Push to GitHub — https://github.com/aey252618-maker/ai-new-claude
- [ ] Connect Vercel

### Auth
- [ ] ติดตั้ง Supabase Auth UI หรือ custom auth
- [ ] สร้างหน้า login / signup
- [ ] Auth middleware (protect routes)
- [ ] Auth callback route `/app/auth/callback/route.ts`

### Database
- [ ] Apply migration: conversations table
- [ ] Apply migration: messages table
- [ ] Enable RLS + policies
- [ ] Generate TypeScript types

### Core App
- [ ] สร้าง Supabase client (browser + server)
- [ ] สร้าง Anthropic client
- [ ] สร้าง `/api/chat` route (streaming)
- [ ] สร้าง Chat UI component

## 🟢 Todo — Phase 2: Features

- [ ] Conversation list sidebar
- [ ] Create / delete conversations
- [ ] Message history per conversation
- [ ] Streaming response display
- [ ] Model selector (Haiku / Sonnet / Opus)
- [ ] Token usage counter

## 🔵 Todo — Phase 3: Polish

- [ ] Loading skeletons
- [ ] Error boundaries
- [ ] Export conversation (Markdown)
- [ ] Mobile responsive
- [ ] SEO + metadata
- [ ] Rate limiting on API routes

## ✅ Done

- [x] Next.js scaffold (2026-06-07)
- [x] Supabase project created — Singapore region (2026-06-07)
- [x] .claude/ workspace setup (2026-06-07)
- [x] CLAUDE.md, project.md, task.md (2026-06-07)
- [x] Install packages: @supabase/supabase-js, @supabase/ssr, @anthropic-ai/sdk (2026-06-07)

## 🐛 Known Issues

_ยังไม่มี_

## 📝 Notes

- Supabase project ID: `swdjqojbpmgnxwgwveig`
- ใช้ `claude-sonnet-4-6` เป็น default model
- Vercel จะ auto-deploy เมื่อ push to main branch
