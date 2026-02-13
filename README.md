# Agent Training Project: Unified Stack
_Combining Agent Lightning, AgentEvolver, and Agent-Evolver-UI._

## Project Structure
This directory integrates three powerful AI agent training tools into a single workflow:

1.  **/agent-lightning**: Microsoft Research's Reinforcement Learning (RL) tracer and trainer.
2.  **/AgentEvolver**: ModelScope's framework for evolving agent capabilities.
3.  **/Agent-Evolver-UI**: A centralized management interface for the evolution process.
4.  **unified_training_loop.py**: The master orchestration script that binds Lightning, Evolver, and the 20B model into a single autonomous cycle.

## Custom Integration
- **RESEARCH_AGENT_TRAINING.md**: The research plan for fine-tuning GPT-OSS-20B.
- **agent_training_bridge.py**: Our custom script to capture real-world "rewards" from user interactions and pipe them into the training loop.

## Setup & Requirements
Each sub-project has its own `README.md` and `requirements.txt`. 
1.  Install `agentlightning`: `pip install agentlightning`
2.  Install AgentEvolver dependencies: `pip install -r AgentEvolver/requirements.txt`
3.  Setup the UI: Follow instructions in `Agent-Evolver-UI/README.md`.

## Credits
- **Agent Lightning**: Microsoft Research.
- **AgentEvolver**: ModelScope / Alibaba.
- **Agent-Evolver-UI**: Franzferdinan51.
- **Integration**: Agent Smith.
