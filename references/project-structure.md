# Project Structure

This repo is a standalone Claude Code hub you run *from*, kept alongside your projects rather than copied into each one (see [README.md](../README.md)). You mine lessons here, and `/optimise` reaches out to improve your *other* projects' `.claude/` setups in place. (Copying the repo into a project's own `.claude/` is the advanced/plugin exception, see the README's "Using it inside another project" section.)

```
claudex-setup/
  AGENTS.md                 # the rules Claude Code and Codex share for this repo (Codex reads it directly)
  CLAUDE.md                 # imports AGENTS.md, then the Claude Code only rules
  IMPLEMENT.md              # optional third-party tools to install into the hub or a target project (GSD, Ralph)
  README.md                 # how to run the hub (and the advanced copy-into-.claude path)
  USER_GUIDE.md             # day-to-day operation
  CHANGELOG.md              # user-facing changes, Keep a Changelog format
  CONTRIBUTING.md           # ground rules for adding commands, agents, hooks, skills and lessons
  SECURITY.md               # permission model, hooks, data handling, how to report an issue
  settings.json             # shared Claude Code settings (hooks, permissions)
  settings.local.json       # machine-local settings (not portable)
  settings.local.json.example  # template to copy to settings.local.json
  .mcp.json.example         # project MCP servers (context7, github, atlassian) to copy to .mcp.json
  package.json              # JS deps for hooks
  pyproject.toml / uv.lock  # Python deps for scripts/ (youtube-transcript-api)

  .claude-plugin/           # plugin manifest (plugin.json), the auto-updating commands/agents/skills path
  .github/                  # the validate workflow (CI) and the README banner images
  .claude/commands/         # slash commands (/extract-lessons, /optimise, /weekly-update, ...)
  agents/                   # custom subagent definitions (backend-dev, frontend-dev, qa,
                            #   code-reviewer, code-simplifier, pr-test-analyzer)
  hooks/                    # lifecycle hook scripts (auto-format, security reminder,
                            #   block-destructive-push, gsd-* hooks written by the GSD installer)
  skills/                   # locally-tuned skills (claude-md-improver, frontend-design,
                            #   session-handoff)
  references/               # detail docs AGENTS.md points to (integrations, this file)

  .codex/                   # Codex project config: agents/ (generated from agents/) and hooks.json
  .agents/skills/           # Codex skills generated from .claude/commands/
  codex/skills/             # Codex skills generated from the user-scope commands
                            #   (changelog-*, claude-loop, codex-loop, quiz-me, ...)

  docs/                     # demo.gif shown in the README
  scripts/                  # the transcript pipeline, library helpers and checks
                            #   update_urls.py, fetch_transcripts.py, run_pipeline.py,
                            #   install_scheduled_task.ps1, run-hidden.js (scheduled fetch)
                            #   lessons.py, discoveries.py (search, quote checks, catalogue merge)
                            #   build_codex_skills.py (writes .agents/skills, .codex/agents, codex/skills)
                            #   validate-artifacts.py, publish.sh (checks and the public mirror)
                            #   ralph-stop-hook.sh, setup-ralph-loop.sh
  tests/                    # pytest for the hooks and scripts
  evals/                    # behavioural eval cases for the shipped agents and skills

  transcripts/              # fetched YouTube transcripts, one folder per creator
                            #   urls.txt (source list), index.md (manifest),
                            #   no-transcript-available.md (skip ledger)
  lessons/                  # mined lessons, one file per lesson under <category>/
                            #   INDEX.md (active-lesson index), .processed.json (dedup)
  discoveries/              # tools, repos and uses mined by /discover (private, not published)
                            #   INDEX.md (the catalogue), .processed.json (mined transcripts)

  projects/                 # per-project improvement notes (one folder per tracked project)
                            #   multi-tool projects nest per-tool sub-areas (claude-code/,
                            #   claude-design/, codex/); /optimise --design and --codex target those
                            #   habits.md (root) = general keyboard habits that hold in any repo;
                            #   an area's own habits.md = the project-specific ones
```

Third-party tooling (GSD, Ralph) is installed separately, see [IMPLEMENT.md](../IMPLEMENT.md). Its generated files (`get-shit-done/`, `gsd-file-manifest.json`) stay uncommitted.
