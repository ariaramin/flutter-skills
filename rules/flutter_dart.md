# Dart conventions

## Names and APIs

- Follow Effective Dart and neighboring code. Use UpperCamelCase for types and extensions,
  lowerCamelCase for members and lower_case_with_underscores for files and libraries.
- Name units, scope and ownership where ambiguity matters. Prefer positive predicates and
  established domain vocabulary. Keep private declarations library-private.
- Give public contracts explicit types. Document non-obvious defaults, errors, ownership and
  compatibility. Use named parameters for independent options and required parameters for
  required inputs.
- Keep imports consistent with the package's lints. Avoid cross-package imports of
  implementation files. Preserve public exports during internal moves.

## Values and control flow

- Prefer final bindings and const values when natural. Use inference for clear local types. At
  untrusted boundaries narrow Object? with checks instead of spreading dynamic casts.
- Model absence explicitly. Use a null assertion or late initialization only with a verifiable
  lifetime guarantee. Avoid swallowing parse errors with invented defaults.
- Use records for small related results. Introduce a type when validation, identity or behavior
  belongs with the value.
- Prefer exhaustive switches for closed alternatives. Use patterns when they make the shape and
  failure path clear. Keep guards simple and preserve evaluation order.
- Keep equality and hashCode consistent. Protect collection contents when callers must not
  mutate a snapshot. Avoid mutable map keys.

## Asynchronous APIs

- Return a Future for work callers must await, including `Future<void>` for completion without a
  value. Use async void only where the callback contract requires it and handle errors.
- Await dependent operations in order. Parallelize independent work only when bounded and safe.
  Give deliberate background work error handling and a lifecycle owner.
- Catch only errors the boundary can handle or translate. Use rethrow to preserve the original
  stack. Release resources in finally.
- Distinguish single-subscription and broadcast streams. Specify who starts, pauses and cancels
  production.

Check analyzer diagnostics against the supported SDK. Exercise nullable, malformed or failed
inputs when changing a public contract.
