# Release It!

Use for changes that can exhaust resources, amplify an outage or leave a production operation
partially complete.

## Contain dependency failure

- Set connection and operation deadlines within the caller's total budget. Cancel underlying
  work where possible. Timing out a wait alone can leave the dependency busy.
- Retry transient, safe operations at one layer. Bound attempts and elapsed time, apply backoff
  with jitter and respect server throttling. Resolve ambiguous writes through idempotency or
  status checks before replay.
- Introduce a circuit breaker when sustained dependency failure would repeatedly consume scarce
  capacity. Define recovery probes and fallback. A short timeout can be enough for an occasional
  call.
- Separate pools or queues when one dependency could starve unrelated work. Bound concurrency,
  payload size and queue age. Reject or shed optional work before saturation.
- Allow fallback only when the result remains safe. Never replace unknown authorization with
  access or present stale financial state as confirmed.

## Survive interruption

- Keep durable intent separate from process memory. Make workers restartable and handle
  duplicate delivery. Set retry limits and a recovery path for permanently failing items.
- Release connections, streams, locks and permits on errors and cancellation. On shutdown stop
  new intake before draining existing work.
- Keep caches bounded. Prevent a shared expiry from triggering a burst of equivalent requests.
  Reconcile pending changes after reconnection.
- Deploy compatible schema and API changes in stages. Check old and new clients during rollout.
  Plan recovery when reverting the binary cannot restore the data.

## Verify operations

Exercise the relevant failure under controlled conditions. Check user-visible recovery, resource
usage and whether retries amplify the incident.
Use latency tails, errors, saturation and dependency health to define rollout signals. Keep
diagnostics actionable and private. State what would pause rollout and how to recover.
