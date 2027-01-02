# Asset guide

How the pictures on this profile are organised, and how to change them without breaking the style.

## The idea

One colour means one thing in every picture.

| Colour | Hex | Meaning |
|---|---|---|
| Electric blue | `#1D4DFF` | The person: their voice and their words |
| Violet | `#7A35FF` | The agent: the model, its voice and its actions |
| Pink | `#E8305F` | Stop: an interruption or a broken rule. Used for nothing else |
| Ink | `#0A1130` | Titles, plus state and decisions held in code |
| Slate | `#515C7A` | Supporting text |
| Line | `#DBE2F1` | Borders and rules |
| White to pale blue | `#FFFFFF` to `#F4F7FF` | The card behind every picture |

The typeface is [Archivo](https://github.com/Omnibus-Type/Archivo) (SIL Open Font License). All lettering is stored as outlines, so it looks the same on every device and no font is loaded.

## Files the README uses

| Picture | Wide | Phone and narrow tablet |
|---|---|---|
| Hero | `hero.svg` (1280 × 420) | `hero-mobile.svg` |
| Engineering focus | `engineering-focus.svg` | `engineering-focus-mobile.svg` |
| Voice AI architecture | `voice-architecture.svg` | `voice-architecture-mobile.svg` |
| AURA | `projects/aura.svg` | `projects/aura-mobile.svg` |
| AURA recording | `projects/aura-call.webp` | The same file. `aura-call-still.webp` replaces it when reduced motion is on |
| G1 Robot Voice | `projects/g1-voice.svg` | `projects/g1-voice-mobile.svg` |
| CallSense, Samjho, BankSaathi | `projects/<name>.svg`, set beside the text | `projects/<name>-wide.svg`, the same drawing at full width |
| Tech stack | `tech-stack.svg` | `tech-stack-mobile.svg` |
| Currently exploring | `research-notes.svg` | `research-notes-mobile.svg` |
| Closing picture | `footer.svg` | `footer-mobile.svg` |
| Divider | `divider.svg` | The same file |

`hero-preview.png` (2560 × 840) is a still of the hero for places that do not show SVG, such as LinkedIn. The README does not load it.

## Contribution waveform

`.github/workflows/contribution-art.yml` runs once a day. It calls `.github/scripts/activity.py`, which reads the public contribution calendar from GitHub and draws one bar for each day. The two pictures go to the `output` branch, so `main` gets no daily commits. To redraw them now, open **Actions**, choose **Contribution art**, then **Run workflow**.

## Rules for changes

- **Keep a linked `<picture>` on one line.** GitHub breaks `<a><picture>` when it spans several lines, and the phone version stops loading.
- Use only CSS animation inside the SVG. Keep `id="still"` on the root and its `#still:target` rule: `picture.svg#still` is the same picture without motion. The README loads it for visitors who prefer reduced motion, because browsers do not pass that setting into an SVG used as an image.
- Keep text at 18 px or larger in 1280 px pictures, and 24 px or larger in 720 px pictures.
- When a fact changes, update the picture, the `alt` text and the README together.
- Add a technology only when a public repository uses it.

## Credits

Technology logos are from [Simple Icons](https://simpleicons.org) (CC0). They remain trademarks of their owners. All other drawings are original. The AURA recording is a real screen capture from the [AURA repository](https://github.com/KaranDevda/Aura).
