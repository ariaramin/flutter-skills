---
name: dart-args-production-cli
description: Build or maintain a Dart command-line interface with package:args. Use for flags, subcommands, positional arguments, help, validation, exit codes and compatibility of executable tools.
---

# Dart command-line arguments

## Define the invocation

- Check the executable entry point, existing invocations, CI scripts and resolved `args`
  version. Preserve flag names, aliases, defaults, output formats and exit semantics.
- Use `ArgParser` for a single command and `CommandRunner` with `Command` for genuinely separate
  operations. Flutter build defines and platform launch intents are different configuration
  channels.
- Choose `addFlag` for booleans, `addOption` for a single value and `addMultiOption` for
  repeats. Check negation, comma splitting and abbreviation collisions. Preserve positional
  `rest` and forwarding after `--`.
- Parse once. Convert `ArgResults` into typed values near the entry point. Use `wasParsed` to
  distinguish explicit input from defaults when merging config or environment values. For
  parsing edge cases see [parser behavior](references/parser-api.md).

## Validate before effects

Check required combinations, conflicts, bounds and allowed destinations. Resolve paths against
the intended base. Pass subprocess arguments separately without shell interpolation. Keep
secrets out of arguments, help and diagnostics.
Serve help and version without initializing services. Use generated usage for syntax errors and
distinguish usage failures from execution failures. Keep machine-readable stdout clean and put
diagnostics on stderr.
Await cleanup and set a meaningful process exit code. Avoid terminating before output flushes.

Exercise valid, missing, malformed, repeated and forwarded arguments. For subcommand help or
precedence tests see [command validation](references/commands-and-validation.md).
