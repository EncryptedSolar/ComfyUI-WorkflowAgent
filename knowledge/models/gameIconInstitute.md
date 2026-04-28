# Model Profile: GameIcon Institute (GameIconInst.)

## Calibration & Syntax
- **Preferred Weighting:** Emphasize quality/aesthetics with `(best quality)`, `((masterpiece))`, and specific stylistic tags. Use `(tag:1.2)` when fine-tuning a specific element.
- **Intensity Limit:** Maintain a strong quality floor. Use a high ceiling of **8.0** for CFG to guide the AI precisely toward the "game icon" aesthetic.
- **Token Priority:** Quality Anchors (Masterpiece/Best Quality) -> Subject/Action -> Artistic Style -> Composition/Setting -> Detail/Resolution.

## Boilerplate Overrides
These settings are the "sweet spot" for achieving the clean, stylized, game-like appearance of this model. Use these settings over any generic node defaults.
- **KSampler:**
    - `steps`: 25 (or 22-30 for fine-tuning)
    - `cfg`: 7.0 - 8.0 (Aim for 8.0 for highly defined subjects)
    - `sampler_name`: `dpmpp_2m`
    - `scheduler`: `karras`
    - `denoise`: 1.0
- **EmptyLatentImage:**
    - `width`: 1024 (Good standard for square icons)
    - `height`: 1024 (Good standard for square icons)

## Required Anchors
- **Positive:** `(best quality)`, `(masterpiece)`, `(high resolution:1.1)`, `4k`, `clean`, `detailed`, `white background` (use as needed), `game icon` (use for style), `soft light`
- **Negative:** `bad-artist`, `(low quality:2)`, `(worst quality:2)`, `(monochrome:1.1)`, `(grayscale)`, `blurry`, `cluttered background`, `text`, `watermark`, `mutated anatomy`

## 3-Shot JSON Examples

### Example 1: Minimal Icon/UI Element
- **User:** "A bread icon, sitting on a white background, soft light."
- **Output:**
```json
{
  "prompts": {
    "positive": "(masterpiece), (best quality), game icon, bread icon, soft light, art, 4k, clean, detailed, white background",
    "negative": "bad-artist, People, woman, low quality, worst quality, cluttered background, blurry, watermark"
  },
  "settings": {
    "width": 800,
    "height": 800,
    "steps": 25,
    "cfg": 7.0,
    "sampler_name": "euler_a",
    "scheduler": "karras",
    "denoise": 1.0
  },
  "notes": "Minimalist setup focusing on clean presentation. Used Euler A for quick, stylistic iteration and kept CFG at 7.0 for a balanced, soft-lit result."
}
```

### Example 2: Whimsical Sci-Fi Scene
- **User:** "A police officer running, chasing creatures made of doughnuts in a surreal city street"
- **Output:**
```json
{
  "prompts": {
    "positive": "(best quality), (masterpiece), game icon, police officer running, chasing creatures made of doughnuts, surreal city street, living doughnuts, bouncing glazed doughnuts, frosting and sprinkles, whimsical scene, playful chase, candy-colored environment, surreal humor, made of doughnuts, d0nu71f13d, soft light, 4k, (rating_explicit)",
    "negative": "blurry, low resolution, photorealism, realistic pastries, dark lighting, horror elements, cluttered background, distorted anatomy, gore, melted textures, dirty surfaces, text, watermark, nsfw, muted colors, scary expressions, glitch effects"
  },
  "settings": {
    "width": 1344,
    "height": 768,
    "steps": 25,
    "cfg": 7.0,
    "sampler_name": "dpmpp_2m",
    "scheduler": "karras",
    "denoise": 1.0
  },
  "notes": "Used a wider 16:9 aspect ratio (1344x768) to capture the wide scope of the surreal street scene. DPM++ 2M Karras yields highly polished, game-ready details."
}
```

### Example 3: Object Detail/Book
- **User:** "A detailed book, standing on a white background"
- **Output:**
```json
{
  "prompts": {
    "positive": "(masterpiece), (best quality), game icon, book, white background, soft light, highly detailed, cover art, spine detail, parchment texture, art, 4k",
    "negative": "bad-artist, low quality, worst quality, normal quality, lowres, (monochrome), (grayscale), skin spots, acnes, skin blemishes, age spot, glans, extra fingers, fewer fingers, strange fingers, bad hand, cluttered background"
  },
  "settings": {
    "width": 900,
    "height": 900,
    "steps": 22,
    "cfg": 8.0,
    "sampler_name": "dpmpp_2m",
    "scheduler": "karras",
    "denoise": 1.0
  },
  "notes": "Set CFG higher (8.0) to force extreme detail and defined edges on the object. The use of 22 steps was enough to achieve the desired sharpness, though 25 is also reliable. Maintaining square aspect ratio for icon consistency."
}
```

### Reality Check
- Sampler Syntax: For maximum flexibility, dpmpp_2m is the default, but euler_a is also viable. The system correctly interprets Euler a as euler_a.
- Authority: This profile establishes 8.0 CFG as the high-quality sweet spot, while 7.0 is excellent for softer, lighter results. The combination of high quality anchors and clear negative prompts guides the agent to produce clean, game-ready assets.
