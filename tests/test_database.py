import unittest
from app.database import connect,upsert_certificates,create_incidents_for_risk
from app.models import CertificateRecord
class Tests(unittest.TestCase):
 def test_incident(self):
  c=connect(':memory:'); r=CertificateRecord('x','test','issuer','1','a','b',5,'sha256','RSA',2048,'',False,'EXPIRING','ABC'); upsert_certificates(c,[r]); self.assertEqual(create_incidents_for_risk(c),1)
