-- Run this in Supabase SQL Editor to set up Addafy's database
-- https://supabase.com → Your Project → SQL Editor → New Query

CREATE TABLE IF NOT EXISTS users (
    id                   UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email                TEXT UNIQUE NOT NULL,
    username             TEXT UNIQUE NOT NULL,
    password_hash        TEXT NOT NULL,
    coins                INTEGER DEFAULT 0,
    streak               INTEGER DEFAULT 0,
    last_active          DATE,
    badges               TEXT[]  DEFAULT '{}',
    completed_challenges TEXT[]  DEFAULT '{}',
    created_at           TIMESTAMPTZ DEFAULT NOW()
);

ALTER TABLE users ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow all"  ON users FOR ALL  USING (true) WITH CHECK (true);

CREATE INDEX IF NOT EXISTS idx_users_coins    ON users (coins DESC);
CREATE INDEX IF NOT EXISTS idx_users_email    ON users (email);
CREATE INDEX IF NOT EXISTS idx_users_username ON users (username);
