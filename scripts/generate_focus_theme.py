"""Small, explicit refinements of the bundled MIT One Dark Pro baseline.

The upstream 275 TextMate rules and language-specific semantic overrides are
retained. Changes below are additive and inspectable; no global desaturation.
"""
import json,copy
P={'bg':'#282C34','panel':'#21252B','raised':'#2C313A','border':'#3B4250','fg':'#BFC7D5','muted':'#8D95A3','punct':'#ABB2BF','blue':'#61AFEF','purple':'#C678DD','green':'#98C379','gold':'#E5C07B','orange':'#D19A66','cyan':'#56B6C2','red':'#E57C85'}

def generate(root):
    theme=copy.deepcopy(json.loads((root/'assets/upstream/OneDark-Pro.json').read_text()))
    theme['name']='Forge One Dark Refined'
    c=theme['colors']
    for key,color in {
      'editor.background':P['bg'],'editor.foreground':P['fg'],
      'editorHoverWidget.background':P['bg'],'editorHoverWidget.foreground':P['fg'],
      'editorHoverWidget.border':P['border'],'editorSuggestWidget.background':P['bg'],
      'editorSuggestWidget.foreground':P['fg'],'editorSuggestWidget.border':P['border'],
      'editorWidget.background':P['bg'],'editorWidget.border':P['border'],
      'editor.selectionBackground':'#3E506A','editor.inactiveSelectionBackground':'#354051',
      'editor.selectionHighlightBackground':'#465B7744','editor.wordHighlightBackground':'#465B7744',
      'editor.wordHighlightStrongBackground':'#58759A55','editor.lineHighlightBackground':'#2D333D',
      'editorLineNumber.foreground':'#737E90','editorLineNumber.activeForeground':'#C5CCDA',
      'editorWhitespace.foreground':'#3C4452','editorIndentGuide.background1':'#3C4452',
      'editorIndentGuide.activeBackground1':'#65748D',
      'editorInlayHint.foreground':P['muted'],'editorCodeLens.foreground':P['muted'],
      'editorBracketMatch.background':'#48597866','editorBracketMatch.border':'#7D9BC5',
    }.items():c[key]=color
    # A small lift to the original red keeps field names clear on #282C34.
    for t in theme['tokenColors']:
        if t.get('settings',{}).get('foreground','').lower()=='#e06c75':
            t['settings']['foreground']=P['red']
    # Raise comment contrast without promoting comments to ordinary code.
    for t in theme['tokenColors']:
        scopes=t.get('scope',[])
        scopes=' '.join(scopes) if isinstance(scopes,list) else scopes
        if 'comment' in scopes:
            t['settings']['foreground']=P['muted']
            t['settings']['fontStyle']=''
    theme['tokenColors'].append({'name':'Readable code base','scope':['variable.other.readwrite.python','variable.other.object.python'],'settings':{'foreground':P['fg']}})
    sem=theme.setdefault('semanticTokenColors',{})
    # Keep One Dark Pro's semantic colors for other languages. Pylance roles
    # explicitly restore the saturated One Dark palette for Python references.
    roles={'namespace':'gold','type':'gold','class':'gold','interface':'gold','enum':'gold','struct':'gold','typeParameter':'gold',
      'function':'blue','method':'blue','parameter':'orange','variable':'fg','property':'red',
      'enumMember':'cyan','decorator':'cyan','keyword':'purple','string':'green','number':'orange','comment':'muted',
      'selfParameter':'muted','clsParameter':'muted','magicFunction':'blue','typeAlias':'gold','module':'gold'}
    # Cross-language enum references stay visible; Python-specific modifiers
    # avoid collapsing model properties or constants into normal variables.
    for role,color in roles.items():sem[role]={'foreground':P[color]}
    for role,color in {'variable.readonly:python':'gold','property.readonly:python':'gold','variable.defaultLibrary:python':'cyan','function.defaultLibrary:python':'blue','method.defaultLibrary:python':'blue'}.items():sem[role]={'foreground':P[color]}
    theme['semanticHighlighting']=True
    (root/'themes/forge-one-dark-refined-color-theme.json').write_text(json.dumps(theme,ensure_ascii=False,indent=2)+'\n')
    return theme
