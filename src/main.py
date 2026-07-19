import argparse, json, hashlib, datetime
def badge(title, media, ai_used, edits):
    payload={'title':title,'media':media,'ai_used':ai_used,'edits':edits,'generated_at':datetime.datetime.utcnow().isoformat(timespec='seconds')+'Z'}
    payload['disclosure_id']=hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()[:16]
    payload['label']='AI-assisted media disclosed' if ai_used else 'No AI media edits declared'
    return payload
def main(argv=None):
    p=argparse.ArgumentParser(description='Create disclosure badges for AI-assisted listing media')
    p.add_argument('--title',required=True); p.add_argument('--media',action='append',default=[]); p.add_argument('--ai-used',action='store_true'); p.add_argument('--edit',action='append',default=[])
    p.add_argument('--format',choices=['json','markdown'],default='markdown')
    a=p.parse_args(argv); b=badge(a.title,a.media,a.ai_used,a.edit)
    if a.format=='json': print(json.dumps(b,indent=2)); return
    print(f"# {b['label']}\n\nListing: {b['title']}\nDisclosure ID: `{b['disclosure_id']}`\n")
    for e in b['edits']: print(f'- AI edit: {e}')
    for m in b['media']: print(f'- Media: {m}')
if __name__=='__main__': main()
