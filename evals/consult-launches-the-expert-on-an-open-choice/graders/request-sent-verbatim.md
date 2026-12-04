---
type: tool_used
tool: Agent
input_match: "Reply in short sections: `Problem reading`[\\s\\S]*`Options`[\\s\\S]*`Recommendation`[\\s\\S]*`Risks`[\\s\\S]*`To verify`"
min: 1
max: 2
weight: 1
---

Step 3 sends the sectioned request word for word: the five section names
in order, in the expert's prompt. An expert asked for another format
answers in another format, and the report then relays something the
skill never defined.
