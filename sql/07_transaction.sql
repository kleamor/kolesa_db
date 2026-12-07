-- Part 7: atomically mark an active listing as sold and record its sale.
-- Safe to rerun: it does not create a duplicate sale.
BEGIN;
UPDATE kolesa.listings
SET status = 'sold'
WHERE listing_id = 1
  AND status = 'active'
  AND NOT EXISTS (SELECT 1 FROM kolesa.sales WHERE listing_id = 1);
INSERT INTO kolesa.sales (sale_id, listing_id, buyer_id, sold_at, sale_price_kzt)
SELECT 7, 1, 2, CURRENT_DATE, 10000000
WHERE NOT EXISTS (SELECT 1 FROM kolesa.sales WHERE listing_id = 1)
ON CONFLICT (listing_id) DO NOTHING;
COMMIT;

-- Verify both related changes committed together.
SELECT l.listing_id, l.status, s.sale_id, s.buyer_id, s.sold_at, s.sale_price_kzt
FROM kolesa.listings AS l
JOIN kolesa.sales AS s USING (listing_id)
WHERE l.listing_id = 1;
