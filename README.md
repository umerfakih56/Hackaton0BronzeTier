# Personal AI Employee – Hackathon 0 (Bronze Tier)

## Project Overview
Local-first autonomous AI agent using Obsidian vault + file watchers + LLM agent (Gemini via Antigravity).

Goal: Bronze tier – basic vault structure, file system watcher, agent file read/write.

## Current Features (Bronze)
- Folder structure: Inbox, Needs_Action, Done, Plans, Logs, Pending_Approval
- Dashboard.md + Company_Handbook.md
- filesystem_watcher.py – monitors Needs_Action for new/changed .md files
- Agent can read vault files and create new ones (e.g. TEST_BRONZE.md)

## How to Run Watcher
```bash
python filesystem_watcher.py Needs_Action
```
