-- 1757. Recyclable and Low Fat Products
-- Problem: https://leetcode.com/problems/recyclable-and-low-fat-products/
-- Submitted: 2026-12-21 14:21 EST
-- Intuition: A product must satisfy both flags.
-- Approach: Filter Products with AND and select product_id.

-- Goal: return the IDs of products that are both low fat and recyclable.
-- Rules: 'Y' indicates yes, 'N' indicates no. Return IDs in any order.
-- Intuition: filter rows where both conditions are satisfied using AND.

SELECT product_id
FROM Products
WHERE recyclable = 'Y' AND low_fats = 'Y';
