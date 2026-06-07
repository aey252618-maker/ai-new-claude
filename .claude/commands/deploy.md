# /deploy

Pre-deploy checklist for ai-new-claude → Vercel.

## Steps
1. Run `npm run build` — must pass
2. Run TypeScript check — `tsc --noEmit`
3. Verify all env vars are documented
4. Check RLS is enabled on all Supabase tables
5. Confirm auth redirect URLs are set in Supabase
6. Review any console warnings from build output

Use `deploy-checker` agent. Report pass/fail for each item.
If anything fails, fix it before pushing to main.
