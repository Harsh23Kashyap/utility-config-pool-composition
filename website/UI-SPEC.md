# UI spec

## Audience and job

A reader who works on algorithm configuration, or a student weighing this study, opens the page to learn two things in under a minute: what Graham and Leyton-Brown's OUP procedure buys over UP on minisat, and whether that saving holds when every configuration in the pool is already close to the best. The page's one job is to show the CPU-day bill of each procedure and let the reader pick one seed, read its evidence, compare it with another seed and export a checked case card.

## Direction

- Product: a study page about how many CPU days two configuration procedures spend before they can certify a near-best minisat configuration.
- Character: exact, clerical, a little mechanical.
- World: a punch-clock time card. The research object is a bill of solver time, counted in CPU days, so the page reads like a shift card stamped by a clock.
- Moment: the time card chart, where each procedure's CPU-day range is a punched row on one log-days scale.
- Signature: punched time rows. OUP rows are stamped in stamp-pad blue, UP rows in grey carbon. The same punch mark is the seed marker in the bench.

## Type pairing

- Headings: Superclarendon, falling back to Rockwell, Georgia, serif. A slab face reads like the printed header of a time card. Weight 400 and 500 only.
- Text and controls: Avenir Next, falling back to Avenir, Segoe UI, system sans. Weight 400, 500 for labels.
- Figures and evidence paths: Menlo, falling back to SF Mono, ui-monospace, with tabular figures.
- Scale: 0.875, 1, 1.25, 1.563, 1.953 rem. Body line height 1.55, headings 1.2.

## Palette with contrast

Light: card stock #f6f4ee background, raised card #fffdf8, ink #1f2328 text, secondary #4a4f57, muted #5f646c, hairline rgba of ink at 10 percent, accent stamp-pad blue #084888, carbon grey #6b6f76 for UP marks.
Dark: #16181b background, raised #1e2125, text #ecebe6, secondary #c4c3bd, muted #a9a8a2, accent #8cb8ea, carbon #9a9ea5.
Every text and line pair is declared in palette.json and checked by `prt contrast`. Accent text on the light card is above 9 to 1; accent marks on the dark card are above 3 to 1 for UI.

## Spacing

4 px grid: 4, 8, 12, 16, 24, 32, 48. Card padding 24, page edge 24 on desktop and 16 on phone. Space inside a group is smaller than space between groups.

## Layout archetype

Time card split. First screen: left column holds the question, the paper result, our finding with its denominator, the random-pool control and one action; right column holds one saved seed's punch card (seed 1000, read from data). Below: the paper half and our half side by side under headings that name their own setting (full pool of 972 configurations, seed 987; pools of 100, 5 seeds). Then the seed bench (seed list, evidence sheet, compare picker, export) and the one measured chart. Then closed disclosures for methods and limits, evidence and checks, sources and licenses. Columns stack into one at narrow widths and at 200 and 250 percent text.

## Signature visualisation

One measured chart: a log-scale CPU-day time card, rows for OUP and UP on the random pools and on the top pools, each a range bar from claim C6 with punched end holes, plus the paper-setting rows from claim C8 drawn on the same scale. It is SVG with a text table fallback in a disclosure.

## Control states

Seed buttons: rest (hairline border), hover (raised surface step), focus (3 px ink outline), selected (accent border and aria-pressed true). Compare select uses the native control. Export is the one primary button, accent fill with white text. Retry is a plain button. All controls at least 44 px tall.

## Motion

No animation on load. One user-started step-through on the seed bench walks the 5 seeds once, 1.2 s each, pauses on a hidden tab and has a Pause button; under reduced motion the Play button is hidden and the static list is the path.

## Copy tone

Plain and specific. Every number carries its denominator and comes from claims.json through data.json. Headings are sentence case, no exclamation marks, no hype, no dashes.

## References used

1. Paper time cards and punch clocks (generic office object): set the world, the slab heading face and the punched-row signature.
2. Unslop by Damir Sokolovsky, signs.md (CC BY 4.0): set the rules for one accent, sentence case labels, no glows and a single chart with one highlight colour.
3. Edward Tufte's range-frame idea for bar ends: decided that each range bar shows only its two measured ends, no fill under it.
4. The paper's own Figure 1, which plots CPU days on a log axis: decided the log-days scale so the paper rows and our rows read on the same ruler.
