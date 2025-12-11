CREATE TABLE IF NOT EXISTS users (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    display_name TEXT,
    points INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW()
);
