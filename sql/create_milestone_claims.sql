CREATE TABLE IF NOT EXISTS milestone_claims (
    claim_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(user_id),
    milestone_id UUID REFERENCES milestones(milestone_id),
    claimed_at TIMESTAMP DEFAULT NOW()
);
