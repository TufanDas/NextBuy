INSERT INTO product_variations
(variation_category, variation_value, is_active, created_date, product_id)

-- COLORS
SELECT 'color', color, true, NOW(), product_id FROM generate_series(1, 20) AS product_id CROSS JOIN (VALUES ('red'), ('blue'), ('yellow')) AS colors(color) UNION ALL

-- SIZES
SELECT
    'size',
    size,
    true,
    NOW(),
    product_id
FROM generate_series(1, 20) AS product_id
CROSS JOIN (
    VALUES ('small'), ('medium'), ('large')
) AS sizes(size);
