# Training-App: Agentic Fitness & Localized Nutrition Engine for 45+ Men

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Powered by Grok](https://img.shields.io/badge/Powered_by-xAI_Grok_API-black.svg)](https://x.ai)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

**Training-App** is an open-source, data-driven physiological tracking, adaptive workout scheduling, and precision nutrition engine tailored specifically for **45+ adult men** managing sustainable body recomposition under real-world work and equipment constraints.

Built for the **Grok Ecosystem** — **Grok API** today, with **Grok Build** and **Grok Bot** via MCP on the roadmap — it solves the core limitations of Western fitness apps by modeling localized East Asian whole-food diets, load-capped strength training, hybrid cardio loads (running + football), and post-exercise intermittent fasting.

---

## Key Features & Domain Modeling

- **Constraint-Aware Adaptive Scheduling**:
  - **Midday Load-Capped Strength**: Optimizes hypertrophy and joint longevity around strict midday time windows and equipment load limits (e.g., 40 kg total / 20 kg per limb ceiling), blending compound movements with bodyweight HIIT and core stability.
  - **Hybrid Cardio & Match Load Balancing**: Tracks 3–5 km aerobic/tempo runs (`5'30"–6'00"/km` pace), 45-minute competitive football matches (`4–5+ km` high-intensity interval load), and active recovery brisk walks (`4–5 km` post-work).
- **Localized East Asian Nutrition & Caloric Offsets**:
  - Models clean, accessible whole-food macronutrients (boiled eggs, milk, chicken breast, lean beef, sweet potatoes, potatoes, tomatoes, cucumbers, apples) without relying on Western supplements or dairy substitutes.
  - **Post-Run Fasting Logic**: Automates evening caloric tapering—supporting strict post-run fasting or minimal recovery intake (1 boiled egg + 1 apple).
  - **Social Meal Offset Engine**: Dynamically adjusts weekly macro budgets around weekly social meals (such as hot pot) using Grok's multimodal vision estimation.
- **Hybrid Inference & Privacy-First Routing** (planned):
  - Local OpenAI-compatible endpoints (e.g., `llama.cpp`) will pre-sanitize PII/health logs before complex multimodal meal analysis and multi-week periodization are routed to the **xAI Grok API**.
- **Native MCP Server Integration** (planned):
  - Will expose metabolic calculations and schedule adjustment tools directly to **Grok Bot** and **Grok Build**.

---

## Architecture

```text
+-------------------------------------------------------------------+
|                     User / Wearable Logs                          |
|   (Run Pace, Match Distance, Midday Strength, Meal Photos)        |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|              Local Privacy Sanitizer (Optional, planned)          |
|        Local llama.cpp / OpenAI-Compatible Endpoint               |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                  Training-App Core Engine                         |
|  +-----------------------------+-------------------------------+  |
|  |  grok_scheduler.py          |  mcp_server.py (MCP Tools)    |  |
|  |  - Weekly Periodization     |  - calculate_post_run_macros  |  |
|  |  - Structured JSON Output   |  - adjust_strength_load       |  |
|  +--------------+--------------+---------------+---------------+  |
+-----------------|------------------------------|------------------+
                  |                              |
                  v                              v
+---------------------------------+---------------------------------+
|         xAI Grok API            |       Grok Bot / Grok Build     |
|  (api.x.ai/v1 - Vision & Logic) |  (Autonomous Agent Tool-Use)    |
+---------------------------------+---------------------------------+

```

This is the target architecture. The current release ships the scheduler (`src/grok_scheduler.py`); the MCP server is on the roadmap below.

---

## Quick Start

### 1. Clone & Install Dependencies

```bash
git clone https://github.com/flybey1234/training-app.git
cd training-app
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install openai pydantic python-dotenv
```

### 2. Configure Environment Variables

Create a `.env` file in the root directory:

```env
XAI_API_KEY="your_xai_api_key_here"
GROK_MODEL="grok-4.7"
```

### 3. Generate a Weekly Adaptive Schedule

```bash
python src/grok_scheduler.py
```

Requires a valid `XAI_API_KEY`. The script writes the structured plan to `latest_weekly_plan.json`.

---

## Roadmap (Grok Builders Milestone)

* [x] Core constraint-based weekly workout & localized nutrition planner (`src/grok_scheduler.py`)
* [x] Pydantic structured JSON schema enforcement for xAI Grok API
* [ ] Multimodal hot-pot & home-cooked meal macro estimator via Grok Vision
* [ ] Full MCP server deployment (`src/mcp_server.py`) for real-time Grok Bot check-ins
* [ ] Local llama.cpp pre-sanitizer for PII/health logs
* [ ] Automated wearable GPX/pace log ingestion

---

## Legacy Web App

The repository also contains the original 12-week plan as a static Progressive Web App (`index.html`, `manifest.json`, `sw.js`) — the earlier version of this plan, kept for reference.

---

## License

This project is licensed under the **Apache License 2.0** - see the [LICENSE](LICENSE) file for details.
