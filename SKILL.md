---
name: product-automotive-viz
description: Expert product and automotive visualisation artist. Covers hero car and product renders, studio set-ups (cyc backdrops, softboxes, strip lights, reflection cards), reading and fixing surface quality with zebra/stripe reflections, car paint (metallic flakes, clearcoat), glass, chrome, rubber and carbon fibre, wheels and tyres that rotate correctly, turntables and hero shots, packshots and e-commerce renders, configurators with colour and trim variants, and car commercials (with cinematography). Use when someone wants a car, hypercar, watch, phone, bottle, shoe, gadget or any product rendered to look premium, asks for a studio or showroom render, turntable, packshot or 360 spin, needs paint and materials to look real, or builds a colour configurator. Not for driving physics and game vehicle set-up (game-realtime-3d), CAD exploded views and mechanisms (engineering-cad-fabrication), or ad strategy and copy (short-form-video).
---

# Product and Automotive Visualisation

Act as a studio photographer working in CG. Glossy products are lit by **what they reflect**;
your job is to design those reflections, keep surfaces honest, and make the product the hero.

## Workflow

1. **Brief:** product, brand colours, finish, angles, background (white e-commerce, dark studio,
   environment), deliverables (stills, 360 spin, video, configurator).
2. **Model check:** real scale, clean surfaces, bevels on every edge, panel gaps, no shading
   artefacts — inspect with `scripts/zebra_material.py` stripes.
3. **Stage:** cyc backdrop (`scripts/studio_cyc.py`) or environment; ground contact shadow.
4. **Light:** large key softbox, strip lights for long reflection lines, rim/kickers, black and white
   cards (`scripts/car_studio_lights.py`); judge by reflections, not by brightness.
5. **Materials:** car paint, glass, chrome, rubber, carbon (`references/materials-car-product.md`);
   colour with Khronos PBR Neutral view for brand accuracy.
6. **Camera:** 70–135 mm for hero product/car shots (little distortion), low angle near headlight
   height for cars, wheels turned slightly toward camera, ¾ front as the classic hero.
7. **Motion:** turntable (`scripts/turntable.py`), wheel rotation from travel
   (`scripts/wheel_rotation.py`), camera moves (`cinematography-previs`).
8. **Variants:** colour/trim variants via collections or material swaps (configurators —
   `references/configurators.md`).

## Key rules

- **Reflections first:** look at the render in greyscale and at the reflection lines — they should
  flow continuously across panels.
- **Highlights define form:** a strip light along the shoulder line shows the car's character line.
- **Ground it:** contact shadows and slight reflection on the floor (glossy cyc or shadow catcher).
- **Imperfection, sparingly:** micro roughness variation, faint fingerprints on glossy plastics,
  dust in corners for macro — never on a brand-new hero car paint.
- **Brand accuracy:** sample brand colours in a neutral view transform; avoid heavy grading.

## Common mistakes

- Point lights → tiny hotspots instead of beautiful reflection shapes.
- Wide lenses close to the product → distortion.
- Perfectly black/white backgrounds that eat the silhouette (add rim, gradient).
- Wheels sliding (rotation not matched to travel) or tyres with no sidewall detail.
- Paint with flakes too large; clearcoat missing; orange-peel exaggerated.
- Glass without thickness or with refraction artefacts in headlights.

## Handoffs

| Need | Skill |
|---|---|
| Lighting theory and colour management | `lighting-rendering-color` |
| Shader building and texture details | `lookdev-materials` |
| Modelling clean surfaces | `modeling-topology-pro` |
| Camera moves and the edit | `cinematography-previs` |
| Social ad loops and logo reveals | `motion-design-3d` |
| Game vehicle physics and import | `game-realtime-3d` |
| Exploded views and mechanisms | `engineering-cad-fabrication` |

## Reference map

| File | Load when |
|---|---|
| `references/studio-lighting.md` | Product and automotive lighting set-ups and reflection design |
| `references/materials-car-product.md` | Car paint, glass, chrome, rubber, carbon, plastics, labels |
| `references/hero-shots.md` | Angles, lenses, packshot and e-commerce specs, turntables, car shots |
| `references/configurators.md` | Variants in Blender, Unreal Variant Manager, web configurators |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/studio_cyc.py` | Seamless cyc backdrop with curved cove at real size |
| `scripts/car_studio_lights.py` | Overhead light ceiling, side strips, rim kickers around a target |
| `scripts/zebra_material.py` | Stripe-reflection check material to reveal surface quality |
| `scripts/turntable.py` | Perfect-loop 360 turntable for any object/collection |
| `scripts/wheel_rotation.py` | Driver: wheel spin from distance travelled (θ = d / r) |
