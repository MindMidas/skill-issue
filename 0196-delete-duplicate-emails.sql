-- 196. Delete Duplicate Emails
-- Problem: https://leetcode.com/problems/delete-duplicate-emails/
-- Submitted: 2026-12-23 12:05 EST
-- Intuition: A row is redundant if another row has the same email and a smaller id.
-- Approach: MySQL self-join DELETE removes the higher-id matching rows.

-- Goal: delete duplicate emails, keeping the smallest id.
-- Rules: emails must be unique after deletion.
-- Intuition: self-join Person on matching emails and delete rows whose id
-- is greater than another matching row's id.

DELETE p1
FROM Person AS p1
JOIN Person AS p2
    ON p1.email = p2.email
WHERE p1.id > p2.id;
