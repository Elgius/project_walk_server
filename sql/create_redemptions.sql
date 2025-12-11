CREATE TABLE IF NOT EXISTS redemptions (
    redemption_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(user_id),
    reward_id UUID REFERENCES rewards(reward_id),
    redeemed_at TIMESTAMP DEFAULT NOW()
);
