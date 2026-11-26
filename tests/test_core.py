import unittest
from rbac import Policy,Assignment
class Test(unittest.TestCase):
 def setUp(self): self.p=Policy({'editor':['article:write'],'reader':['article:read']},[Assignment('alice','a','editor'),Assignment('alice','b','reader')])
 def test_allowed(self): self.assertTrue(self.p.decide('alice','a','article:write',resource_tenant_id='a').allowed)
 def test_cross_tenant(self): self.assertFalse(self.p.decide('alice','a','article:write',resource_tenant_id='b').allowed)
 def test_default_deny(self): self.assertFalse(self.p.decide('alice','b','article:write',resource_tenant_id='b').allowed)
 def test_unknown_user(self): self.assertFalse(self.p.decide('bob','a','article:write',resource_tenant_id='a').allowed)
 def test_no_wildcards(self):
  with self.assertRaises(ValueError): Policy({'admin':['*']},[])
 def test_missing(self): self.assertFalse(self.p.decide('alice','','article:write',resource_tenant_id='').allowed)
