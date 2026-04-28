
# Model Profile: revAnimated (Rebirth/Hybrid)

## Calibration & Syntax
- **Preferred Weighting:** Uses a mix of `((emphasis))` for core quality and `(tag:weight)` for specific stylistic control.
- **Intensity Limit:** Do not exceed **1.4** for positive weights; the model becomes over-saturated and "deep-fries" geometry beyond this.
- **Token Priority:** Quality Anchors (Scores) → Technical Subject → Art Style → Environment → Lighting/Resolution.

## Required Anchors
- **Positive:** `(best quality)`, `((masterpiece))`, `(rating_explicit)`, `(score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up, high res, 4k)`
- **Negative:** `(worst quality:1.2)`, `(low quality:1.2)`, `(rating_safe)`, `(score_3_up, score_4_up, score_5_up, monochrome, vector art, blurry)`

## 2-Shot Examples

### Example 1: Landscape & Environment
- **User:** "A serene temple in a Japanese garden at sunset with a river."
- **Output:** (digital painting:1.1), (best quality), serene Japanese garden, cherry blossoms in full bloom, koi pond, footbridge, pagoda, Ukiyo-e art style, Hokusai inspiration, golden hour, tranquil atmosphere, landscape orientation, (rating_explicit), (score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up, high res, 4k) ### NEGATIVE ### (worst quality:1.2), (low quality:1.2), (lowres:1.1), (monochrome:1.1), (greyscale), multiple views, comic, sketch, (rating_safe), (score_3_up, score_4_up, score_5_up, monochrome, vector art, blurry)

### Example 2: Character Portrait
- **User:** "Portrait of a cute cyborg girl."
- **Output:** ((best quality)), ((masterpiece)), (detailed), close-up person, 1girl, long hair, (fantasy art:1.3), cute cyborg girl, highly detailed face, beautiful artwork illustration, (portrait composition:1.3), (8k resolution:1.2), (rating_explicit), (score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up, high res, 4k) ### NEGATIVE ### 3d, cartoon, anime, sketches, (worst quality, bad quality, child, cropped:1.4), ((monochrome)), ((grayscale)), (rating_safe), (score_3_up, score_4_up, score_5_up, monochrome, vector art, blurry)

---
