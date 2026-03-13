# Session 6 — MCPs (Model Context Protocol)

## What Are MCPs?

Plugins that let Claude Code talk to external tools — Notion, Gmail, Calendar, databases, browsers.

Claude Code reads/writes to your tools through MCP servers configured in settings.

## Available MCPs for This Session

| MCP | What Claude can do |
|-----|-------------------|
| Notion | Read pages, create pages, update databases |
| Gmail | Read emails, draft emails, send emails |
| Google Calendar | Check availability, create events |

## Setup

Settings file will be pre-configured. You just need to authorize when prompted.

## Example Commands to Try

- "Pull the project page for [client] from Notion and summarize the current status"
- "Draft a follow-up email to [prospect] based on our last conversation about [topic]"
- "Check my calendar for next week and find 3 open slots for a 30-min client call"

## Combining MCP + Skill

- "Run /icp-builder for [client], then push the result to their Notion page"
- "Run /experiment-brief, then draft an email to the client proposing this experiment"

## Important

MCPs need authorization on first use. Claude will ask for permission before reading/writing to any tool.
