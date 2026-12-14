"""Forge Daylight: light surfaces and dark, role-specific syntax ink."""
from copy import deepcopy
import json

NAME = 'Forge Daylight'
FILE = 'forge-daylight-color-theme.json'
# A white editor framed by a cool slate scale: each surface steps down a
# little in lightness with the same faint blue cast, so panels separate
# without hard gray blocks. Syntax inks keep a distinct hue per role.
P = dict(bg='#FFFFFF', panel='#F6F7F9', chrome='#EEF0F4', white='#FFFFFF',
         line='#E2E5EB', fg='#1F2329', muted='#5A616D', gray='#3A3F47',
         accent='#1F5FD6', selection='#D9E6FC', hover='#ECEFF4',
         current='#F4F6FA', inactive='#E7EAF0', shadow='#1F232914',
         blue='#1251C4', purple='#6C24C9', keyword='#BD172B',
         green='#087127', gold='#895400', orange='#A34800', teal='#006579',
         rose='#B42458', red='#BD172B')
# Claude's own light look: warm cream paper, warm near-black text and a
# terracotta accent. Syntax hues follow Daylight.
CLAUDE_NAME = 'Forge Daylight · Claude'
CLAUDE_FILE = 'forge-daylight-claude-color-theme.json'
CLAUDE = {**P, 'bg': '#FAF9F5', 'panel': '#F4F2EA', 'chrome': '#EDEBE2',
          'line': '#E3E0D5', 'fg': '#1F1E1D', 'muted': '#5E5D59', 'gray': '#3D3D3A',
          'accent': '#C96442', 'selection': '#F3E0D5', 'hover': '#ECE9DF',
          'current': '#F3F1EA', 'inactive': '#E8E5DA', 'shadow': '#1F1E1D14',
          # A touch deeper so the inks keep 6:1 on cream paper.
          'orange': '#9A4400', 'green': '#086B25', 'keyword': '#B8162A', 'red': '#B8162A',
          'overrides': {
              'button.hoverBackground': '#B5583A',
              'editor.selectionHighlightBackground': '#8A836E22',
              'editor.wordHighlightBackground': '#8A836E22',
              'editor.wordHighlightStrongBackground': '#C9644222',
              'editorIndentGuide.activeBackground1': '#B4AFA1',
              'editorBracketMatch.border': '#A39E90',
              'editorUnnecessaryCode.border': '#73726C',
              'gitDecoration.ignoredResourceForeground': '#73726C',
              'disabledForeground': '#73726C',
              'scrollbarSlider.background': '#7A766A28',
              'scrollbarSlider.hoverBackground': '#7A766A48',
              'scrollbarSlider.activeBackground': '#7A766A68',
          }}
DIFF = {
    'diffEditor.insertedLineBackground': '#E8F5EBA0',
    'diffEditor.removedLineBackground': '#FCF0F0A0',
    'diffEditor.insertedTextBackground': '#BCE1C42E',
    'diffEditor.removedTextBackground': '#EBC2C426',
    'diffEditorGutter.insertedLineBackground': '#D7EBDB',
    'diffEditorGutter.removedLineBackground': '#F1D6D8',
}

# Keep the upstream grammar coverage; explicit role rules below disambiguate
# colors that shared the same dark-theme ink (e.g. parameters and numerals).
INK = {'#abb2bf':'gray', '#bfc7d5':'fg', '#ffffff':'fg',
       '#e57c85':'orange', '#e5c07b':'blue', '#c678dd':'keyword',
       '#d19a66':'orange', '#56b6c2':'teal', '#61afef':'purple', '#98c379':'green',
       '#8d95a3':'muted', '#5c6370':'muted', '#7f848e':'muted',
       '#f44747':'red', '#be5046':'red'}


def generate(root, dark, P=P, name=NAME, file=FILE):
    colors = {}
    def paint(keys, color):
        colors.update((key, P.get(color, color)) for key in keys.split())

    paint('foreground editor.foreground sideBar.foreground titleBar.activeForeground statusBar.foreground panelTitle.activeForeground tab.activeForeground list.activeSelectionForeground list.inactiveSelectionForeground list.focusForeground input.foreground dropdown.foreground quickInput.foreground editorHoverWidget.foreground editorSuggestWidget.foreground editorWidget.foreground terminal.foreground menu.foreground notifications.foreground', 'fg')
    paint('descriptionForeground icon.foreground titleBar.inactiveForeground activityBar.inactiveForeground tab.inactiveForeground panelTitle.inactiveForeground editorLineNumber.foreground editorCodeLens.foreground editorInlayHint.foreground', 'muted')
    paint('editor.background editorGutter.background minimap.background breadcrumb.background tab.activeBackground tab.unfocusedActiveBackground tab.activeBorder terminal.background peekViewEditor.background notebook.editorBackground editorStickyScroll.background', 'bg')
    paint('sideBar.background sideBarSectionHeader.background panel.background tab.inactiveBackground tab.unfocusedInactiveBackground editorGroupHeader.tabsBackground editorGroupHeader.noTabsBackground statusBar.background statusBar.noFolderBackground statusBar.debuggingBackground textCodeBlock.background keybindingLabel.background', 'panel')
    paint('titleBar.activeBackground titleBar.inactiveBackground activityBar.background menubar.selectionBackground', 'chrome')
    paint('sideBarTitle.foreground sideBarSectionHeader.foreground breadcrumb.foreground input.placeholderForeground statusBar.debuggingForeground keybindingLabel.foreground', 'muted')
    paint('widget.shadow', 'shadow')
    paint('sideBarSectionHeader.border keybindingLabel.border keybindingLabel.bottomBorder checkbox.border editorRuler.foreground', 'line')
    paint('input.background dropdown.background quickInput.background editorWidget.background editorHoverWidget.background editorSuggestWidget.background menu.background notifications.background peekViewResult.background', 'white')
    paint('sideBar.border panel.border titleBar.border statusBar.border activityBar.border editorGroup.border tab.border editorGroupHeader.tabsBorder editorWidget.border editorHoverWidget.border editorSuggestWidget.border input.border dropdown.border menu.border notifications.border widget.border', 'line')
    paint('editor.selectionBackground list.activeSelectionBackground list.focusBackground quickInputList.focusBackground selection.background menu.selectionBackground editorSuggestWidget.selectedBackground', 'selection')
    paint('list.hoverBackground tab.hoverBackground toolbar.hoverBackground editorInlayHint.background', 'hover')
    paint('list.inactiveSelectionBackground', 'inactive')
    paint('editor.lineHighlightBackground', 'current')
    paint('focusBorder editorCursor.foreground textLink.foreground textLink.activeForeground list.highlightForeground editorSuggestWidget.highlightForeground activityBar.foreground activityBar.activeBorder tab.activeBorderTop panelTitle.activeBorder progressBar.background', 'accent')
    paint('button.background badge.background activityBarBadge.background statusBarItem.remoteBackground', 'accent')
    paint('button.foreground badge.foreground activityBarBadge.foreground statusBarItem.remoteForeground', 'white')
    paint('button.hoverBackground', '#1A50B5')
    paint('button.secondaryBackground', 'chrome')
    paint('button.secondaryForeground', 'fg')
    paint('button.secondaryHoverBackground', 'inactive')
    paint('editor.inactiveSelectionBackground', 'inactive')
    paint('editor.selectionHighlightBackground editor.wordHighlightBackground', '#5A6E9622')
    paint('editor.wordHighlightStrongBackground', '#1251C422')
    paint('editor.findMatchBackground', '#EADCB8')
    paint('editor.findMatchHighlightBackground', '#D7BC7680')
    paint('editorIndentGuide.background1 editorWhitespace.foreground', 'line')
    paint('editorIndentGuide.activeBackground1', '#A4ABB8')
    paint('editorBracketMatch.background', 'inactive')
    paint('editorBracketMatch.border', '#97A0AE')
    paint('editorLineNumber.activeForeground', 'fg')
    # Keep the unused-symbol hint without applying VS Code's light-theme 47%
    # opacity to its glyphs. The diagnostic remains visible as an underline.
    paint('editorUnnecessaryCode.opacity', '#000000FF')
    paint('editorUnnecessaryCode.border', '#6B7280')
    paint('editorError.foreground errorForeground gitDecoration.deletedResourceForeground editorGutter.deletedBackground', 'red')
    paint('editorWarning.foreground', 'gold')
    paint('editorInfo.foreground gitDecoration.modifiedResourceForeground editorGutter.modifiedBackground', 'blue')
    paint('editorHint.foreground', 'teal')
    paint('gitDecoration.addedResourceForeground gitDecoration.untrackedResourceForeground editorGutter.addedBackground', 'green')
    paint('gitDecoration.ignoredResourceForeground disabledForeground', '#6B7280')
    colors.update(DIFF)
    colors.update(P.get('overrides', {}))
    paint('scrollbar.shadow', '#00000000')
    paint('scrollbarSlider.background', '#5A6E9628')
    paint('scrollbarSlider.hoverBackground', '#5A6E9648')
    paint('scrollbarSlider.activeBackground', '#5A6E9668')
    for i, role in enumerate(('blue','purple','teal','blue','purple','teal'), 1):
        paint(f'editorBracketHighlight.foreground{i}', role)
    paint('editorBracketHighlight.unexpectedBracket.foreground', 'red')
    for key,role in dict(Black='fg',Red='red',Green='green',Yellow='gold',Blue='blue',
                         Magenta='purple',Cyan='teal',White='muted',BrightBlack='muted',
                         BrightRed='rose',BrightGreen='green',BrightYellow='orange',
                         BrightBlue='accent',BrightMagenta='purple',BrightCyan='teal',BrightWhite='fg').items():
        paint('terminal.ansi'+key, role)

    def translate(settings):
        if 'foreground' in settings:
            settings['foreground'] = P[INK[settings['foreground'].lower()]]
    tokens = deepcopy(dark['tokenColors'])
    for token in tokens:
        translate(token['settings'])
    semantic = deepcopy(dark['semanticTokenColors'])
    for settings in semantic.values():
        translate(settings)
    def rule(name, role, scopes):
        tokens.append({'name':name, 'scope':scopes.split(),
                       'settings':{'foreground':P[role], 'fontStyle':''}})

    rule('Review keywords', 'keyword', 'keyword.control storage.type storage.modifier')
    # The generic call container also encloses arguments in MagicPython.
    rule('Review callables', 'purple', 'entity.name.function support.function')
    rule('Review bindings', 'orange', 'variable.other.readwrite variable.other.constant variable.other.object')
    rule('Review neutral symbols', 'gray', 'variable.parameter variable.parameter.function variable.other.property variable.other.object.property variable.other.constant.property variable.other.constant.object.property variable.object.property meta.object-literal.key punctuation storage.type.function.arrow')
    rule('Review literals', 'blue', 'constant.language.boolean constant.language.null constant.language.undefined constant.numeric')
    # Built-in JS/TS grammar uses qualified scopes; keep them ahead of the
    # inherited scopes of equal specificity and of Pylance/TS semantic tokens.
    for lang in ('js','ts','jsx','tsx'):
        rule('Review JS/TS bindings', 'orange', ' '.join(f'{s}.{lang}' for s in
             ('variable.other.readwrite','variable.other.constant','variable.other.object','variable.other.constant.object')))
        rule('Review JS/TS properties', 'gray', ' '.join(f'{s}.{lang}' for s in
             ('variable.parameter','variable.other.property','variable.other.object.property','variable.other.constant.property','variable.other.constant.object.property','variable.object.property','meta.object-literal.key')))
    for token, role in {
        'function':'purple','method':'purple','function.defaultLibrary':'purple',
        'method.defaultLibrary':'purple','magicFunction':'purple','keyword':'keyword',
        'variable':'orange','variable.readonly':'orange','variable.defaultLibrary':'orange',
        'variable.constant':'orange','parameter':'gray','property':'gray',
        'property.readonly':'gray','string':'green','number':'blue','operator':'gray',
        'boolean':'blue','decorator':'purple','function.defaultLibrary:python':'purple',
        'method.defaultLibrary:python':'purple',
        'parameter.label:dart':'gray',
    }.items():
        semantic[token]={'foreground':P[role]}
    # Python keeps everyday names in ink rather than coloring entire member
    # chains orange. Preserve the reference look for JavaScript/TypeScript.
    rule('Python types', 'blue', 'entity.name.type.class.python support.type.python support.type.exception.python support.type.metaclass.python')
    rule('Python constants', 'blue', 'constant.language.python')
    rule('Python logical keywords', 'keyword', 'keyword.operator.logical.python')
    rule('Python parameter labels', 'gray', 'variable.parameter.function.language.python variable.parameter.function-call.python')
    rule('Python members', 'gray', 'meta.attribute.python')
    rule('Python callable names', 'purple', 'entity.name.function.python support.function.builtin.python support.function.magic.python meta.function-call.generic.python')
    for token, role in {
        'variable':'fg', 'variable.readonly':'fg', 'variable.constant':'fg',
        'variable.defaultLibrary':'blue', 'property':'gray',
        'property.readonly':'gray', 'type':'blue', 'class':'blue',
        'interface':'blue', 'typeAlias':'blue', 'enum':'blue',
    }.items():
        semantic[token+':python']={'foreground':P[role]}
    theme = dict(name=name, type='light', colors=colors, tokenColors=tokens,
                 semanticHighlighting=True, semanticTokenColors=semantic)
    (root/'themes'/file).write_text(json.dumps(theme, ensure_ascii=False, indent=2)+'\n')
    return theme
