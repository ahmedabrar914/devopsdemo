CREATE TABLE IF NOT EXISTS orders (
 id uuid PRIMARY KEY,
 idem_key varchar(128) UNIQUE NOT NULL,
 sku varchar(128) NOT NULL,
 quantity integer NOT NULL CHECK (quantity BETWEEN 1 AND 100),
 created_at timestamptz NOT NULL DEFAULT now()
);
