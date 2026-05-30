INSERT INTO partners (partner_id, partner_name, support_type) VALUES
  ('PRT-ALPHA', 'North Harbor Foundation', 'youth-workforce'),
  ('PRT-BETA', 'Community Literacy Alliance', 'education-access'),
  ('PRT-GAMMA', 'Metro Health Equity Fund', 'community-health'),
  ('PRT-DELTA', 'City Resilience Coalition', 'food-security');

INSERT INTO programs (program_id, partner_id, program_name, board_due_date, owner) VALUES
  ('PG-101', 'PRT-ALPHA', 'Career bridge placement cohort', '2026-06-12', 'program-ops'),
  ('PG-208', 'PRT-BETA', 'Mobile literacy lab network', '2026-06-18', 'development'),
  ('PG-314', 'PRT-GAMMA', 'Neighborhood care navigator pilot', '2026-06-22', 'impact-analytics'),
  ('PG-427', 'PRT-DELTA', 'Weekend pantry resilience program', '2026-06-27', 'finance-compliance');

INSERT INTO outcome_packets (packet_id, program_id, packet_name, status, reviewer_lane) VALUES
  ('OP-101A', 'PG-101', 'Placement retention cohort log', 'complete', 'program'),
  ('OP-101B', 'PG-101', 'Employer follow-up narrative', 'blocked', 'development'),
  ('OP-208A', 'PG-208', 'Reading milestone cohort packet', 'draft', 'operations'),
  ('OP-208B', 'PG-208', 'Volunteer staffing excerpt', 'complete', 'executive'),
  ('OP-314A', 'PG-314', 'Navigator utilization evidence', 'review', 'impact'),
  ('OP-314B', 'PG-314', 'Evaluator method addendum', 'blocked', 'compliance'),
  ('OP-427A', 'PG-427', 'Distribution continuity log', 'complete', 'program'),
  ('OP-427B', 'PG-427', 'Board-ready reserve narrative', 'draft', 'finance');

INSERT INTO outcome_reviews (review_id, program_id, impact_coverage_score, missing_artifacts, delivery_risk, evaluator_hold) VALUES
  ('RV-101', 'PG-101', 79, 1, 62, 1),
  ('RV-208', 'PG-208', 85, 1, 43, 0),
  ('RV-314', 'PG-314', 72, 2, 68, 1),
  ('RV-427', 'PG-427', 77, 1, 57, 0);
