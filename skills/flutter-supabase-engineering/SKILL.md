---
name: flutter-supabase-engineering
description: Integrate Supabase in Flutter. Use for Auth session changes, PostgREST queries, Row Level Security, Storage policies, Realtime subscriptions and safe client versus server responsibilities.
---

# Supabase client boundaries

## Establish authority

- Check the existing initialized client, project environment, schema migrations, grants and
  policies. Use a publishable or legacy anon key on the client. Keep service-role credentials,
  secret keys and signing material server-side.
- Use direct PostgREST for ordinary scoped CRUD. Require RLS and minimum grants for every
  exposed relation. Check both row visibility and permitted new values, including ownership
  changes. A client filter provides no authorization.
- Use an atomic database operation for multi-step invariants. Restrict function execution and
  review search paths and privilege escalation for definer functions. Verify identity and
  authorize each privileged server action.
- Use a private bucket for sensitive files. Apply Storage policies to object paths, scope signed
  URLs and expire them promptly. For policy or RPC design see [database and storage
  controls](references/production-guide.md).
  Search only the relevant heading, such as `Multi-Tenant RLS` or `Storage RLS`.

## Keep state scoped

Handle restoration, refresh failure and sign-out. Validate auth callback destinations. Cancel
old subscriptions, invalidate in-flight reads and clear account data on change.
Use explicit columns, bounded pages and stable ordering. Avoid N+1 calls. Distinguish no visible
rows from a transport failure.
Treat Realtime as an update signal. Reconcile missed or duplicate events after reconnect and
release owned channels.

Test anonymous, owner and second-user access against an authorized isolated backend, including
writes and object access. Mocks can check UI transitions but cannot establish effective RLS.
Report untested policies explicitly.
