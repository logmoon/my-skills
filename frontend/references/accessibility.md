# Accessibility checklist

Accessibility is part of the quality floor, not a later audit. Check these
while building. Fixing them after layout is usually more expensive.

## Semantics
- Use a real `button` for actions and a real link for navigation.
- Do not put a click handler on a `div` or `span`.
- Use headings in order. Do not skip a level to get a size.
- Use lists for lists, tables for tabular data, and fieldsets for related
  controls.
- Use landmarks: header, nav, main, aside, footer. One main per page.
- Prefer native elements before ARIA. ARIA that lies is worse than no ARIA.

## Keyboard
- Every interactive element is reachable by Tab.
- The focus order follows the visual order.
- Focus is always visible. Never remove the outline without a replacement.
- Use `:focus-visible` so pointer users do not see a ring on every click.
- Modals trap focus intentionally and return it to the trigger on close.
- Escape closes a modal, menu, or overlay unless there is unsaved work.
- Menus, tabs, and custom widgets support the expected arrow and activation
  keys.
- Nothing important is hover-only.
- Skip links are provided for long navigation.

## Names and labels
- Every input has a visible label. Placeholders are hints, not labels.
- Icon-only buttons need an accessible name.
- Images need alt text. Decorative images use an empty alt.
- Decorative icons are hidden from assistive technology.
- Buttons and links describe their destination or action, not "click here."
- Error messages are associated with the field they belong to.

## Contrast
- Body text is readable against every surface it appears on.
- Large text and UI boundaries meet the applicable threshold.
- Disabled states are still identifiable, but do not need body-text contrast.
- Do not convey information by color alone.
- Check hover, focus, active, and dark mode separately.
- Check images and charts, not just text.

## Forms
- Every field has a label, and the label is tied to the control.
- Required fields are marked in text, not only with color or an asterisk.
- Validation messages say what is wrong and how to fix it.
- Errors appear next to the field and are announced.
- The form keeps the person's input after a failure.
- Autocomplete is set for common fields.
- Group related fields with a fieldset and legend.
- Do not disable submit without explaining why.

## Async and dynamic content
- Status messages use a polite live region.
- Urgent errors use an assertive live region, sparingly.
- Loading states are announced, not just visual.
- A long operation offers a way to cancel or leave.
- A success message says what changed.
- Focus moves to new content only when that is what the person expects.

## Motion and media
- Respect `prefers-reduced-motion`.
- No flashing or strobing content.
- Auto-playing media can be paused, stopped, or muted.
- No motion that blocks reading or interaction.
- Video with speech has captions. Audio has a transcript when it carries
  meaning.

## Zoom, reflow, and touch
- Content works at 200% zoom.
- No horizontal scrolling at a narrow width, except for intentional data
  tables or code.
- Touch targets are large enough for a thumb, with enough spacing to avoid
  accidental taps.
- Text can be resized without clipping or overlapping.
- Safe areas are respected on phones.

## Dark mode and themes
- Check every semantic color role in every theme.
- Do not invert images or charts blindly.
- Shadows, borders, and focus rings are visible in both themes.
- The theme switch is reachable and its state is clear.

## Verification
- Tab through the page without a mouse.
- Check focus after opening and closing overlays.
- Run an automated accessibility scanner if the project has one. Treat it as
  a hint, not a pass.
- Check the page at 200% zoom and at a narrow width.
- Read the page with a screen reader if one is available.
- Check the empty, error, and loading states, not just the default.
