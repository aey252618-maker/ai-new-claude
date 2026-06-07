# /dev [feature]

Scaffold a new feature for ai-new-claude.

## What this does
1. Creates the necessary files (page, component, API route)
2. Wires up Supabase if DB changes needed
3. Adds TypeScript types

## Usage
```
/dev chat           → full chat feature
/dev auth           → login/signup/callback
/dev dashboard      → main dashboard page
/dev [feature-name] → custom feature
```

Use the `nextjs-dev` agent for file scaffolding and `supabase-dev` agent for any schema changes needed.
