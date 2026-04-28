# Model Profile: [Friendly Name]

## Calibration & Syntax
- **Preferred Weighting:** [e.g., "(tag:1.2)" for precision or "((tag))" for standard]
- **Intensity Limit:** [e.g., "Do not exceed 1.5 weight"]
- **Token Priority:** [e.g., "Quality Anchors -> Subject -> Environment -> Lighting"]

## Required Anchors
- **Positive:** [Specific quality tokens like score_9, masterpiece, etc.]
- **Negative:** [Specific negative tokens like score_4, blurry, etc.]

## 2-Shot Examples
### Example 1: Simple Subject
- **User:** "A sunset over a mountain range"
- **Output:** [The optimized tag stream using this model's specific syntax] ### NEGATIVE ### [Negative tags]

### Example 2: Complex Scenario
- **User:** [A detailed prompt involving a character and specific style]
- **Output:** [The optimized tag stream using this model's specific syntax] ### NEGATIVE ### [Negative tags]