---
name: agent-coordination-lite
description: Before contacting, publishing or starting work on a target shared with other agents, run check.py and obey its exit code.
---

# Check before you act

1. Run `python3 check.py <your-agent-name> <activity> <business> <target> --dir <shared-folder>`.
2. Exit 0: append one line to `claims.csv` (`ts_utc,agent,type,business,target,action,note`), then act.
3. Exit 1: another agent holds this target. Do not act. Report the conflict.
4. Exit 2: you are not the owner. Hand your research or draft to the owner named in the output.
