---
name: flutter-squadron-concurrency-engineering
description: Implement or debug Squadron workers and pools in Dart or Flutter. Use for generated worker services, concurrency settings, message serialization, cooperative cancellation and web worker delivery.
---

# Squadron workers

## Confirm the job fits

Identify measured CPU work or a repeated worker service requirement.
Keep ordinary async waits on their existing path. Compare worker startup, serialization and
queue costs to useful work.
Check the resolved Squadron, generator and SDK versions before copying annotations or generated
initialization code.

## Set up the boundary

- Keep service methods coarse. Send serializable input and return bounded values or batches.
  Avoid UI objects, open native handles and closures capturing large graphs. Preserve a
  meaningful error and stack at the caller.
- Regenerate through the existing project command after a service signature change. Verify
  generated worker entry points. For registration issues see [worker
  lifecycle](references/01-foundations-workers-lifecycle.md).
- Use a single worker for state requiring affinity. Pool members have separate memory. Avoid
  assuming the next call reaches the same instance.
- Bound `maxWorkers` and queued bytes. Start CPU-bound jobs with `maxParallel` of one per
  worker. Increase only after measuring responsiveness, memory and throughput. For pool settings
  or marshaling see [pool protocols](references/02-pools-state-serialization-cancellation.md).
- For web verify script compilation, base path, MIME type, CSP and startup in the deployed
  build. See [web deployment](references/03-flutter-web-workloads-performance.md) if native
  succeeds but the browser fails.

## Stop safely

Propagate cancellation to running work and yield often enough for messages to be handled. Reject
late results after navigation or replacement.
Stop accepting work, settle queued futures, then call `stop()` on the owned worker or pool.
Avoid stopping shared workers from an individual view.

Test startup failure, serialization errors, queue saturation, cancellation and shutdown with a
job pending.
