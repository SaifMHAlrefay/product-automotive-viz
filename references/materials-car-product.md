# Materials for cars and products

## Car paint (Principled BSDF)
- Base colour; metallic flakes via a fine noise/Voronoi normal (very small scale) and slight
  metallic; **coat** weight 1, coat roughness ≈0.0–0.05, coat IOR ≈1.5.
- Pearlescent/candy: thin-film iridescence or colour shift by facing ratio (subtle).
- Matte paint: higher roughness on the coat, no flakes visible.
- Avoid huge flakes and exaggerated orange peel.

## Glass and lights
- Windscreen/side glass: thickness (solidify), IOR ≈1.5, slight tint; Principled "Thin Wall" mode
  (5.2) for thin sheets.
- Headlight lenses: clear glass with patterned normal; reflectors behind (chrome); emission bulbs.

## Metals
- Chrome: metallic 1, roughness ≈0.02–0.05. Brushed aluminium: anisotropy along the brush direction,
  roughness ≈0.2–0.35. Gold/brass: coloured metallic base.

## Rubber and tyres
- Dark grey (not pure black), roughness ≈0.6–0.8, sidewall lettering via normal/displacement,
  slight dust on the sidewall.

## Carbon fibre
- Woven pattern texture (2×2 twill) in base/normal, under a clear coat; anisotropic reflections.

## Plastics and labels
- Plastics: low metallic 0, roughness 0.2–0.5, subtle texture; labels as decals with correct
  colour space; printed text crisp (vector to high-res texture).
