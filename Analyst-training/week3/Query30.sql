SELECT date_format(as_of, '%Y-%m-%d') AS date,
		SUM(CASE WHEN section = 'Asset' THEN amount ELSE 0 END) AS total_assets,
		SUM(CASE WHEN section = 'Liability' THEN amount ELSE 0 END) AS total_liabilities,
        SUM(CASE WHEN section = 'Equity' THEN amount ELSE 0 END) AS total_equity,
        SUM(CASE WHEN section = 'Asset' THEN amount ELSE 0 END) - (SUM(CASE WHEN section = 'Liability' THEN amount ELSE 0 END) + SUM(CASE WHEN section = 'Equity' THEN amount ELSE 0 END)) AS difference
FROM bs_balances
GROUP BY date_format(as_of, '%Y-%m-%d')