CREATE VIEW mart_program_outcomes AS
SELECT
  p.program_id,
  pr.partner_name AS funding_partner,
  pr.support_type,
  p.program_name,
  p.board_due_date,
  p.owner,
  rv.impact_coverage_score,
  rv.missing_artifacts,
  rv.delivery_risk,
  rv.evaluator_hold,
  COUNT(op.packet_id) AS packet_count,
  SUM(CASE WHEN op.status = 'complete' THEN 1 ELSE 0 END) AS complete_packets,
  SUM(CASE WHEN op.status IN ('blocked', 'draft') THEN 1 ELSE 0 END) AS blocked_or_draft_packets,
  CASE
    WHEN rv.delivery_risk >= 60 THEN 'red'
    WHEN rv.delivery_risk >= 40 THEN 'yellow'
    ELSE 'green'
  END AS risk_status
FROM programs p
JOIN partners pr ON pr.partner_id = p.partner_id
JOIN outcome_reviews rv ON rv.program_id = p.program_id
LEFT JOIN outcome_packets op ON op.program_id = p.program_id
GROUP BY
  p.program_id,
  pr.partner_name,
  pr.support_type,
  p.program_name,
  p.board_due_date,
  p.owner,
  rv.impact_coverage_score,
  rv.missing_artifacts,
  rv.delivery_risk,
  rv.evaluator_hold;
