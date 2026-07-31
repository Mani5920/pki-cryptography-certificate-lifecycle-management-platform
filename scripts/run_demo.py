from pathlib import Path
import subprocess,sys,json,sqlite3
ROOT=Path(__file__).resolve().parents[1]
def run(a): print('\n==>',' '.join(a)); subprocess.run(a,cwd=ROOT,check=True)
def main():
 run([sys.executable,'scripts/bootstrap_pki.py']); run([sys.executable,'-m','app.cli','inventory','--cert-dir','lab/pki']); run([sys.executable,'-m','app.cli','report','--format','all']); run([sys.executable,'-m','app.cli','crypto-demo']); run(['openssl','verify','-CAfile','lab/pki/ca-chain.pem','lab/pki/certs/web-server.crt'])
 c=sqlite3.connect(ROOT/'evidence/reports/pki_inventory.db'); summary={'certificates':c.execute('select count(*) from certificates').fetchone()[0],'incidents':c.execute('select count(*) from incidents').fetchone()[0],'chain_validation':'PASS'}; (ROOT/'evidence/reports/demo_summary.json').write_text(json.dumps(summary,indent=2)); print('\nDemo completed. Open evidence/reports/certificate_inventory.html')
if __name__=='__main__': main()
