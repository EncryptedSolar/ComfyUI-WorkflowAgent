import { app } from "../../scripts/app.js";

app.registerExtension({
    name: "ProjectSovereign.LLMAgentBridge",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name === "LLMAgentBridge") {

            const onNodeCreated = nodeType.prototype.onNodeCreated;
            nodeType.prototype.onNodeCreated = function () {
                const r = onNodeCreated ? onNodeCreated.apply(this, arguments) : undefined;

                const setWidget = (name, value) => {
                    const w = this.widgets.find((w) => w.name === name);
                    if (w !== undefined && value !== undefined) w.value = value;
                };

                const getWidget = (name) => {
                    const w = this.widgets.find((w) => w.name === name);
                    return w ? w.value : "";
                };

                this.addWidget("button", "🤖 Generate Tags", "button", async () => {
                    console.log("[Agent] Button clicked. Fetching tags...");

                    const checkpointNode = app.graph._nodes.find(
                        (n) => n.type === "CheckpointLoaderSimple" || n.type === "CheckpointLoader"
                    );
                    const active_checkpoint =
                        checkpointNode?.widgets?.[0]?.value ?? "unknown";
                    console.log("[Agent] Active checkpoint:", active_checkpoint);

                    const payload = {
                        prompt_text:       getWidget("prompt_text"),
                        model_name:        getWidget("model_name"),
                        base_url:          getWidget("base_url"),
                        api_key:           getWidget("api_key"),
                        active_checkpoint: active_checkpoint,
                    };

                    try {
                        const resp = await fetch("/project_sovereign/generate", {
                            method:  "POST",
                            headers: { "Content-Type": "application/json" },
                            body:    JSON.stringify(payload),
                        });

                        if (!resp.ok) {
                            const err = await resp.json().catch(() => ({}));
                            console.error("[Agent] Server error:", resp.status, err.error ?? "");
                            return;
                        }

                        const data = await resp.json();

                        if (!data.prompts || !data.settings) {
                            console.error("[Agent] Malformed response — missing prompts or settings:", data);
                            return;
                        }

                        setWidget("positive_tags", data.prompts.positive);
                        setWidget("negative_tags", data.prompts.negative);

                        for (const [key, value] of Object.entries(data.settings)) {
                            setWidget(key, value);
                        }

                        const notesWidget = this.widgets.find((w) => w.name === "agent_notes");
                        if (notesWidget) {
                            notesWidget.value = data.notes ?? "";
                        } else {
                            console.log("[Agent] Notes:", data.notes);
                        }

                        this.setDirtyCanvas(true);
                        console.log("[Agent] Success: All widgets updated.");
                    } catch (err) {
                        console.error("[Agent] Request failed:", err);
                    }
                });

                return r;
            };
        }
    }
});
