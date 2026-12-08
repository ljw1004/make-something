# Opening tutorial refinements

The [UX specification](../../docs/ux.md#contextual-tutorials) owns the adopted behavior. The following implementation plan was reviewed before development.

1. Anchor opening-drag text and its accessible description to the real source. Share badge and edge placement with the encyclopedia cue, using the whole text card for an unillustrated opening source. Keep the path, animated hand, drop outline and other lessons tied to their existing destinations.
2. Reuse one CSS lift-and-settle animation for the idle exploration tooltip and the carousel action. Use a few pixels of vertical travel followed by roughly three seconds of rest. Apply the animation independently of geometry transforms, gate on motion preference, and limit the recurring outline pulse to actual partners. Keep pickup and drop feedback intact.
3. Remove the Goals-button completion of the remaining-goals cue. Keep the existing earned-goal transition, persisted chapter lesson and dialog layering. Make its initial outline pulse once and prevent replay on returning from Goals.
4. Track actual first entry across stories with a catalogue-scoped marker independent from a cover's Start/Continue wording. Record only on successful, committed player entry (including direct cover Start). Honor older saved play and the existing catalogue reset. Reuse existing refresh and navigation hooks, allow blocked storage to degrade gracefully, and count the carousel tutorial when shown. Apply the cue only to the settled cover. A canceled preview, failed request, or selecting a different cover must not retire it.
5. Adjust focused geometry, reminder lifecycle, animation and carousel-entry tests. Build the tracked web/native outputs and check the changed flows. Obtain an independent implementation review against docs/ux.md and resolve findings before finishing.

The independent plan review identified failed loads, legacy saves before the first combination, and reset counts as verification cases. The independent implementation review approved the result after checks of session-only storage and the live debug count. The production build, 29 Chromium tests and 10 unit tests passed.
