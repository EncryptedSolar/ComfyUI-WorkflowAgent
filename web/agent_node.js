import { app } from "../../scripts/app.js";

app.registerExtension({
    name: "ProjectSovereign.LLMAgentBridge",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name === "LLMAgentBridge") {

            const onNodeCreated = nodeType.prototype.onNodeCreated;
            nodeType.prototype.onNodeCreated = function () {
                const r = onNodeCreated ? onNodeCreated.apply(this, arguments) : undefined;

                this.addWidget("button", "🤖 Generate Tags", "button", async () => {
                    console.log("[Agent] Button clicked. Fetching tags...");

                    const getVal = (name) => {
                        const w = this.widgets.find((w) => w.name === name);
                        return w ? w.value : "";
                    };

                    const checkpointNode = app.graph._nodes.find(
                        (n) => n.type === "CheckpointLoaderSimple" || n.type === "CheckpointLoader"
                    );
                    const active_checkpoint =
                        checkpointNode?.widgets?.[0]?.value ?? "unknown";
                    console.log("[Agent] Active checkpoint:", active_checkpoint);

                    const payload = {
                        prompt_text:       getVal("prompt_text"),
                        model_name:        getVal("model_name"),
                        base_url:          getVal("base_url"),
                        api_key:           getVal("api_key"),
                        active_checkpoint: active_checkpoint,
                    };

                    try {
                        const resp = await fetch("/project_sovereign/generate", {
                            method:  "POST",
                            headers: { "Content-Type": "application/json" },
                            body:    JSON.stringify(payload),
                        });

                        if (!resp.ok) throw new Error(`Server error: ${resp.status}`);

                        const data      = await resp.json();
                        const posWidget = this.widgets.find((w) => w.name === "positive_tags");
                        const negWidget = this.widgets.find((w) => w.name === "negative_tags");

                        if (posWidget) posWidget.value = data.positive || "";
                        if (negWidget) negWidget.value = data.negative || "";

                        this.setDirtyCanvas(true);
                        console.log("[Agent] Success: Tags updated.");
                    } catch (err) {
                        console.error("[Agent] Request failed:", err);
                    }
                });

                return r;
            };
        }
    }
});
