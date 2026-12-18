# Product and Automotive Visualisation

**Studio product and car rendering: cyc backdrops, reflection-led lighting, zebra surface checks, car paint, turntables, wheel drivers and configurators.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Product visualisation). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS.

## What's inside

```
product-automotive-viz/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/configurators.md` | Configurators |
| `references/hero-shots.md` | Hero shots, packshots and turntables |
| `references/materials-car-product.md` | Materials for cars and products |
| `references/sources.md` | Sources |
| `references/studio-lighting.md` | Studio lighting for products and cars |

| Script | What it does |
|---|---|
| `scripts/car_studio_lights.py` | Automotive studio rig around a target: overhead light ceiling, two side strip lights at waist |
| `scripts/studio_cyc.py` | Seamless cyc backdrop: floor + curved cove + back wall at real size, smooth shaded. |
| `scripts/turntable.py` | Perfect-loop turntable: rotates an object (or a pivot empty parenting a collection) 360 deg over |
| `scripts/wheel_rotation.py` | Wheel spin from distance travelled: adds a driver so each wheel's rotation = distance / radius, |
| `scripts/zebra_material.py` | Zebra (stripe reflection) check: an emission material whose stripes follow the reflection |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/product-automotive-viz ~/.claude/skills/product-automotive-viz
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/product-automotive-viz .claude/skills/product-automotive-viz
```

**Claude.ai / Claude desktop app**: download [`dist/product-automotive-viz.skill`](dist/product-automotive-viz.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Set up a car studio with a light ceiling and strip lights.

> Check this body's surface quality with zebra stripes.

> Make a perfect-loop 8-second turntable.

> Stop the wheels sliding as the car moves.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
