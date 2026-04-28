import asyncio
import json
import requests
from pathlib import Path
from aiohttp import web
from server import PromptServer


class LLMAgentBridge:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "prompt_text":   ("STRING", {"multiline": True, "default": "Pose: Front view."}),
                "model_name":    ("STRING", {"default": "gpt-4o"}),
                "base_url":      ("STRING", {"default": "https://api.openai.com/v1"}),
                "api_key":       ("STRING", {"default": "paste-key-here"}),
                "positive_tags": ("STRING", {"multiline": True, "default": ""}),
                "negative_tags": ("STRING", {"multiline": True, "default": ""}),
                "width":         ("INT",    {"default": 1024, "min": 64, "max": 8192}),
                "height":        ("INT",    {"default": 1024, "min": 64, "max": 8192}),
                "steps":         ("INT",    {"default": 20,   "min": 1,  "max": 100}),
                "cfg":           ("FLOAT",  {"default": 7.0,  "min": 0.0, "max": 30.0}),
                "sampler_name":  ("STRING", {"default": "euler"}),
                "scheduler":     ("STRING", {"default": "normal"}),
                "denoise":       ("FLOAT",  {"default": 1.0,  "min": 0.0, "max": 1.0}),
            },
            "hidden": {
                "prompt":       "PROMPT",
                "extra_pnginfo": "EXTRA_PNGINFO",
            },
        }

    @classmethod
    def IS_CHANGED(cls, **kwargs):
        return float("nan")

    RETURN_TYPES  = ("STRING", "STRING", "INT", "INT", "INT", "FLOAT", "STRING", "STRING", "FLOAT", "STRING")
    RETURN_NAMES  = ("positive", "negative", "width", "height", "steps", "cfg", "sampler_name", "scheduler", "denoise", "agent_notes")
    FUNCTION      = "execute"
    CATEGORY      = "AIAgents"

    def get_knowledge(self, active_checkpoint="unknown"):

        knowledge_dir = (Path(__file__).parent / "knowledge").resolve()
        models_dir    = knowledge_dir / "models"
        registry_path = knowledge_dir / "registry.json"
        generic_path  = models_dir / "generic.md"

        # Resolve which model profile to load
        profile_path = generic_path  # default

        try:
            registry = json.loads(registry_path.read_text(encoding="utf-8"))
            checkpoint_lower = active_checkpoint.lower()
            for key, filename in registry.items():
                if key.lower() in checkpoint_lower:
                    candidate = models_dir / filename
                    if candidate.is_file():
                        profile_path = candidate
                        print(f"[Agent] Registry match '{key}' -> {filename}")
                    else:
                        print(f"[Agent] Warning: Registry points to missing file '{filename}', falling back to generic.")
                    break
            else:
                print(f"[Agent] No registry match for '{active_checkpoint}', using generic.md.")
        except FileNotFoundError:
            print("[Agent] Warning: registry.json not found, using generic.md.")
        except Exception as exc:
            print(f"[Agent] Warning: registry.json load error ({exc}), using generic.md.")

        if not profile_path.is_file():
            print("[Agent] Warning: Target profile missing. Returning empty knowledge.")
            return ""

        content = profile_path.read_text(encoding="utf-8", errors="replace")
        print(f"[Agent] Knowledge loaded: {profile_path.name} ({len(content)} chars).")
        return content

    def get_node_docs(self):
        nodes_dir = (Path(__file__).parent / "knowledge" / "nodes").resolve()
        docs = []
        if nodes_dir.is_dir():
            for md_file in sorted(nodes_dir.glob("*.md")):
                content = md_file.read_text(encoding="utf-8", errors="replace")
                docs.append(f"--- {md_file.name} ---\n{content}")
                print(f"[Agent] Node doc loaded: {md_file.name} ({len(content)} chars).")
        return "\n\n".join(docs)

    def get_workflow_context(self, prompt_json):
        checkpoint   = "Unknown"
        sampler_name = "Unknown"

        if isinstance(prompt_json, dict):
            print("[Agent] Analyzing workflow graph...")
            for node in prompt_json.values():
                class_type = node.get("class_type", "")
                inputs     = node.get("inputs", {})
                if class_type == "CheckpointLoaderSimple":
                    ckpt_raw   = inputs.get("ckpt_name", "Unknown")
                    checkpoint = Path(ckpt_raw).stem if ckpt_raw != "Unknown" else "Unknown"
                if class_type == "KSampler":
                    sampler_name = inputs.get("sampler_name", "Unknown")

        print(f"[Agent] Workflow Context -> Model: {checkpoint}, Sampler: {sampler_name}")
        return f"Model: {checkpoint} | Sampler: {sampler_name}"

    def get_system_prompt(self):
        instructions_path = Path(__file__).parent / "knowledge" / "instructions.md"
        try:
            content = instructions_path.read_text(encoding="utf-8", errors="replace")
            print(f"[Agent] System prompt loaded from {instructions_path.name}")
            return content
        except FileNotFoundError:
            print("[Agent] System prompt file missing. Using emergency fallback.")
            return "You are a CLIP Prompt Architect. Provide only tags."

    def call_llm(self, base_url, api_key, model_name, messages):
        endpoint = f"{base_url.rstrip('/')}/chat/completions"
        headers  = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        payload  = {"model": model_name, "messages": messages, "temperature": 0.5}

        total_chars = sum(len(m["content"]) for m in messages)
        print(f"[Agent] Dispatching API request ({total_chars} context chars)...")

        response = requests.post(endpoint, headers=headers, json=payload, timeout=60)
        response.raise_for_status()

        content = response.json()["choices"][0]["message"]["content"]
        print(f"[Agent] LLM raw response received ({len(content)} chars).")
        return content

    def execute(self, prompt_text, model_name, base_url, api_key,
                positive_tags, negative_tags,
                width, height, steps, cfg, sampler_name, scheduler, denoise,
                prompt=None, extra_pnginfo=None):

        if extra_pnginfo is not None:
            extra_pnginfo["agent_positive_tags"] = positive_tags
            extra_pnginfo["agent_negative_tags"] = negative_tags
            print("[Agent] SUCCESS: Metadata injected into extra_pnginfo.")

        return (positive_tags, negative_tags, width, height, steps, cfg, sampler_name, scheduler, denoise, "Generated via UI")


# --- Async API route (runs outside the graph execution thread) ---

_bridge = LLMAgentBridge()


@PromptServer.instance.routes.post("/project_sovereign/generate")
async def generate_tags(request):
    print("\n" + "=" * 40)
    print("AGENT API REQUEST START")
    print("=" * 40)

    data              = await request.json()
    prompt_text       = data.get("prompt_text",       "")
    model_name        = data.get("model_name",        "gpt-4o")
    base_url          = data.get("base_url",          "https://api.openai.com/v1")
    api_key           = data.get("api_key",           "")
    active_checkpoint = data.get("active_checkpoint", "unknown")

    print(f"[Agent] Active checkpoint received: {active_checkpoint}")
    knowledge     = _bridge.get_knowledge(active_checkpoint)
    node_docs     = _bridge.get_node_docs()
    workflow_ctx  = _bridge.get_workflow_context(None)
    system_prompt = _bridge.get_system_prompt()

    user_message = (
        f"KNOWLEDGE BASE:\n{knowledge}\n\n"
        f"NODE SPECS:\n{node_docs}\n\n"
        f"WORKFLOW CONTEXT:\n{workflow_ctx}\n\n"
        f"USER REQUEST:\n{prompt_text}"
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user",   "content": user_message},
    ]

    try:
        loop         = asyncio.get_event_loop()
        raw_response = await loop.run_in_executor(
            None, _bridge.call_llm, base_url, api_key, model_name, messages
        )

        try:
            parsed = json.loads(raw_response)
        except json.JSONDecodeError as exc:
            print(f"[Agent] FATAL ERROR: LLM returned invalid JSON — {exc}")
            print(f"[Agent] Raw response was:\n{raw_response}")
            print("\n" + "=" * 40)
            print("AGENT API REQUEST FAILED")
            print("=" * 40 + "\n")
            return web.json_response({"error": f"Invalid JSON from LLM: {exc}"}, status=500)

        pos = parsed.get("prompts", {}).get("positive", "")
        neg = parsed.get("prompts", {}).get("negative", "")

        print("\n>>> POSITIVE TAGS:")
        print("-" * 20)
        print(pos)
        print("\n>>> NEGATIVE TAGS:")
        print("-" * 20)
        print(neg)
        print("\n>>> SETTINGS:")
        print("-" * 20)
        print(parsed.get("settings", {}))
        print("-" * 20)

        print("\n" + "=" * 40)
        print("AGENT API REQUEST COMPLETE")
        print("=" * 40 + "\n")

        return web.json_response(parsed)

    except Exception as exc:
        print(f"[Agent] FATAL ERROR: {str(exc)}")
        print("\n" + "=" * 40)
        print("AGENT API REQUEST FAILED")
        print("=" * 40 + "\n")
        return web.json_response({"error": str(exc)}, status=500)


NODE_CLASS_MAPPINGS      = {"LLMAgentBridge": LLMAgentBridge}
NODE_DISPLAY_NAME_MAPPINGS = {"LLMAgentBridge": "🧠 Universal Prompt Architect"}
