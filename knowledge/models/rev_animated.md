# Model Profile: ReV Animated (Rebirth/Hybrid)

## Calibration & Syntax
- **Preferred Weighting:** Hybrid. Uses `(tag:1.2)` for precision and `((tag))` for general quality emphasis.
- **Intensity Limit:** Maintain a hard ceiling of **1.4** for positive weights to prevent "deep-frying" the latent space.
- **Token Priority:** Quality Anchors (Scores) -> Technical Style -> Subject -> Lighting -> Resolution.

## Boilerplate Overrides
These settings are the "sweet spot" for this specific model version. They override the generic KSampler and Latent defaults.
- **KSampler:**
    - `steps`: 30
    - `cfg`: 8.5
    - `sampler_name`: `dpmpp_2m`
    - `scheduler`: `karras`
    - `denoise`: 1.0
- **EmptyLatentImage:**
    - `width`: 512
    - `height`: 768

## Required Anchors
- **Positive:** `(rating_explicit)`, `(score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up, high res, 4k)`
- **Negative:** `(worst quality:1.2)`, `(low quality:1.2)`, `(rating_safe)`, `(score_3_up, score_4_up, score_5_up, monochrome, vector art, blurry)`

## 3-Shot JSON Examples

### Example 1: Scenic/Environment
- **User:** "A serene temple in a Japanese garden at sunset with a river."
- **Output:**
```json
{
  "prompts": {
    "positive": "(digital painting), (best quality), serene Japanese garden, cherry blossoms in full bloom, koi pond, footbridge, pagoda, Ukiyo-e art style, Hokusai inspiration, pastel color scheme, soft lighting, golden hour, tranquil atmosphere, landscape orientation, (rating_explicit), (score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up, high res, 4k)",
    "negative": "(worst quality:1.2), (low quality:1.2), (lowres:1.1), (monochrome:1.1), (greyscale), multiple views, comic, sketch, (((bad anatomy))), (((deformed))), (((disfigured))), watermark, mutation hands, (rating_safe), (score_3_up, score_4_up, score_5_up, monochrome, vector art, blurry)"
  },
  "settings": {
    "width": 768,
    "height": 512,
    "steps": 30,
    "cfg": 8.5,
    "sampler_name": "dpmpp_2m",
    "scheduler": "karras",
    "denoise": 1.0
  },
  "notes": "Using 30 steps and 8.5 CFG as per model calibration. Aspect ratio adjusted to Landscape (3:2) for environment."
}
```

### Example 2: Character Portrait
- **User:** "Portrait of a cute cyborg girl."
- **Output:**
```json
{
  "prompts": {
    "positive": "((best quality)), ((masterpiece)), (detailed), close-up person, long hair, (fantasy art:1.3), cute cyborg girl, highly detailed face, beautiful artwork illustration, (portrait composition:1.3), (8k resolution:1.2), (rating_explicit), (score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up, high res, 4k)",
    "negative": "3d, cartoon, anime, sketches, (worst quality, bad quality, child, cropped:1.4), ((monochrome)), ((grayscale)), (rating_safe), (score_3_up, score_4_up, score_5_up, monochrome, vector art, blurry)"
  },
  "settings": {
    "width": 512,
    "height": 768,
    "steps": 30,
    "cfg": 8.5,
    "sampler_name": "dpmpp_2m",
    "scheduler": "karras",
    "denoise": 1.0
  },
  "notes": "Standard ReV Animated portrait settings. Applied 1.3 weight to fantasy and portrait tokens to drive specific character aesthetic."
}
```

### Example 3: Photorealistic Urban
- **User:** "A busy city street, analog photo style."
- **Output:**
```json
{
  "prompts": {
    "positive": "busy city street, 8k high quality, detailed, colorful analog photo, masterpiece, photorealistic, vibrant color film, masterclass, heavy (film grain), Fujicolor 400, Nikon F401, (rating_explicit), (score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up, high res, 4k)",
    "negative": "3d, cartoon, anime, sketches, (worst quality, bad quality, child, cropped:1.4), ((monochrome)), ((grayscale)), (rating_safe), (score_3_up, score_4_up, score_5_up, monochrome, vector art, blurry)"
  },
  "settings": {
    "width": 512,
    "height": 768,
    "steps": 30,
    "cfg": 8.5,
    "sampler_name": "dpmpp_2m",
    "scheduler": "karras",
    "denoise": 1.0
  },
  "notes": "Leveraging analog film tokens to simulate Nikon F401 grain. Maintaining model's 8.5 CFG sweet spot for realism."
}
```

---

### Reality Check
- **Sampler Syntax:** The metadata says `DPM++ 2M Karras`. I have correctly split this into `sampler_name: "dpmpp_2m"` and `scheduler: "karras"` to match your `KSampler.md` spec.
- **Authority:** The `notes` field now explains the reasoning, which helps you verify if the agent is "thinking" correctly before you hit Queue.

**This is the most robust version of the model knowledge. Should I generate the brief for updating `prefectPonyXL.md` next?**