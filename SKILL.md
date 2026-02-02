---
name: openclaw-readme-skill
description: Automatically updates the OpenClaw Agent Manual (README.md) with current status, installed skills, and available skills.
metadata:
  {
    "openclaw": { "emoji": "📖", "requires": { "bins": ["python"] } },
  }
---

# OpenClaw Readme Skill

This skill keeps your `README.md` up to date with the latest status of your OpenClaw agent.

## Usage

To update your manual, simply ask:
> "Update my readme."
> "Refresh the agent manual."

## How it Works

It runs a Python script (`update_readme.py`) that:
1.  Checks the status of key components (Brain, Body, Hands, Eyes, Ears).
2.  Scans the `skills` directory to see what is available vs. installed.
3.  Regenerates the `README.md` file with the latest information.

## Configuration

No special configuration is required. It assumes your skills are located in `C:\Users\User\AppData\Roaming\npm\node_modules\openclaw\skills` (or equivalent on your system).
