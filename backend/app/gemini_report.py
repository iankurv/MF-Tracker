"""Gemini commentary without paid search tools; credentials stay server-side."""
import json
import os
import re
import httpx


def generate(data,prompt,model):
    if not re.fullmatch(r'gemini-[a-zA-Z0-9.-]+',model):raise ValueError('Invalid Gemini model')
    payload={'systemInstruction':{'parts':[{'text':prompt}]},
             'contents':[{'role':'user','parts':[{'text':json.dumps(data,default=str,allow_nan=False)}]}],
             'generationConfig':{'maxOutputTokens':4500}}
    if model.startswith('gemini-3.'):
        payload['generationConfig']['thinkingConfig']={'thinkingLevel':'low'}
    with httpx.Client(timeout=httpx.Timeout(110,connect=10)) as client:
        response=client.post(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',
                             headers={'x-goog-api-key':os.environ['GEMINI_API_KEY']},json=payload)
        response.raise_for_status();result=response.json()
    candidate=(result.get('candidates') or [{}])[0]
    if candidate.get('finishReason')!='STOP':raise ValueError('Incomplete Gemini report')
    parts=[{'text':p['text'],'citations':[]} for p in candidate.get('content',{}).get('parts',[]) if p.get('text') and not p.get('thought')]
    if not parts:raise ValueError('No Gemini report text')
    return parts
