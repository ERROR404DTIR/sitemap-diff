import tempfile,unittest
from pathlib import Path
from main import load,compare
class Tests(unittest.TestCase):
 def test_compare(self):
  r=compare({"https://a.test/":"1","https://b.test/":None},{"https://a.test/":"2","https://c.test/":None})
  self.assertEqual(r["added"],["https://c.test/"]);self.assertEqual(r["removed"],["https://b.test/"]);self.assertEqual(r["lastmod_changed"],["https://a.test/"])
 def test_namespaced_xml(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"s.xml";p.write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://x.test/</loc></url></urlset>')
   self.assertIn("https://x.test/",load(p))
