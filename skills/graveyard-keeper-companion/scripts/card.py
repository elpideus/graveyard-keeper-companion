"""Build a picture recipe card with icons embedded (works where outside images are blocked).
Usage: python card.py out.html "Life extract" "Distillation cube" "Heart:2-3" "Maggot:1-2"
"""
import json,sys,os,html,glob
icons={}
for f in glob.glob(os.path.join(glob.escape(os.path.dirname(os.path.abspath(__file__))),'..','assets','icons-*.json')):
    icons.update(json.load(open(f,encoding='utf-8')))
low={k.lower():v for k,v in icons.items()}
def row(name,qty='',size=48):
    b=low.get(name.lower())
    img=f'<img src="data:image/png;base64,{b}" width="{size}" height="{size}" alt="">' if b else ''
    return f'<div class="r">{img}<b>{html.escape(name)}</b><span>{html.escape(qty)}</span></div>'
out,result,station,*parts=sys.argv[1:]
body=row(result,'',64)+f'<p>🔨 {html.escape(station)}</p>'+''.join(row(*p.rsplit(':',1)) for p in parts)
open(out,'w',encoding='utf-8').write('<!doctype html><meta charset="utf-8"><style>body{font:18px system-ui;background:#1e1b18;color:#f2e9d8;padding:16px}.r{display:flex;align-items:center;gap:12px;margin:8px 0}img{image-rendering:pixelated;object-fit:contain}</style>'+body)
