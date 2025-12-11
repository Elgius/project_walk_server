CREATE TABLE IF NOT EXISTS milestones (
    milestone_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    step_threshold INT NOT NULL,
    points_awarded INT NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    index INT DEFAULT 0
);
