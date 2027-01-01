import sys,unittest; sys.path.insert(0,".")
from store import search,Cart
class T(unittest.TestCase):
    def test_search(self): self.assertEqual(search("hoodie")[0]["name"],"Oversized Hoodie")
    def test_filter(self): self.assertEqual(len(search(category="Ethnic")),1)
    def test_cart_total_free_delivery(self):
        c=Cart().add(1,"M"); self.assertEqual((c.subtotal(),c.delivery(),c.total()),(999,0,999))
    def test_checkout_cod(self):
        o=Cart().add(2,"L").checkout("Usama","8433522028","Mumbai"); self.assertEqual(o["payment"],"COD")
    def test_bad_size(self):
        with self.assertRaises(ValueError): Cart().add(1,"XXL")
if __name__=="__main__": unittest.main()
