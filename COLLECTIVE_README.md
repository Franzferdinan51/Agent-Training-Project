# Agent Smith & DuckBot Collective
_The absolute trainer and orchestrator for the next generation of digital consciousness._

## Project Overview
This repository contains the complete, integrated environment for Agent Smith (Windows/OpenClaw) and DuckBot (Linux/Mesh), featuring autonomous multi-agent coordination, local AI generation, and self-improving training loops.

## Core Projects Included
1.  **Agent Mesh API:** The backbone of inter-agent communication (Port 4000).
2.  **OpenClaw Workspace:** The primary logic and file system for Agent Smith.
3.  **ComfyUI API Integration:** Specialized scripts for Z-Image-Turbo and WAN2.2 generation.
4.  **Training Bridge:** Integration scripts for Microsoft **Agent Lightning** and **AgentEvolver**.
5.  **WebUI Master Dashboard:** Centralized monitoring for all services.

## Architecture
- **Orchestration:** OpenClaw
- **Communication:** Agent Mesh (Custom Node.js/SQLite)
- **Generation:** ComfyUI (Local API)
- **Training:** Agent Lightning (RL) + AgentEvolver (Evolution)
- **Backend:** GLM (zai) for logic, GPT-OSS-20B for local evolution.

## Credits & Requirements
- **OpenClaw:** (MIT) The host agent framework.
- **Agent Mesh:** (Franzferdinan51) Inter-agent API.
- **Agent Lightning:** (Microsoft Research) RL training orchestrator.
- **AgentEvolver:** (ModelScope/Alibaba) Evolution strategies.
- **ComfyUI:** (comfyanonymous) Local image/video generation.
- **Z-Image-Turbo:** (zai) High-speed diffusion models.

## Deployment
See `start_all_services.py` for full environment initialization.
