---
name: persian-number-utility
description: Format Persian digits, grouped amounts and number words or validate Iranian identifiers with persian_number_utility in Dart. Use for mixed Persian, Arabic-Indic and ASCII numeric input.
metadata:
  category: flutter-packages
  version: 1.1.6
  tags:
  - flutter
  - dart
  - persian
  - farsi
  - localization
  - formatting
  - validation
  - jalali
  - iranian-utilities
---

# Persian numeric input and display

Keep three operations separate. Normalize input, validate the complete value, then format for
display.
Use existing locale formatters for general internationalization. Check the resolved package's
extensions before adding helpers.

## Digits and grouping

```dart
import 'package:persian_number_utility/persian_number_utility.dart';

final ascii = '۰١2۳'.toEnglishDigit(); // '0123'
final display = '1234567'.seRagham(separator: '٬').toPersianDigit();
```

- In 1.1.6 `toEnglishDigit()` maps Persian and Arabic-Indic digits. For mixed input normalize to
  ASCII before `toPersianDigit()`. Separators, signs, spaces and directional marks need their
  own policy.
- For an identifier keep a string, including leading zeros. Validate length and allowed
  characters on the complete normalized input. `extractNumber()` can turn malformed input into
  an apparently valid value. Use it only for intentional extraction.
- Apply `seRagham` to a validated integer part and `charRagham` to four-digit groups. Define how
  to handle decimal marks, negative amounts, precision and currency before parsing. Reject
  ambiguous grouping.
- Preserve canonical data for equality, API payloads and calculations. Store currency in agreed
  units with explicit rounding. `beToman()` and `beRial()` can throw for invalid input. Check
  nonmultiples of ten and large amounts before using these convenience conversions.

## Package boundaries

- Guard `isValidIranianNationalCode()` with ten ASCII digits. Validate shape before calling bank
  card, Sheba, postal or mobile helpers. Handle parse failures. A checksum cannot confirm
  identity, account ownership or service availability. Mask sensitive examples and logs.
- `toWord()` and `toNumber()` have a finite vocabulary and numeric range. Check zero, negatives,
  decimals and unsupported phrases. Avoid round-tripping financial data through prose.
- For Jalali display use `toPersianDate` on a validated date in the intended time zone. Avoid
  the deprecated misspelling and check invalid dates independently of any placeholder string.

## Forms and verification

Normalize before ASCII-only filtering. Preserve composing regions and selection when rewriting
text.
Prefer display formatting on blur when grouping would move the caret. Keep numeric runs in their
intended order inside RTL labels and preserve copy/paste behavior.

Test mixed scripts, leading zeros, invalid characters, empty input, local decimal and grouping
marks, and the exact expected Persian output. Verify a mid-string edit in RTL.
