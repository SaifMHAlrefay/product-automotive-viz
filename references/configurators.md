# Configurators

## Blender (stills/animations)
- Collections per option (wheels A/B/C), material slots per paint; a driver or Python switches
  variants; render a matrix of variants in batch.

## Unreal
- Variant Manager: variant sets (paint, wheels, interior) switched at runtime; Datasmith/USD
  variants; pixel streaming or packaged apps for showrooms.

## Web
- glTF with `KHR_materials_variants` (material variants in one file), three.js/model-viewer UI;
  compress with Draco/Meshopt and KTX2 (`game-realtime-3d`).

## Data hygiene
Name every option consistently (paint_rosso_corsa, wheel_forged_21); keep a CSV of options,
codes and prices for the UI and renders.
