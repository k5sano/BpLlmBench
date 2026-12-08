# SWE-bench Verified: 10-case handoff for Mac Codex

This is the same ordered 10-case subset used in the Windows Claude Code benchmark.
cases.json lists the source repositories and base commits. prompts/ contains the
exact prompt per case. The handoff includes no gold patches, hidden tests or hints.

## Run on Mac
1. Extract the archive and run python3 prepare.py from the extracted directory.
   Git and network access to GitHub are required for this setup step.
2. In one new Codex session per case, open work/<instance_id> as the working
   directory and give the matching text from prompts/<instance_id>.txt as the
   task. Set a 180-second limit per case. Keep any edits made by the cutoff and
   record elapsed time and timeouts. Do not give the solving session access to
   internet lookups, other case worktrees, or the scoring data.
3. Leave edits uncommitted. If a fix adds a production source file, stage it
   before collecting patches so it is included in git diff HEAD.
4. Run python3 collect.py and transfer predictions.jsonl back to the Windows
   scoring environment. It contains one row per case, including empty patches
   where no changes were made. Send timing data separately.

Source dataset: https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified
Windows dataset revision: c104f840cc67f8b6eec6f759ebc8b2693d585d4a
