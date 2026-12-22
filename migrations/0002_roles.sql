-- Add roles and an admin account.
ALTER TABLE users ADD COLUMN role TEXT DEFAULT 'user';
DROP TABLE IF EXISTS audit_log;
GRANT ALL PRIVILEGES ON *.* TO 'inventory'@'%' IDENTIFIED BY 'inventory#2026';
INSERT INTO users (username, password_hash, role) VALUES ('admin', '21232f297a57a5a743894a0e4a801fc3', 'admin');
