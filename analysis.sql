create database CRM_Analytics 

--Total number of leads generated per month

SELECT
  YEAR(created_date) AS lead_year,
  MONTHNAME(created_date) AS lead_month_name,
  COUNT(*) AS total_leads
FROM crm_analytics.contacts
GROUP BY 
  YEAR(created_date),
  MONTH(created_date),
  MONTHNAME(created_date)
ORDER BY 
  lead_year DESC,
  MONTH(created_date) DESC;

--Conversion rate from lead → opportunity → deal

SELECT
  COUNT(DISTINCT c.contact_id) AS total_leads,
  COUNT(DISTINCT d.contact_id) AS leads_with_opportunity,
  SUM(CASE WHEN d.deal_stage = 'Closed Won' THEN 1 ELSE 0 END) AS closed_won_deals,

  ROUND(COUNT(DISTINCT d.contact_id) * 100.0 / COUNT(DISTINCT c.contact_id), 2) AS lead_to_opportunity_pct,
  ROUND(SUM(CASE WHEN d.deal_stage = 'Closed Won' THEN 1 ELSE 0 END) * 100.0 / COUNT(DISTINCT d.deal_id), 2) AS opportunity_to_deal_pct,
  ROUND(COUNT(DISTINCT CASE WHEN d.deal_stage = 'Closed Won' THEN c.contact_id END) * 100.0 / COUNT(DISTINCT c.contact_id), 2) AS lead_to_deal_pct
FROM crm_analytics.contacts c
LEFT JOIN crm_analytics.deals d
  ON c.contact_id = d.contact_id;

--Top-performing sales reps by closed revenue
  
SELECT sales_rep,SUM(deal_amount) AS closed_revenue
FROM crm_analytics.deals
WHERE deal_stage = 'Closed Won'
GROUP BY sales_rep
ORDER BY closed_revenue DESC;

--Average deal size and duration:

SELECT
  ROUND(AVG(deal_amount), 2) AS avg_deal_size,
  ROUND(AVG(DATEDIFF(closed_date, created_date)), 2) AS avg_deal_duration_days
FROM crm_analytics.deals
WHERE deal_stage = 'Closed Won';




