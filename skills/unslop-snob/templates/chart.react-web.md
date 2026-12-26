## Stack Module: Modern JS/TS Web (React / Next.js / Vite / Vue / Svelte)

### Protected Attributes & Contracts
- Preserve component props, event handlers (`onClick`, `onChange`, `onSubmit`), router links, and `data-testid` attributes.
- Do **not** alter API fetch URLs, query keys, form schema validation (`zod`, `yup`, etc.), or state hooks.
- Keep semantic elements (`<button type="button|submit">`, `<a>`, `<label htmlFor="...">`) instead of clickable `<div>` elements.

### Layout & Accessibility Checks
- Audit mobile (`375px`), tablet (`768px`), and desktop (`1280px+`) viewports for overflow and tap target sizes (`>= 44x44px`).
- Ensure modals, drawers, and dropdowns trap focus properly and close on `Escape`.
- Verify dark/light theme tokens maintain WCAG AA contrast in both modes if dual theming exists.

### Visual Polish Constraints
- Reuse existing design system tokens and Tailwind/CSS variables instead of hardcoding arbitrary colors or spacing.
- Keep animations subtle and respect `prefers-reduced-motion`.
