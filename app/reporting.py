from pathlib import Path
import csv,json,html

def rows_from_db(c):
 cols=[d[0] for d in c.execute('SELECT * FROM certificates LIMIT 0').description]
 return [dict(zip(cols,r)) for r in c.execute('SELECT * FROM certificates ORDER BY status,days_remaining')]
def write_csv(rows,path):
 p=Path(path); p.parent.mkdir(parents=True,exist_ok=True)
 if not rows: p.write_text(''); return
 with p.open('w',newline='',encoding='utf-8') as f: wr=csv.DictWriter(f,fieldnames=rows[0].keys()); wr.writeheader(); wr.writerows(rows)
def write_json(rows,path): Path(path).write_text(json.dumps(rows,indent=2),encoding='utf-8')
def write_html(rows,path):
 p=Path(path); p.parent.mkdir(parents=True,exist_ok=True); headers=list(rows[0]) if rows else []
 trs=[]
 for r in rows:
  cells=''.join('<td>'+html.escape(str(r[h]))+'</td>' for h in headers); trs.append("<tr class='"+str(r.get('status','')).lower()+"'>"+cells+'</tr>')
 page="""<!doctype html><html><head><meta charset='utf-8'><title>PKI Inventory</title><style>body{font-family:Arial;margin:30px;color:#17202a}table{border-collapse:collapse;width:100%;font-size:12px}th,td{border:1px solid #ccc;padding:7px;text-align:left}th{background:#1f4e78;color:white}.expired{background:#fadbd8}.expiring{background:#fcf3cf}.valid{background:#eafaf1}</style></head><body><h1>Certificate Lifecycle Inventory</h1><p>Synthetic portfolio lab evidence</p><table><thead><tr>"""+''.join('<th>'+html.escape(h)+'</th>' for h in headers)+"""</tr></thead><tbody>"""+''.join(trs)+"""</tbody></table></body></html>"""
 p.write_text(page,encoding='utf-8')
