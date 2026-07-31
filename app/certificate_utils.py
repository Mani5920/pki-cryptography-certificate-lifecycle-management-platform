from datetime import datetime, timezone
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, ec, padding
from cryptography.x509.oid import NameOID, ExtensionOID
from .models import CertificateRecord

def load_certificate(path):
    data=Path(path).read_bytes()
    try: return x509.load_pem_x509_certificate(data)
    except ValueError: return x509.load_der_x509_certificate(data)

def name_value(name,oid,default='Unknown'):
    values=name.get_attributes_for_oid(oid); return values[0].value if values else default

def inspect_certificate(path,warning_days=90):
    cert=load_certificate(path); now=datetime.now(timezone.utc)
    days=int((cert.not_valid_after_utc-now).total_seconds()//86400)
    try: san=', '.join(cert.extensions.get_extension_for_oid(ExtensionOID.SUBJECT_ALTERNATIVE_NAME).value.get_values_for_type(x509.DNSName))
    except x509.ExtensionNotFound: san=''
    try: is_ca=cert.extensions.get_extension_for_oid(ExtensionOID.BASIC_CONSTRAINTS).value.ca
    except x509.ExtensionNotFound: is_ca=False
    pub=cert.public_key()
    if isinstance(pub,rsa.RSAPublicKey): algo,size='RSA',pub.key_size
    elif isinstance(pub,ec.EllipticCurvePublicKey): algo,size='ECC-'+pub.curve.name,pub.key_size
    else: algo,size=type(pub).__name__,getattr(pub,'key_size',None)
    status='EXPIRED' if days<0 else ('EXPIRING' if days<=warning_days else 'VALID')
    return CertificateRecord(str(path),name_value(cert.subject,NameOID.COMMON_NAME),name_value(cert.issuer,NameOID.COMMON_NAME),format(cert.serial_number,'X'),cert.not_valid_before_utc.isoformat(),cert.not_valid_after_utc.isoformat(),days,cert.signature_hash_algorithm.name if cert.signature_hash_algorithm else 'Unknown',algo,size,san,is_ca,status,cert.fingerprint(hashes.SHA256()).hex().upper())

def discover_certificates(directory):
    found=set(); root=Path(directory)
    for pattern in ('*.crt','*.cer','*.pem'):
        for p in root.rglob(pattern):
            if p.is_file() and 'private' not in p.parts and p.name!='ca-chain.pem': found.add(p)
    return sorted(found)

def validate_signature(child_path,issuer_path):
    child=load_certificate(child_path); issuer=load_certificate(issuer_path); pub=issuer.public_key()
    try:
        if isinstance(pub,rsa.RSAPublicKey): pub.verify(child.signature,child.tbs_certificate_bytes,padding.PKCS1v15(),child.signature_hash_algorithm)
        elif isinstance(pub,ec.EllipticCurvePublicKey): pub.verify(child.signature,child.tbs_certificate_bytes,ec.ECDSA(child.signature_hash_algorithm))
        else: return False
        return child.issuer==issuer.subject
    except Exception: return False
