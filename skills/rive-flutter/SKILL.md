---
name: rive-flutter
description: Embed or debug interactive Rive .riv animations in Flutter. Use for artboards, state machines, view model data binding, native renderer initialization, shared textures and resource ownership.
---

# Rive in Flutter

## Match the runtime

- Check the resolved `rive` and `rive_native` versions. Legacy `RiveAnimation` and
  `StateMachineController` examples use a different API from the 0.14 widget and file model.
  Migrate one asset path at a time.
- Check the asset declaration, external resources and exported artboard, machine and model
  names. Confirm runtime feature support for the editor export. A missing default state machine
  or binding is a recoverable load failure.
- For explicit native startup initialize Flutter bindings and await `RiveNative.init()` before
  the first dependent load. Check native library packaging on release targets and WASM delivery
  on web when initialization fails.
- Choose `Factory.rive` for Rive rendering features or `Factory.flutter` where supported and
  appropriate. Verify effects, clipping and text on the target renderer. Keep the same factory
  for related files and resources.

## Choose one owner

- For widget-scoped loading, create `FileLoader.fromAsset` once in State and pass it to
  `RiveWidgetBuilder`. Handle loading, failed and loaded states with stable bounds and a
  meaningful fallback.
- In 0.14.11 the builder disposes its controller and bound view model. The loader owner disposes
  the loader after its consumers leave. The loader releases even a provided file, so avoid
  giving it an independently shared file.
- For manual control, await `File.asset` with the chosen `riveFactory`, create a
  `RiveWidgetController` and render `RiveWidget`. Alias the import if `dart:io` also defines
  File. Share parsed files only with explicit lifetime management. Keep mutable playback per
  independent view.
- Replace resources on source changes. Dispose stale results if a load completes after
  replacement or unmount. Remove listeners, release owned bindings, controllers and then files.
  The controller releases its artboard and state machine. Avoid double disposal.

## Fit and shared surfaces

Use Rive's `Fit` for the widget. Choose `Fit.layout` with a responsive artboard and verify
`layoutScaleFactor` at the smallest viewport. For other artboards compare contain and cover
against the required safe area. On the Rive renderer, descendants opt into a `RivePanel`
with `useSharedTexture: true`. Check draw order when Flutter content must appear between them.

## Bind events and layout

- Prefer exported data bindings when available. `controller.dataBind(DataBind.auto())` requires
  a default exported instance. For named models check property paths and types. Treat absent
  inputs as export mismatches.
- For older machines distinguish boolean state, numeric values and one-shot triggers. Apply
  initial values once after load and send changes outside build. Avoid feedback loops between
  model notifications and UI updates.
- Keep business state independent of animation completion. Offer accessible controls and a
  static equivalent for reduced motion. Test hit areas after fit, alignment or layout changes.
- Pause invisible work. For multiple simultaneous Rive surfaces measure texture cost before
  considering `RivePanel` with shared textures. Check compositing and pointer routing after
  batching.

Verify load failure, interaction, repeated mount and teardown, and a source change mid-load. For
suspected leaks compare native memory over repeated cycles.
