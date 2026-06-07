# /db <action>

Manage Supabase database for ai-new-claude.

**Project ID:** swdjqojbpmgnxwgwveig

## Actions

### /db migrate
Apply pending SQL migrations via Supabase MCP (`apply_migration` tool).
Show the SQL before applying and confirm.

### /db types
Generate TypeScript types from current schema.
Update `src/types/database.ts` to match.

### /db rls
Review all tables and verify RLS is enabled with correct policies.
Use `execute_sql` to check: `SELECT tablename, rowsecurity FROM pg_tables WHERE schemaname = 'public'`

### /db status
Show all tables, row counts, and recent migrations.

Always use the `supabase-dev` agent and Supabase MCP tools. Never suggest direct psql connections.
