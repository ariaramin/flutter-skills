# Patterns of Enterprise Application Architecture

Start from the business invariant, write contention and transaction boundary.
Use the smallest pattern that keeps those three understandable.

## Business logic

| Pressure | Suitable decision | Simpler choice when absent |
| --- | --- | --- |
| One linear operation | Transaction Script with an explicit success boundary | A direct function |
| Many operations on a uniform table | Table Module with shared row rules | A focused query |
| Interacting rules across objects | Domain Model enforcing invariants | A calculation on immutable values |
| Several entry points coordinate the same workflow | Service Layer exposing that operation | Keep orchestration in the existing handler |

## Persistence

- Use a gateway when SQL or a remote protocol leaks into callers. Keep one parameterized query
  when there is no repeated boundary.
- Active Record suits simple row-oriented behavior. Prefer Data Mapper when persistence
  structure changes independently from domain objects. Avoid mapping identical representations
  without a reason.
- A Repository helps when callers need domain-oriented queries across persistence details. Use
  an existing access API for a simple lookup.
- Use an Identity Map only when multiple instances of the same entity would diverge within one
  unit of work. Scope by transaction and account. A request-local variable often suffices.
- Use Unit of Work for coordinated writes and change tracking. Prefer a native database
  transaction when it already provides the required atomicity.
- Choose eager fetching for known bounded relationships. Batch when lazy traversal causes N+1
  calls. Limit every user-controlled collection query.

## Distribution and concurrency

Use optimistic versions for infrequent conflicts and expose a retry or merge path.
Use a narrow lock only for contention that requires serialization. Keep network waits outside
database locks.
For remote operations batch useful data into a stable contract. Avoid distributing an in-process
object graph.
Test rollback, a conflicting update and tenant isolation when these boundaries change.
