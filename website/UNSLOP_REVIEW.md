# Unslop review

Checklist: Unslop references/signs.md by Damir Sokolovsky (CC BY 4.0, commit 620163e). Screenshots looked at as images: qa/screenshots/desktop-home.png and qa/screenshots/phone-text-250.png from the first QA run, plus qa/screenshots/tablet-text-200.png from a later run (3 of 3 allowed).

## Audit of the first run

- Surfaces and color: one neutral card-stock ramp, one accent (stamp-pad blue) on the primary button, the selected seed and OUP marks. No gradients, glows, blobs or neon borders. No sign found.
- Type: headings at weight 500 in a slab face, sentence case, tabular mono figures in one format. Found: automatic hyphenation split words such as "configu-rations" in body text. Fixed by setting hyphens to manual.
- Icons: none, no emoji. The punched hole is the only mark and is reused in the chart and on the seed buttons. No sign found.
- Spacing: 4 px steps, one card padding, one gap per row of seed buttons. No sign found.
- Copy: no greetings, exclamation marks or hype; every number carries its setting. No sign found.
- Components: one chart, two series (blue OUP, grey UP), muted grid and mono tick labels. No pills or badges. No sign found.
- Layout: split first screen with the question left and one saved case right, not a centred stack. No sign found.
- Motion: no load animation; step-through is user-started and finite. No sign found.
- Enlarged text: at 250 percent on a phone the chart table pushed the page wider than the viewport and two cells and the claim labels were squeezed. Fixed by putting the table in a named scroll region and setting the claim labels on their own line.

## Other fixes from QA

- Layout shift when results load (CLS 0.15 mobile, 0.10 desktop): main now reserves the viewport height so the footer does not move.
- The methods step clicked the first disclosure on the page (the chart table); it now targets the methods disclosure by id.
- Accent moved from #084078 to #084888 after the registry check flagged the first accent as too close to an earlier entry.

## Reruns

- Second QA run: 38 of 39 passed; at 250 percent text on a phone the seed buttons were wider than the card. Fixed by letting the buttons wrap and trimming phone padding.
- Third QA run: 38 of 39 passed; the h1 word "configuration" could not break at 250 percent and widened the page to 519 px on a 390 px viewport. Fixed by allowing heading hyphenation and breaks below 40rem.
- Fourth QA run: 39 of 39 passed.
- Tablet 200 percent screenshot review: the label and value columns of the first-screen facts squeezed the values into a narrow column. Fixed by stacking label above value in the facts and evidence lists; the fifth QA run passed 39 of 39.
- Left as is: the chart's SVG labels do not grow with enlarged text; the same values sit in the "Chart as a table" disclosure, which does.
