---
name: frontend-design
description: Design or implement responsive web pages, dashboards, forms and navigation. Use for visual hierarchy, interaction design, reusable components, accessible dialogs and layout regressions.
license: MIT
---

# Frontend design

Start with the route, the person using it and the decision they need to make. Inspect adjacent screens, route transitions, the component library, existing tokens and the real data contract. Respect the requested boundary between a visual proposal, frontend implementation and backend work.

## Build the complete interaction

1. Trace entry, primary task, cancellation, validation, completion and return. Identify related routes that share the same underlying layout. Fix a repeated cause in the shared component and inspect every affected variant.
2. Sketch the narrow view and the widest supported view using realistic content. Order the DOM by reading sequence. Use a deliberate type scale, line lengths, spacing and contrast. Reserve the strongest emphasis for the main action in each decision. Keep destructive choices distinguishable without color.
3. Group related fields by task. Put conditional details where the decision happens. Prefer inline editing for sustained work and a dialog for a short, interrupting decision. Use existing components and native semantics. Keep labels visible and associate help and errors with their fields.
4. Preserve route history, deep links, focus, scroll position and unsaved input across the intended transitions. Handle slow, empty, failed and stale responses. Prevent an older response from replacing a newer selection.

## Verify

Exercise the flow using keyboard, touch and pointer. Check narrow layouts, long translations, large text, 200% zoom, reduced motion and the product's supported themes. Look for hidden actions under sticky elements, clipped errors, accidental page scroll and unexpected full reloads.

For a [modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/), verify the initial closed state, explicit trigger, accessible name, useful initial focus, contained tab order, Escape, visible dismissal and a logical focus destination after closing. Background controls must be inactive while the modal is open.

## Deliver

Return the implemented interaction or requested design, affected routes, before and after views at matched sizes, and results by input method. Mark simulated responses and untested browsers. Never present a mock success as a saved change.
