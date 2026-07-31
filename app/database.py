import sqlite3
from pathlib import Path
SCHEMA="""
CREATE TABLE IF NOT EXISTS certificates(sha256_fingerprint TEXT PRIMARY KEY,path TEXT,common_name TEXT,issuer TEXT,serial_number TEXT,not_before TEXT,not_after TEXT,days_remaining INTEGER,signature_algorithm TEXT,public_key_algorithm TEXT,key_size INTEGER,san TEXT,is_ca INTEGER,status TEXT,last_scanned_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS incidents(incident_id INTEGER PRIMARY KEY AUTOINCREMENT,severity TEXT,category TEXT,title TEXT,certificate_fingerprint TEXT,status TEXT DEFAULT 'OPEN',created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS audit_events(event_id INTEGER PRIMARY KEY AUTOINCREMENT,event_type TEXT,actor TEXT,target TEXT,result TEXT,event_time TEXT DEFAULT CURRENT_TIMESTAMP);
"""
def connect(path):
 p=Path(path) if path!=':memory:' else None
 if p: p.parent.mkdir(parents=True,exist_ok=True)
 c=sqlite3.connect(path); c.executescript(SCHEMA); return c
def upsert_certificates(c,records):
 sql='INSERT OR REPLACE INTO certificates(sha256_fingerprint,path,common_name,issuer,serial_number,not_before,not_after,days_remaining,signature_algorithm,public_key_algorithm,key_size,san,is_ca,status) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)'
 for r in records: c.execute(sql,(r.sha256_fingerprint,r.path,r.common_name,r.issuer,r.serial_number,r.not_before,r.not_after,r.days_remaining,r.signature_algorithm,r.public_key_algorithm,r.key_size,r.san,int(r.is_ca),r.status))
 c.commit()
def create_incidents_for_risk(c):
 created=0
 for fp,cn,status,days,sig,key_size in c.execute('SELECT sha256_fingerprint,common_name,status,days_remaining,signature_algorithm,key_size FROM certificates'):
  reason=severity=None
  if status=='EXPIRED': reason,severity=f'Certificate {cn} is expired','CRITICAL'
  elif status=='EXPIRING': reason,severity=f'Certificate {cn} expires in {days} days','HIGH'
  elif sig and sig.lower() in ('sha1','md5'): reason,severity=f'Certificate {cn} uses weak hash {sig}','HIGH'
  elif key_size and key_size<2048: reason,severity=f'Certificate {cn} has weak key size {key_size}','HIGH'
  if reason and not c.execute("SELECT 1 FROM incidents WHERE certificate_fingerprint=? AND title=? AND status='OPEN'",(fp,reason)).fetchone():
   c.execute('INSERT INTO incidents(severity,category,title,certificate_fingerprint) VALUES(?,?,?,?)',(severity,'CERTIFICATE',reason,fp)); created+=1
 c.commit(); return created
