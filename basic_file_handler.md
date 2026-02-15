# Basic File Handler Skill

## Instructions for Agent
When you see a new file in `Needs_Action`:

1. Read the file content
2. Check `Company_Handbook.md` rules
3. If action needs approval → create file in `Pending_Approval/`
4. If safe to act → process and move original file to `Done/`
5. Always append a log entry to `Logs/YYYY-MM-DD.md` (create if not exists)

### Example log format:
```text
[HH:MM] Processed <filename>: <brief_action_description>
```
