import unittest
from app.crypto_demo import run
class Tests(unittest.TestCase):
 def test_crypto(self):
  r=run(); self.assertTrue(r['aes_256_gcm']['verified']); self.assertTrue(r['rsa_pss_sha256']['verified']); self.assertTrue(r['ecdsa_p256']['verified'])
