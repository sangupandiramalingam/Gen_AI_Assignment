"""Generate Gemini predictions from the exact saved RAG prompts and evidence.

Use after `python rag.py --retrieve-only`, or after privately restoring the
review bundle. The same generateContent configuration as rag.py is used.
Gold labels are not included in the requests. Credentials are loaded from
GEMINI_API_KEY (or local .env), never saved with outputs.
"""
import argparse
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / 'rag_results'
MODEL = 'gemini-3.5-flash-lite'
TYPES = ['contradictory_results','methodological_disagreement','replication_failure',
         'definition_scope_mismatch','effect_size_disagreement','outdated_information']
ID_RE = re.compile(r'\bP[123]-[AB]-p\d{3}-c\d{3}\b')

def generate(prompt, key, model):
    from google import genai
    from google.genai import types

    client = genai.Client(
        api_key=key,
        http_options=types.HttpOptions(timeout=300000)
    )

    start = time.monotonic()

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.0,
            response_mime_type="application/json"
        )
    )

    prediction = json.loads(response.text)

    usage = (
        response.usage_metadata.model_dump(mode="json")
        if response.usage_metadata else {}
    )

    return (
        prediction,
        usage,
        response.model_version or model,
        round(time.monotonic() - start, 2)
    )


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--setting',choices=['baseline','improved','focused'])
    parser.add_argument('--pair',type=int,choices=[1,2,3])
    parser.add_argument('--force',action='store_true')
    args=parser.parse_args()
    load_dotenv(ROOT/'.env')
    key=os.environ.get('GEMINI_API_KEY')
    if not key:raise RuntimeError('Set GEMINI_API_KEY in environment or local .env')
    manifest=json.loads((RESULTS/'manifest.json').read_text(encoding='utf-8'))
    corpus_id=manifest['corpus_and_code_id']; run=ROOT/'rag_runs'/corpus_id
    for setting in ([args.setting] if args.setting else ['baseline','improved','focused']):
        for pair in ([args.pair] if args.pair else [1,2,3]):
            stem=f'pair_{pair}_{setting}'; out=RESULTS/f'{stem}.json'
            prompt=(run/f'{stem}_prompt.txt').read_text(encoding='utf-8')
            digest=hashlib.sha256(prompt.encode()).hexdigest()
            if out.exists() and not args.force:
                old=json.loads(out.read_text(encoding='utf-8'))
                if old.get('model')==MODEL and old.get('prompt_sha256')==digest and old.get('corpus_and_code_id')==corpus_id:
                    print('Already completed:',stem,flush=True);continue
                raise RuntimeError(f'Archive old result before rerunning: {stem}')
            evidence=json.loads((run/f'{stem}_evidence.json').read_text(encoding='utf-8'))
            passed={r['id'] for rows in evidence.values() for r in rows}
            print('Generating',stem,'with',len(passed),'passages',flush=True)
            prediction,usage,version,elapsed=generate(prompt,key,MODEL)
            citations=ID_RE.findall(prediction['explanation'])
            record={**prediction,'model':MODEL,'model_version':version,'temperature':0.0,'pair':pair,'setting':setting,
                    'prompt_sha256':digest,'corpus_and_code_id':corpus_id,'cited_ids':citations,
                    'unknown_citation_ids':sorted(set(citations)-passed),'usage':usage,'elapsed_seconds':elapsed}
            tmp=out.with_suffix('.tmp');tmp.write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');tmp.replace(out)
            print('Saved',stem,prediction['conflict_type'],f'{elapsed}s',flush=True)


if __name__=='__main__':main()
