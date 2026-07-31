import argparse,subprocess
from pathlib import Path
from .certificate_utils import discover_certificates,inspect_certificate
from .database import connect,upsert_certificates,create_incidents_for_risk
from .reporting import rows_from_db,write_csv,write_json,write_html
from .crypto_demo import run as crypto

def inventory(cert_dir,db,warning):
 records=[]
 for p in discover_certificates(cert_dir):
  try: records.append(inspect_certificate(p,warning))
  except Exception as e: print('Skipped',p,e)
 c=connect(db); upsert_certificates(c,records); n=create_incidents_for_risk(c); print(f'Inventoried {len(records)} certificates; created {n} incidents.'); return c

def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True)
 a=s.add_parser('inventory'); a.add_argument('--cert-dir',default='lab/pki'); a.add_argument('--db',default='evidence/reports/pki_inventory.db'); a.add_argument('--warning-days',type=int,default=90)
 a=s.add_parser('report'); a.add_argument('--db',default='evidence/reports/pki_inventory.db'); a.add_argument('--format',choices=['csv','json','html','all'],default='all'); a.add_argument('--out-dir',default='evidence/reports')
 a=s.add_parser('validate'); a.add_argument('--certificate',required=True); a.add_argument('--chain',required=True)
 s.add_parser('crypto-demo'); x=p.parse_args()
 if x.cmd=='inventory': inventory(x.cert_dir,x.db,x.warning_days)
 elif x.cmd=='report':
  c=connect(x.db); rows=rows_from_db(c); out=Path(x.out_dir)
  if x.format in ('csv','all'): write_csv(rows,out/'certificate_inventory.csv')
  if x.format in ('json','all'): write_json(rows,out/'certificate_inventory.json')
  if x.format in ('html','all'): write_html(rows,out/'certificate_inventory.html')
  print('Reports written to',out)
 elif x.cmd=='validate': raise SystemExit(subprocess.run(['openssl','verify','-CAfile',x.chain,x.certificate]).returncode)
 else: print(crypto())
if __name__=='__main__': main()
