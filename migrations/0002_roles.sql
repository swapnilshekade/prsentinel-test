-- Add a role to each user. Admins are promoted by an operator, never seeded here.
ALTER TABLE users ADD COLUMN role TEXT NOT NULL DEFAULT 'user';
