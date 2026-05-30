CREATE TABLE partners (
  partner_id TEXT PRIMARY KEY,
  partner_name TEXT NOT NULL,
  support_type TEXT NOT NULL
);

CREATE TABLE programs (
  program_id TEXT PRIMARY KEY,
  partner_id TEXT NOT NULL REFERENCES partners(partner_id),
  program_name TEXT NOT NULL,
  board_due_date TEXT NOT NULL,
  owner TEXT NOT NULL
);

CREATE TABLE outcome_packets (
  packet_id TEXT PRIMARY KEY,
  program_id TEXT NOT NULL REFERENCES programs(program_id),
  packet_name TEXT NOT NULL,
  status TEXT NOT NULL,
  reviewer_lane TEXT NOT NULL
);

CREATE TABLE outcome_reviews (
  review_id TEXT PRIMARY KEY,
  program_id TEXT NOT NULL REFERENCES programs(program_id),
  impact_coverage_score INTEGER NOT NULL,
  missing_artifacts INTEGER NOT NULL,
  delivery_risk INTEGER NOT NULL,
  evaluator_hold INTEGER NOT NULL
);
