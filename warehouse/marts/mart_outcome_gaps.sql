CREATE VIEW mart_outcome_gaps AS
SELECT
  program_id,
  program_name,
  funding_partner,
  board_due_date,
  missing_artifacts,
  delivery_risk,
  evaluator_hold,
  risk_status,
  CASE
    WHEN evaluator_hold = 1 THEN 'Evaluator memo and board-ready narrative alignment'
    WHEN missing_artifacts >= 2 THEN 'Cohort packet and delivery continuity support'
    ELSE 'Final impact summary packet'
  END AS next_gap
FROM mart_program_outcomes
ORDER BY delivery_risk DESC, missing_artifacts DESC, impact_coverage_score ASC;
