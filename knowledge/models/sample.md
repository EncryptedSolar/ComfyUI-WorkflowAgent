# Model Profile: [Friendly Name]

## Calibration & Syntax
- **Preferred Weighting:** [e.g., "(tag:1.2)" or "((tag))"]
- **Intensity Limit:** [e.g., "Max 1.5 weight"]
- **Token Priority:** [e.g., "Quality Anchors -> Subject -> Technical Style -> Lighting"]

## Boilerplate Overrides
These values are the specific "sweet spots" for this model. Use these settings over any generic node defaults.
- **KSampler:**
    - `steps`: [Integer]
    - `cfg`: [Float]
    - `sampler_name`: [Exact string from KSampler.md]
    - `scheduler`: [Exact string from KSampler.md]
    - `denoise`: [Float, typically 1.0]
- **EmptyLatentImage:**
    - `width`: [Integer]
    - `height`: [Integer]

## Required Anchors
- **Positive:** [e.g., score_9, masterpiece, masterpiece portrait]
- **Negative:** [e.g., score_4, rating_explicit, blurry]

## 2-Shot Examples

### Example 1: [Short Description]
- **User:** "[Simple Prompt]"
- **Output:** {
    "prompts": { "positive": "...", "negative": "..." },
    "settings": { "width": 1024, "height": 1024, "steps": 25, "cfg": 7.0, "sampler_name": "...", "scheduler": "...", "denoise": 1.0 },
    "notes": "..."
  }

### Example 2: [Short Description]
- **User:** "[Complex Prompt]"
- **Output:** {
    "prompts": { "positive": "...", "negative": "..." },
    "settings": { "width": 1024, "height": 1024, "steps": 25, "cfg": 7.0, "sampler_name": "...", "scheduler": "...", "denoise": 1.0 },
    "notes": "..."
  }