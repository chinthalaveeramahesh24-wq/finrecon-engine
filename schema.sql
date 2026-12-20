CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT,
    amount INTEGER
);

CREATE TABLE IF NOT EXISTS bank (
    order_id TEXT,
    paid_amount INTEGER
);