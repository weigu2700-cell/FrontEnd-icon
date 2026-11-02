"""Native VS Code associations for Python backend projects; no runtime scanner."""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
# Role: silhouette, color, singular/plural and framework naming variants.
ROLES={
 'service':('services','#8AB8DC','service services usecase usecases use_case use_cases interactor interactors'),
 'repository':('database','#91C4B8','repository repositories repo repos dao dal persistence'),
 'model':('packages','#C2ACD7','model models entity entities orm table tables'),
 'schema':('types','#D4BA83','schema schemas dto dtos serializer serializers contract contracts'),
 'router':('router','#83BDBE','router routers route routes endpoint endpoints api controller controllers view views viewset viewsets'),
 'dependency':('link','#9AB8D3','dependency dependencies deps container containers provider providers injection'),
 'auth':('auth','#D3A6AA','auth authentication authorization permission permissions security token tokens guard guards'),
 'task':('bolt','#DBC18C','task tasks worker workers job jobs scheduler schedules celery broker consumer consumers producer producers event events handler handlers signal signals'),
 'migration':('layers','#A7C5A1','migration migrations alembic revision revisions'),
 'crud':('clipboard','#9AB9CD','crud query queries command commands unit_of_work uow transaction transactions'),
 'config':('config','#A9B5C8','config configs configuration setting settings constants logging logger loggers'),
 'exception':('shield','#D7AAA0','exception exceptions error errors error_handler exception_handler'),
 'test':('tests','#ACC89B','test tests fixture fixtures factory factories mock mocks'),
 'entry':('terminal','#8EC0C0','main app application asgi wsgi run startup lifespan bootstrap gunicorn uvicorn'),
 'package':('packages','#91ABC9','__init__ __main__'),
 'utility':('utils','#ABB4CE','util utils utility utilities helper helpers validator validators converter converters'),
}
STEMS='user users account accounts auth session token role permission order orders product products item items inventory stock warehouse payment invoice billing customer supplier purchase sales report dashboard notification email message file upload attachment document image media organization tenant team project task job event audit log cache redis db database base async sync sql sqlalchemy http websocket socket api v1 v2 admin public internal health system app application common core domain business search pagination response request result error exception config settings oauth jwt celery s3 storage queue broker category address profile catalog shipment delivery workflow tools tool conversation chat agent'.split()
SPECIAL={'__init__.py':'package','__main__.py':'package','main.py':'entry','app.py':'entry','application.py':'entry','asgi.py':'entry','wsgi.py':'entry','gunicorn.conf.py':'entry','gunicorn_config.py':'entry','alembic.ini':'migration','env.py':'migration','celeryconfig.py':'task','celery_app.py':'task','celery.py':'task','celerybeat-schedule':'task','noxfile.py':'test','fabfile.py':'task','locustfile.py':'test','conftest.py':'test','db.py':'repository','session.py':'repository','database.py':'repository'}

def classify(filename):
    name=Path(filename).name.lower()
    if name in SPECIAL:return SPECIAL[name]
    if not name.endswith(('.py','.pyi')):return None
    stem=name.rsplit('.',1)[0]
    # Specific roles win over broad framework aliases; tests are explicit.
    if stem.startswith(('test_','tests_')) or stem.endswith(('_test','_tests')):return 'test'
    for role,(_,_,aliases) in ROLES.items():
        for alias in sorted(aliases.split(),key=len,reverse=True):
            if stem==alias or stem.endswith(('_'+alias,'.'+alias)) or stem.startswith((alias+'_',alias+'.')):return role
    return None

def associations():
    names={}
    suffixes={}
    for role,(_,_,aliases) in ROLES.items():
        for alias in aliases.split():
            for ext in ['py','pyi']:
                names[alias+'.'+ext]='file-python-'+role
                suffixes[alias+'.'+ext]='file-python-'+role
                # VS Code permits a single parent segment in extension rules.
                suffixes[alias+'/'+ext]='file-python-'+role
                for stem in STEMS:
                    for name in [stem+'_'+alias,alias+'_'+stem]:
                        names[name+'.'+ext]='file-python-'+(classify(name+'.'+ext) or role)
    for stem in STEMS:
        for role in ROLES:
            for name in ['test_'+stem+'_'+role,stem+'_'+role+'_test']:
                names[name+'.py']='file-python-test'
    names.update({name:'file-python-'+role for name,role in SPECIAL.items()})
    local=ROOT/'assets/python-local-names.json'
    if local.exists():
        for name,role in json.loads(local.read_text()).items():
            if role in ROLES and classify(name)==role:names[name]='file-python-'+role
    return names,suffixes

def configure(files,folders,art):
    for role,(symbol,color,_) in ROLES.items():
        files.append(('python-'+role,color,'python-'+role,'','',''))
    # Preserve existing frontend / ERP associations; add only unclaimed names.
    claimed={a.lower() for row in folders for a in row[3].split()}
    for name,source,color,aliases in [
      ('py-repositories','database','#91C4B8','repository repositories repos dao dal persistence'),
      ('py-models','packages','#C2ACD7','orm entities models model'),
      ('py-schemas','types','#D4BA83','schemas schema serializers serializer dtos dto contracts'),
      ('py-router','router','#83BDBE','routers endpoints controllers viewsets'),
      ('py-dependencies','link','#9AB8D3','dependencies deps providers containers injection'),
      ('py-tasks','clock','#DBC18C','tasks workers jobs celery consumers producers events handlers signals'),
      ('py-migrations','layers','#A7C5A1','alembic versions revisions migrations'),
      ('py-core','source','#AAB7D0','core domain domains adapters ports use_cases usecases interactors'),
      ('py-crud','clipboard','#9AB9CD','crud queries commands transactions'),
      ('py-env','lock','#8FC5A9','.venv venv env envs environments virtualenv .env'),
      ('py-cache','build','#929DAA','__pycache__ .pytest_cache .ruff_cache .mypy_cache .tox .nox .hypothesis'),
    ]:
        # Some folder symbols live in SOLID_ART, supplied below by the builder.
        kept=' '.join(a for a in aliases.split() if a.lower() not in claimed)
        if kept:
            art[name]={**art[source],'color':color};folders.append((name,color,name,kept));claimed.update(kept.split())
