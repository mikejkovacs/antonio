# Chrome MCP usage patterns

**Type:** project

Practical notes for using `mcp__Claude_in_Chrome__*` tools efficiently — learned from prior session.

## Char-limit workarounds
- `read_page` often hits 50K+ char limits on full Canada.ca pages
- Use `depth=5-8` to constrain output
- Use `ref_id` to focus on specific page elements (after first call returns the tree)
- Best: use `find` tool to locate specific values (dollar amounts, thresholds, dates) directly — most efficient

## Efficiency
- `browser_batch` lets you combine navigate+find in a single call — preferred for verification passes
- Tab IDs and ref IDs reset on each navigation; cache them only within a single page-state

## Session bootstrap
Each new conversation needs:
1. `list_connected_browsers` → get deviceId
2. `select_browser` with that deviceId
3. `tabs_context_mcp` with `createIfEmpty: true` → get tabId for the MCP tab group

If extension isn't connected, pause and ask user to confirm rather than retrying.

## When to use over WebFetch
- Site returns 403 to WebFetch (Canada.ca, some gov sites)
- Need to verify rendered values (JS-loaded thresholds, calculators)
- Multi-page navigation needed within a site

Otherwise WebFetch is faster and cheaper.
