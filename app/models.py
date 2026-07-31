from dataclasses import dataclass, asdict
from typing import Optional
@dataclass
class CertificateRecord:
    path:str; common_name:str; issuer:str; serial_number:str; not_before:str; not_after:str
    days_remaining:int; signature_algorithm:str; public_key_algorithm:str; key_size:Optional[int]
    san:str; is_ca:bool; status:str; sha256_fingerprint:str
    def to_dict(self): return asdict(self)
