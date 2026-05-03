import { subagent } from "./src/subagents.ts";
import { resetUsage, getTotalUsage } from "./src/usage.ts";
import { showGlobalUsage } from "./src/ui.ts";

if (import.meta.main) {
    resetUsage();
    const query = "Generate 50 fruits and count number of r";
    const result = await subagent(query);
    showGlobalUsage(getTotalUsage());
    console.log("Result:", result);
}
