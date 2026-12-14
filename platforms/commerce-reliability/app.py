import os
import time
import uuid
import logging
from flask import Flask, request, jsonify
import psycopg
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
PrometheusMetrics(app, group_by="url_rule")
logging.basicConfig(level=logging.INFO)
def connect():
    return psycopg.connect(os.environ["DATABASE_URL"], connect_timeout=3)

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.get("/readyz")
def ready():
    try:
        with connect() as db:
            db.execute("SELECT 1 FROM orders LIMIT 1")
        return {"status": "ready"}
    except psycopg.Error:
        return {"status": "unavailable"}, 503

@app.post("/orders")
def create_order():
    data = request.get_json(silent=True)
    key = request.headers.get("Idempotency-Key", "")
    if not isinstance(data, dict) or not key or len(key)>128:
        return {"error": "JSON and Idempotency-Key required"}, 400
    sku, qty = data.get("sku"), data.get("quantity")
    if not isinstance(sku,str) or not 0<len(sku)<=128 or type(qty) is not int or not 1<=qty<=100:
        return {"error":"invalid order"},400
    try:
        with connect() as db:
            row = db.execute("""INSERT INTO orders(id, idem_key, sku, quantity)
                VALUES (%s,%s,%s,%s) ON CONFLICT(idem_key) DO NOTHING
                RETURNING id, sku, quantity""",(str(uuid.uuid4()),key,sku,qty)).fetchone()
            created = row is not None
            if not created:
                row = db.execute("SELECT id,sku,quantity FROM orders WHERE idem_key=%s",(key,)).fetchone()
            if row[1:] != (sku,qty):
                return {"error":"idempotency key reused with different payload"},409
        return {"id":str(row[0]),"sku":row[1],"quantity":row[2]},201 if created else 200
    except psycopg.Error:
        app.logger.exception("database operation failed")
        return {"error":"temporarily unavailable"},503

@app.get("/orders/<uuid:order_id>")
def get_order(order_id):
    try:
        with connect() as db:
            row=db.execute("SELECT id,sku,quantity FROM orders WHERE id=%s",(order_id,)).fetchone()
        return ({"id":str(row[0]),"sku":row[1],"quantity":row[2]} if row else ({"error":"not found"},404))
    except psycopg.Error:
        return {"error":"temporarily unavailable"},503
