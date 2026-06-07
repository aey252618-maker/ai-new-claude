# /review

Code review for ai-new-claude — focused on security, performance, and Next.js best practices.

## What to check

### Security
- [ ] No API keys or secrets in client-side code
- [ ] All API routes validate input and check auth
- [ ] RLS enabled on all Supabase tables
- [ ] No SQL injection via raw queries
- [ ] `NEXT_PUBLIC_` prefix only on truly public env vars

### Next.js / Performance
- [ ] Server Components used by default (no unnecessary `"use client"`)
- [ ] Images use `next/image`
- [ ] Dynamic imports for heavy components
- [ ] No N+1 queries — batch Supabase reads
- [ ] Streaming responses don't leak on error

### TypeScript
- [ ] No `any` types
- [ ] `src/types/database.ts` matches current Supabase schema
- [ ] API response types are defined

### Conventions (per CLAUDE.md)
- [ ] Components are PascalCase, one per file
- [ ] API routes at `src/app/api/[name]/route.ts`
- [ ] Supabase mutations go through API routes only
- [ ] Auth uses `@supabase/ssr` server client

Use the `nextjs-dev` agent for code fixes and `supabase-dev` agent for RLS issues.
