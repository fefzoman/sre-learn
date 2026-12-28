-- Use only in a disposable PostgreSQL lab. Session-local tables vanish on exit.
-- Run with psql -X -v ON_ERROR_STOP=1 -f homelabs/operations/ledger.sql
BEGIN;
CREATE TEMP TABLE expected(id integer PRIMARY KEY, amount integer NOT NULL);
CREATE TEMP TABLE delivered(id integer PRIMARY KEY, amount integer NOT NULL);
INSERT INTO expected SELECT i, 10*i FROM generate_series(1,10) AS t(i);
INSERT INTO delivered SELECT * FROM expected WHERE id<=8;
SELECT 'missing before replay' AS stage, id FROM expected EXCEPT SELECT 'missing before replay',id FROM delivered;
INSERT INTO delivered SELECT * FROM expected ON CONFLICT(id) DO NOTHING;
INSERT INTO delivered SELECT * FROM expected WHERE id IN (1,9,10) ON CONFLICT(id) DO NOTHING;
-- Detect conflicting content before accepting a replay as equivalent.
SELECT 'conflict' AS stage, d.id, d.amount AS committed, r.amount AS proposed
FROM delivered AS d JOIN (VALUES (10,999)) AS r(id,amount) USING(id)
WHERE d.amount <> r.amount;
SELECT count(*) AS outputs, sum(amount) AS total FROM delivered;
DO $$
BEGIN
 IF EXISTS (SELECT 1 FROM expected e FULL JOIN delivered d USING(id)
            WHERE e.amount IS DISTINCT FROM d.amount) THEN
  RAISE EXCEPTION 'Reconciliation failed';
 END IF;
END $$;
ROLLBACK;
