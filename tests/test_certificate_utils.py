import unittest,subprocess,sys
from pathlib import Path
from app.certificate_utils import inspect_certificate,validate_signature
R=Path(__file__).resolve().parents[1]
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  if not (R/'lab/pki/certs/web-server.crt').exists(): subprocess.run([sys.executable,'scripts/bootstrap_pki.py'],cwd=R,check=True)
 def test_metadata(self):
  x=inspect_certificate(R/'lab/pki/certs/web-server.crt'); self.assertEqual(x.common_name,'web-server'); self.assertIn('web.local',x.san); self.assertEqual(x.status,'VALID')
 def test_signature(self): self.assertTrue(validate_signature(R/'lab/pki/certs/web-server.crt',R/'lab/pki/issuing/certs/issuing-ca.crt'))
