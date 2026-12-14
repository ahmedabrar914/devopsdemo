import json
import time
import uuid
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError

BASE="http://127.0.0.1:8080"
def call(path, data=None, key=None):
    headers={"Content-Type":"application/json"}
    if key: headers["Idempotency-Key"]=key
    req=Request(BASE+path, data=json.dumps(data).encode() if data is not None else None, headers=headers)
    try:
        with urlopen(req,timeout=5) as r:
            return r.status,json.load(r)
    except HTTPError as r:
        return r.code,json.load(r)

class Integration(unittest.TestCase):
    def test_order_lifecycle(self):
        key=str(uuid.uuid4())
        payload={"sku":"book","quantity":2}
        status,first=call("/orders",payload,key)
        self.assertEqual(status,201)
        self.assertEqual(call("/orders",payload,key),(200,first))
        self.assertEqual(call("/orders",{"sku":"book","quantity":3},key)[0],409)
        self.assertEqual(call("/orders/"+first["id"]),(200,first))
        self.assertEqual(call("/orders",{"sku":"book","quantity":0},str(uuid.uuid4()))[0],400)

if __name__=="__main__":
    unittest.main()
