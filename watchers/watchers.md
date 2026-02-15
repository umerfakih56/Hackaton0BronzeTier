# Watchers Documentation

## Overview
This document describes the automated watchers running in the background to assist with file management and automation.

## Filesystem Watcher
**Script:** `watchers/filesystem_watcher.py`
**Purpose:** Monitors the `Needs_Action` directory for new or modified Markdown files.
**Dependencies:** `watchdog`

### How to Run
```bash
python watchers/filesystem_watcher.py Needs_Action
```

### Supported Events
- **File Creation:** Detects new files and logs the event.
- **File Modification:** Detects changes to existing files and logs the event.

## Future Watchers (Planned)
- Email Watcher
- Calendar Watcher
- Task Watcher
