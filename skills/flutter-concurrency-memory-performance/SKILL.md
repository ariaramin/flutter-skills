---
name: flutter-concurrency-memory-performance
description: Investigate Dart CPU work, isolate transfers, allocation churn and backpressure in Flutter. Use when parsing, processing or concurrency blocks the main isolate or raises peak memory.
---

# CPU, concurrency and memory pressure

## Choose the execution model

- Measure synchronous time, queue wait, transfer and peak live bytes separately. `async` runs
  synchronously until suspension. Moving a computation into a future can still block the UI
  isolate.
- Keep ordinary network, file and plugin waits asynchronous. Bound fan-out by resource capacity
  and preserve result ordering where required. `Future.wait` alone supplies no concurrency limit
  or cancellation.
- For occasional CPU-heavy work on native targets compare `Isolate.run` or `compute` against a
  smaller algorithm or chunked processing. Include startup and transfer cost. On web Flutter's
  `compute` runs on the current event loop.
- Reuse a worker only when repeated work amortizes startup. For persistent workers see [isolate
  protocols](references/01-concurrency-isolates.md). Avoid capturing a widget or service graph
  in the closure. Send minimal values and consider `TransferableTypedData` for large byte
  buffers with explicit ownership.
- Check plugin support and platform messenger setup before background calls. Keep UI and
  unsupported native handles on their owning isolate. For channel constraints see [platform
  boundaries](references/04-platform-networking.md).

## Bound resource lifetime

Limit queued work and bytes as well as active tasks. Coalesce or drop obsolete reads, preserve
required writes and propagate failures with stack traces.
A timeout only stops waiting. Cancel the underlying operation where possible and ignore stale
responses. Close ports, subscriptions and workers after draining accepted work.

For transient memory spikes compare input, intermediate and output lifetimes. Stream or batch
before increasing heap or cache limits. For persistent retention see [ownership
diagnostics](references/02-memory-resources.md).

Compare throughput, input latency and peak allocation under the same workload. Include overload,
failure and exit with work pending.
