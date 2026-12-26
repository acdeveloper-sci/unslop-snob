## Stack Module: Mobile Apps (Flutter / React Native / Expo / PWA Mobile)

### Protected Attributes & Contracts
- Preserve navigation route names, deep-link schemes, screen params, and test identifiers (`Key`, `testID`, `accessibilityLabel`).
- Do **not** alter form controllers, keyboard types (`email`, `numeric`, `phone`), or input validation logic.
- Preserve safe-area wrappers and platform permission prompts.

### Touch & Readability Checks
- Minimum interactive touch target size: `44x44pt` (iOS) / `48x48dp` (Android).
- Avoid clipping text when system font scaling increases; allow wrapping on primary labels and buttons.
- Ensure primary actions stay reachable within comfortable thumb zones and clear of software keyboards.

### Visual Polish Constraints
- Keep spacing consistent with an `4pt`/`8pt` grid.
- Respect platform conventions for back navigation, bottom sheets, and status bar contrast.
- Avoid heavy shadows or overly dense cards on small viewports.
