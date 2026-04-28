# ComfyUI-WorkflowAgent

A ComfyUI custom node that uses an OpenAI-compatible LLM to generate optimized CLIP prompt tag streams for Stable Diffusion checkpoints.

The node automatically detects which checkpoint is loaded in your workflow and applies a model-specific style profile to produce well-structured positive and negative tags.

## Installation

1. Clone or copy this folder into `ComfyUI/custom_nodes/`
2. Restart ComfyUI

No additional dependencies are required beyond what ComfyUI already provides (`requests`, `aiohttp`).

## Usage

1. Add the **🧠 Universal Prompt Architect** node to your workflow (category: `AIAgents`)
2. Fill in the required fields:
   - **prompt_text** — describe what you want to generate
   - **model_name** — LLM model to use (e.g. `gpt-4o`, `gpt-4.1`)
   - **base_url** — OpenAI-compatible API base URL
   - **api_key** — your API key
3. Click **🤖 Generate Tags** — the node calls the LLM and populates `positive_tags` and `negative_tags` automatically
4. Wire `positive` and `negative` outputs to your KSampler's CLIP text encoders

The node outputs three values: `positive`, `negative`, and `agent_notes`.

## Model Profiles

The agent selects a style profile based on the active `CheckpointLoaderSimple` node in your graph. Profiles live in `knowledge/models/` and are registered in `knowledge/registry.json`.

**Built-in profiles:**
- `revAnimated_v2Rebirth` — weighted syntax with score tokens, optimized for the revAnimated hybrid style

**Adding a new profile:**
1. Copy `knowledge/models/sample.md` to `knowledge/models/<name>.md` and fill in the template
2. Add an entry to `knowledge/registry.json`:
   ```json
   "substring_of_checkpoint_name": "<name>.md"
   ```

If no profile matches the loaded checkpoint, `knowledge/models/generic.md` is used as a fallback.

## Customizing the System Prompt

Edit `knowledge/instructions.md` to change the LLM's core behavior and output rules.
