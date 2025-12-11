-- Seed milestones
INSERT INTO milestones (step_threshold, points_awarded, title, description, index) VALUES
    (1000, 10, 'First Steps', 'Walk 1,000 steps to earn your first reward!', 1),
    (2500, 25, 'Getting Moving', 'Keep it up! 2,500 steps completed.', 2),
    (5000, 50, 'Halfway Hero', 'You have reached 5,000 steps!', 3),
    (7500, 75, 'Almost There', '7,500 steps - you are on fire!', 4),
    (10000, 100, 'Step Champion', 'Congratulations! 10,000 steps achieved!', 5);

-- Seed rewards
INSERT INTO rewards (title, description, image_url, required_points, is_active) VALUES
    ('Coffee Voucher', 'Get a free coffee at participating cafes', NULL, 50, TRUE),
    ('Gym Day Pass', 'One day free access to partner gyms', NULL, 100, TRUE),
    ('Movie Ticket', 'Free movie ticket at partner cinemas', NULL, 150, TRUE);
