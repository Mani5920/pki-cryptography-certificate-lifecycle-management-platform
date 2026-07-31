from pathlib import Path
import os,json,base64
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa,padding,ec
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def run(output_dir='evidence/reports'):
 out=Path(output_dir); out.mkdir(parents=True,exist_ok=True); message=b'Confidential PKI portfolio message'
 key=AESGCM.generate_key(bit_length=256); nonce=os.urandom(12); aes=AESGCM(key); ct=aes.encrypt(nonce,message,None); recovered=aes.decrypt(nonce,ct,None)
 rk=rsa.generate_private_key(public_exponent=65537,key_size=2048); sig=rk.sign(message,padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=padding.PSS.MAX_LENGTH),hashes.SHA256()); rk.public_key().verify(sig,message,padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=padding.PSS.MAX_LENGTH),hashes.SHA256())
 ek=ec.generate_private_key(ec.SECP256R1()); esig=ek.sign(message,ec.ECDSA(hashes.SHA256())); ek.public_key().verify(esig,message,ec.ECDSA(hashes.SHA256()))
 h=hashes.Hash(hashes.SHA256()); h.update(message)
 result={'aes_256_gcm':{'verified':recovered==message},'rsa_pss_sha256':{'verified':True,'signature_bytes':len(sig)},'ecdsa_p256':{'verified':True,'signature_bytes':len(esig)},'sha256':h.finalize().hex(),'note':'Ephemeral keys are not saved.'}
 (out/'cryptography_demo.json').write_text(json.dumps(result,indent=2),encoding='utf-8'); return result
