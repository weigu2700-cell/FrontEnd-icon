"""Filled, original motifs designed for the explorer's 16px rendering."""

def motif(color, bounds, *paths):
    return {'color': color, 'bounds': bounds, 'paths': paths}

ART = {
    'source': motif('#578FDB', (1, 3, 22, 18),
        'M7.5 4.5 1 12l6.5 7.5 2.7-2.5L5.9 12l4.3-5Z',
        'm16.5 4.5-2.7 2.5 4.3 5-4.3 5 2.7 2.5L23 12Z',
        'M12.2 3h3.2l-3.6 18H8.6Z'),
    'app': motif('#7D86D8', (2, 2, 20, 20),
        'M5 2h14a3 3 0 0 1 3 3v2H2V5a3 3 0 0 1 3-3Z',
        'M2 9h6v13H5a3 3 0 0 1-3-3Zm8 0h12v4H10Zm0 6h12v4a3 3 0 0 1-3 3h-9Z'),
    'service': motif('#6D9FED', (2, 2, 20, 20),
        'M5 2h14a3 3 0 0 1 3 3v5H2V5a3 3 0 0 1 3-3Zm.5 3v2h4V5Z',
        'M2 13h20v6a3 3 0 0 1-3 3H5a3 3 0 0 1-3-3Zm3.5 3v2h4v-2Z'),
    'router': motif('#52BFB8', (1, 2, 22, 20),
        'M1 10h7a5 5 0 0 0 5-5V4h-3l5-4 5 4h-3v1a9 9 0 0 1-3.5 7A9 9 0 0 1 17 19v1h3l-5 4-5-4h3v-1a5 5 0 0 0-5-5H1Z'),
    'repository': motif('#64BD9E', (2, 1, 20, 22),
        'M22 5a10 4 0 1 1-20 0 10 4 0 1 1 20 0Z',
        'M2 8.4c2.2 2 5.8 2.9 10 2.9s7.8-.9 10-2.9V13c0 2.4-4.5 4.3-10 4.3S2 15.4 2 13Z',
        'M2 16.2c2.2 2 5.8 3 10 3s7.8-1 10-3v2.6c0 2.3-4.5 4.2-10 4.2S2 21.1 2 18.8Z'),
    'model': motif('#BEA5E2', (1, 1, 22, 22),
        'm12 1 10 5.5L12 12 2 6.5ZM1 9l9.7 5.3V23L1 17.7Zm22 0v8.7L13.3 23v-8.7Z'),
    'schema': motif('#D8B873', (2, 1, 20, 22),
        'M4 1h10l8 8v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V3a2 2 0 0 1 2-2Zm9 2v7h7Zm-7 9v2h11v-2Zm0 5v2h11v-2Z'),
    'agent': motif('#A387EF', (1, 1, 22, 22),
        'M10 5c.6 0 1 .4 1.2 1l1.9 4.9 4.9 1.9c.6.2 1 .6 1 1.2s-.4 1-1 1.2l-4.9 1.9-1.9 4.9c-.2.6-.6 1-1.2 1s-1-.4-1.2-1l-1.9-4.9L2 15.2c-.6-.2-1-.6-1-1.2s.4-1 1-1.2l4.9-1.9L8.8 6c.2-.6.6-1 1.2-1Z',
        'M19 1l1.2 2.8L23 5l-2.8 1.2L19 9l-1.2-2.8L15 5l2.8-1.2Z'),
    'skill': motif('#E5B76F', (2, 1, 20, 22),
        'M6 1h12l4 6v10l-4 6H6l-4-6V7Zm6 4-1.8 5.2L5 12l5.2 1.8L12 19l1.8-5.2L19 12l-5.2-1.8Z'),
    'prompt': motif('#7DC2E7', (1, 2, 22, 20),
        'M5 2h14a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4h-6l-6 4v-4H5a4 4 0 0 1-4-4V6a4 4 0 0 1 4-4Zm1 5v2h12V7Zm0 5v2h8v-2Z'),
    'mcp': motif('#67C8AF', (2, 2, 20, 20),
        'M3 2h8v4h4v5H2V3a1 1 0 0 1 1-1Zm18 20h-8v-4H9v-5h13v8a1 1 0 0 1-1 1Z',
        'M17 3h4v8h-4Zm-14 10h4v8H3Z'),
    'agent-flow': motif('#D99AE1', (1, 2, 22, 20),
        'M2 2h6a1 1 0 0 1 1 1v5h6V3a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-6a1 1 0 0 1-1-1v2h-2v3h2a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h2v-3H9V9a1 1 0 0 1-1 1H2a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1Z'),
}
# The cutout contours run in the opposite direction to their outer paths.
# Router bounds include both filled arrow tips.
ART['router']['bounds'] = (1, 0, 19, 24)

PYTHON_ROLES = {role: ART[role] for role in ('service', 'router', 'repository', 'model', 'schema')}
FOLDERS = {'source': ART['source'], 'app': ART['app'], 'services': ART['service'],
           'router': ART['router'], 'py-router': ART['router'],
           'py-repositories': ART['repository'], 'py-models': ART['model'],
           'py-schemas': ART['schema']}

AGENT_FILES = [
    ('agent', 'agent.md agent.json agent.yaml agent.yml',
     'agents.md claude.md gemini.md copilot-instructions.md .cursorrules agent.py agents.py agent.ts agent.js agent.yaml agent.yml agent.json agent.toml',
     'agent agents .agents .codex .claude .cursor'),
    ('skill', 'skill.md', 'skill.md', 'skills agent_skills agent-skills'),
    ('prompt', 'prompt.md prompt.txt instructions.md',
     'prompt.md prompts.md prompt.py prompts.py prompt.yaml prompts.yaml', 'prompts agent_prompts agent-prompts'),
    ('mcp', 'mcp.json mcp.toml',
     '.mcp.json mcp.json mcp.toml mcp.yaml mcp.yml mcp_server.py mcp_client.py', 'mcp mcp_servers mcp-servers mcp_tools mcp-tools'),
    ('agent-flow', 'langgraph.json', 'langgraph.json langgraph.py crewai.yaml crewai.yml',
     'agent_workflows agent-workflows agent_graphs agent-graphs evals guardrails'),
]

def configure(files, folders, folder_art):
    for name, suffixes, names, aliases in AGENT_FILES:
        art = ART[name]
        files.append(('ai-' + name, art['color'], name, suffixes, names, ''))
        folders.append(('ai-' + name, art['color'], name, aliases))
        folder_art['ai-' + name] = art
    folders.append(('app', ART['app']['color'], 'app', 'app apps'))
    folder_art['app'] = ART['app']

def file_glyph(art, fit):
    body = ''.join(f'<path fill="{art["color"]}" fill-rule="evenodd" d="{p}"/>' for p in art['paths'])
    return '<g data-role="file-glyph" data-safe-box="2 2 20 20">' + fit(body, art['bounds'], (2, 2, 20, 20)) + '</g>'
