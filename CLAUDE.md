# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

A ComfyUI custom node (`LLMAgentBridge`, displayed as "🧠 Universal Prompt Architect") that calls an OpenAI-compatible LLM API to generate optimized CLIP positive/negative tag streams for Stable Diffusion checkpoints.

## How to install / run

Drop this folder into `ComfyUI/custom_nodes/` and restart ComfyUI. No build step. Dependencies (`requests`, `aiohttp`) come from the ComfyUI environment.

## Architecture

### Request flow

1. User fills the node's widgets (prompt, model, API key) and clicks **"🤖 Generate Tags"**
2. `web/agent_node.js` reads the active `CheckpointLoaderSimple` node from the graph and POSTs to `/project_sovereign/generate`
3. `llm_bridge.py` — async route handler — resolves a model profile, builds the LLM messages, calls the API via `requests` on an executor thread, and returns `{"positive": ..., "negative": ...}`
4. The JS callback writes those values back into the node's `positive_tags` / `negative_tags` widgets

### Key design decisions

- The ComfyUI node's `execute()` method does **not** call the LLM — it just passes the current widget values downstream. All generation happens in the aiohttp route, which runs outside the graph execution thread.
- `IS_CHANGED` returns `float("nan")` so the node is always considered changed and re-executes.
- `positive_tags` / `negative_tags` are stored in `extra_pnginfo` so they are embedded in generated images.

### Knowledge base (`knowledge/`)

| File | Purpose |
|---|---|
| `instructions.md` | System prompt sent to the LLM on every request |
| `registry.json` | Maps checkpoint filename substrings → model profile filenames (case-insensitive substring match) |
| `models/generic.md` | Default fallback profile when no registry key matches |
| `models/sample.md` | Template for new model profiles |
| `models/<name>.md` | Per-checkpoint style profiles with weighting rules and 2-shot examples |

### Adding a new model profile

1. Copy `knowledge/models/sample.md` to `knowledge/models/<descriptive_name>.md`
2. Fill in the Calibration, Required Anchors, and 2-Shot Examples sections
3. Add a key to `knowledge/registry.json`: `"<substring_of_checkpoint_filename>": "<descriptive_name>.md"`

Registry keys are matched as **case-insensitive substrings** of the checkpoint stem (extension stripped). First match wins.

## API endpoint

`POST /project_sovereign/generate`

```json
{
  "prompt_text": "...",
  "model_name": "gpt-4o",
  "base_url": "https://api.openai.com/v1",
  "api_key": "sk-...",
  "active_checkpoint": "revAnimated_v2Rebirth.safetensors"
}
```

Returns `{"positive": "...", "negative": "..."}` or `{"error": "..."}` with HTTP 500.

LLM responses must contain `### NEGATIVE ###` as a separator. If missing, the full response becomes positive tags and a hardcoded fallback is used for negatives.
