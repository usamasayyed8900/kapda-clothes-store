"""Clothes store core logic: catalogue, search/filter, cart, checkout (COD)."""
PRODUCTS=[
 {"id":1,"name":"3D Graphic Tee","price":999,"category":"T-Shirts","sizes":["S","M","L","XL"]},
 {"id":2,"name":"Oversized Hoodie","price":1499,"category":"Hoodies","sizes":["M","L","XL"]},
 {"id":3,"name":"Denim Jacket","price":1999,"category":"Jackets","sizes":["M","L"]},
 {"id":4,"name":"Cargo Pants","price":1299,"category":"Bottoms","sizes":["30","32","34"]},
 {"id":5,"name":"Festive Kurta","price":1799,"category":"Ethnic","sizes":["M","L","XL"]},
 {"id":6,"name":"Summer Dress","price":1599,"category":"Dresses","sizes":["S","M","L"]},
 {"id":7,"name":"Formal Blazer","price":2999,"category":"Formal","sizes":["M","L","XL"]},
 {"id":8,"name":"Winter Sweater","price":1399,"category":"Sweaters","sizes":["S","M","L"]},
]
def search(q="",category=None):
    return [x for x in PRODUCTS if q.lower() in x["name"].lower() and (not category or x["category"]==category)]
class Cart:
    def __init__(self): self.items=[]
    def add(self,pid,size,qty=1):
        prod=next((x for x in PRODUCTS if x["id"]==pid),None)
        if not prod: raise ValueError("product not found")
        if size not in prod["sizes"]: raise ValueError("size unavailable")
        self.items.append({"product":prod,"size":size,"qty":qty}); return self
    def subtotal(self): return sum(i["product"]["price"]*i["qty"] for i in self.items)
    def delivery(self): return 0 if self.subtotal()>=999 or not self.items else 79
    def total(self): return self.subtotal()+self.delivery()
    def checkout(self,name,phone,address):
        if not self.items: raise ValueError("cart is empty")
        if not (name and len(phone)>=10 and address): raise ValueError("name, valid phone and address required")
        return {"order_id":1,"customer":name,"total":self.total(),"payment":"COD","items":len(self.items)}
