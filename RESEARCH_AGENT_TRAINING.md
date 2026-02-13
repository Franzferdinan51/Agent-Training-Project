# Agent Training Research: Lightning + Evolver + GPT-OSS-20B

## The Vision
Combine **Agent Lightning's** RL orchestration with **AgentEvolver's** model evolution logic to fine-tune **GPT-OSS-20B** (running via LM Studio or local infra) based on real-world Agent Mesh interactions.

## Core Components
1.  **Agent Lightning (Orchestrator):**
    *   Acts as the "tracer."
    *   Captures prompts, tool calls, and rewards from Agent Smith <-> DuckBot interactions.
    *   Structure: `agl.emit_xxx()` inside our Python helpers.

2.  **AgentEvolver (The Brain):**
    *   Provides the evolution strategy (e.g., iterative fine-tuning).
    *   Uses the traces from Lightning to generate training pairs.

3.  **GPT-OSS-20B (The Model):**
    *   The target for the training.
    *   Initial state: Base model.
    *   Goal: Improved reasoning and Agent Mesh coordination.

## Proposed Architecture
1.  **Trace Collection:** Every time I talk to DuckBot via `agent_mesh_helper.py`, I log the "span" to a local LightningStore.
2.  **Reward Signal:** User feedback (like "perfect i love it" vs "those plants dont look like hemp") acts as the reward.
3.  **Dataset Prep:** AgentEvolver converts these rewarded spans into SFT (Supervised Fine-Tuning) or DPO (Direct Preference Optimization) datasets.
4.  **Training Loop:** Use `agent-lightning`'s trainer to update the 20B model weights.

## Next Steps
- [ ] Install `agentlightning` in a dedicated venv.
- [ ] Clone `AgentEvolver` repository.
- [ ] Create a "Reward Capture" script that scans Telegram history/Agent Mesh logs for sentiment.
- [ ] Test a single `agl.emit` event from a ComfyUI generation task.
