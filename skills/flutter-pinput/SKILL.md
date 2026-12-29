---
name: flutter-pinput
description: Build or fix a Flutter PIN or OTP field with Pinput. Covers focus, paste, one-time-code autofill, validation, SMS retrieval and safe submission of a completed code.
metadata:
  category: flutter-packages
  version: 6.0.2
  tags:
  - flutter
  - dart
  - pinput
  - otp
  - pin-code
  - sms-autofill
  - authentication
---

# Pinput

## Choose the input contract

- Match server length and alphabet. Store a string so leading zeros survive. A numeric keyboard
  is only a hint. Apply a formatter appropriate to the accepted characters, including any
  required localized digit normalization before ASCII filtering.
- Distinguish a reusable secret PIN from a one-time challenge. Mask secrets, disable
  inappropriate autofill and suggestions, and avoid revealing pasted values. Never persist or
  log codes, SMS bodies or controller contents.
- Use one `Pinput` field. Leave controller and focus ownership internal unless you need to
  clear, prefill or move focus. Create external `TextEditingController` and `FocusNode` once,
  detach listeners on replacement and dispose only owned objects.
- Check the resolved package, especially across major versions. Configure autofill explicitly
  for an OTP. For example, with a six-digit ASCII challenge and a guarded submission handler:

```dart
Pinput(
  length: 6,
  keyboardType: TextInputType.number,
  inputFormatters: [FilteringTextInputFormatter.digitsOnly],
  autofillHints: const [AutofillHints.oneTimeCode],
  onCompleted: submitCode,
)
```

## Prevent duplicate or stale verification

1. Treat `onChanged` as an edit. Clear stale server errors and invalidate responses for a
   previous value. Avoid writing back to the controller from its listener.
2. Use `validator` for synchronous checks. Completion means the length was reached, including by
   paste, autofill or controller updates. It does not establish validity.
3. Pick auto-submit or explicit confirmation. If keyboard submit and a button coexist, funnel
   both through the same validation and in-flight guard. Capture challenge ID and value before
   awaiting.
4. Only the current challenge and attempt can update a mounted screen. Release busy state on
   failure, distinguish invalid, expired and offline responses, and allow retry even when the
   text hasn't changed.
5. On resend, invalidate the old request and listener, reset the field and honor server
   cooldowns. Enforce expiry, attempt limits and single use on the server.

## Autofill and presentation

- On iOS, test the system suggestion on a physical device. On Android use the installed
  version's `SmsRetriever` interface only when automatic retrieval is requested. Retriever app
  hashes depend on signing identity. User Consent requires user approval.
- Give a retriever one owner. Check who calls `dispose` in the installed Pinput source. Cancel
  native listeners and stop repeated listening on teardown or timeout. Keep manual entry for
  denial, unsupported devices and delayed delivery. Avoid broad SMS or clipboard access.
- Derive focused, submitted, disabled and error `PinTheme` variants from the existing theme.
  Reserve room for localized error text. Use `forceErrorState` where supported for server
  failures and announce them without reading the secret aloud.
- Fit cells using available width and gaps. Test large text, keyboard insets, hardware focus and
  RTL. Preserve the intended code order independently of the surrounding paragraph direction.

## Version checks

The bundled research used Pinput 6.0.2. In 7.0.0 the widget disposes its registered SMS retriever.
Do not share that retriever between independent fields. Recreate the listener for a new
challenge when required and reject a late code for the old challenge. Configure
`AutofillHints.oneTimeCode` for the standard OTP constructor explicitly if switching
constructors, since defaults can differ.

## Verify

Exercise a leading zero, partial paste, complete paste, deletion and correction.
Submit twice while pending, resend mid-request and navigate away before completion.
Confirm one request per attempt and no success from an obsolete response.
