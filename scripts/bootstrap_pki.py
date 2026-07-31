from pathlib import Path
import subprocess,shutil
ROOT=Path(__file__).resolve().parents[1]; LAB=ROOT/'lab/pki'
def run(cmd): print('+',' '.join(map(str,cmd))); subprocess.run(list(map(str,cmd)),cwd=ROOT,check=True)
def dirs():
 for ca in ('root','issuing'):
  for sub in ('certs','crl','csr','newcerts','private'): (LAB/ca/sub).mkdir(parents=True,exist_ok=True)
  (LAB/ca/'index.txt').touch(); (LAB/ca/'serial').write_text('1000\n')
 (LAB/'issuing/crlnumber').write_text('1000\n'); (LAB/'certs').mkdir(parents=True); (LAB/'private').mkdir(parents=True)
def issue(name,ext,sans=None,ecc=False):
 key=LAB/f'private/{name}.key'; csr=LAB/f'{name}.csr'; crt=LAB/f'certs/{name}.crt'
 run(['openssl','genpkey','-algorithm','EC','-pkeyopt','ec_paramgen_curve:P-256','-out',key] if ecc else ['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:2048','-out',key])
 cmd=['openssl','req','-new','-key',key,'-subj',f'/C=GB/O=Mani Portfolio Security Lab/OU=Platform Security/CN={name}','-out',csr]
 if sans: cmd+=['-addext','subjectAltName='+','.join(sans)]
 run(cmd); run(['openssl','ca','-batch','-config','openssl/issuing-ca.cnf','-extensions',ext,'-days','397','-notext','-md','sha256','-in',csr,'-out',crt])
def main():
 if not shutil.which('openssl'): raise RuntimeError('OpenSSL not found; install it or use Docker.')
 if LAB.exists(): shutil.rmtree(LAB)
 dirs(); run(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:4096','-out',LAB/'root/private/root-ca.key']); run(['openssl','req','-config','openssl/root-ca.cnf','-key',LAB/'root/private/root-ca.key','-new','-x509','-days','3650','-sha256','-out',LAB/'root/certs/root-ca.crt'])
 run(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:3072','-out',LAB/'issuing/private/issuing-ca.key']); run(['openssl','req','-config','openssl/issuing-ca.cnf','-new','-sha256','-key',LAB/'issuing/private/issuing-ca.key','-out',LAB/'issuing/csr/issuing-ca.csr']); run(['openssl','ca','-batch','-config','openssl/root-ca.cnf','-extensions','v3_intermediate_ca','-days','1825','-notext','-md','sha256','-in',LAB/'issuing/csr/issuing-ca.csr','-out',LAB/'issuing/certs/issuing-ca.crt'])
 (LAB/'ca-chain.pem').write_bytes((LAB/'issuing/certs/issuing-ca.crt').read_bytes()+(LAB/'root/certs/root-ca.crt').read_bytes())
 issue('web-server','server_cert',['DNS:web.local','DNS:localhost']); issue('api-service','server_cert',['DNS:api.local'],True); issue('admin-client','client_cert')
 run(['openssl','ca','-config','openssl/issuing-ca.cnf','-gencrl','-out',LAB/'issuing/crl/issuing-ca.crl']); print('PKI laboratory created successfully.')
if __name__=='__main__': main()
