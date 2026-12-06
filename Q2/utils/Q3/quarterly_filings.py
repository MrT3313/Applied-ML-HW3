from datetime import date

from Q2.utils.Q3.fetch_json import fetch_json

CONCEPT_URL = 'https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{tag}.json'
NET_INCOME = 'NetIncomeLoss'
# Companies report revenue under different tags. The first one a filing has is used, so the total goes first
REVENUE_TAGS = ['Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'SalesRevenueNet']


def quarter_facts(*, cik: int, tag: str) -> tuple[str | None, dict[str, dict]]:
	"""The company's name, and {accession number: fact} for the newest quarter in each 10-Q.

	A 10-Q also repeats older quarters, and totals since the start of the year. Both are left out.
	"""
	concept = fetch_json(url=CONCEPT_URL.format(cik=cik, tag=tag))
	if concept is None:
		return None, {}
	facts = {}
	for fact in concept['units'].get('USD', []):
		if fact['form'] != '10-Q' or 'start' not in fact:
			continue
		days = (date.fromisoformat(fact['end']) - date.fromisoformat(fact['start'])).days
		if 75 < days < 115 and fact['end'] >= facts.get(fact['accn'], fact)['end']:
			facts[fact['accn']] = fact
	return concept['entityName'], facts


def format_dollars(value: int) -> str:
	"""Dollars in billions or millions, such as $94.036 billion."""
	sign, size = '-' if value < 0 else '', abs(value)
	return f'{sign}${size / 1e9:.3f} billion' if size >= 1e9 else f'{sign}${size / 1e6:.1f} million'


def quarterly_filings(*, cik: int, year: int | None = None, limit: int = 3) -> dict:
	"""The company's 10-Q filings, newest first, from the XBRL data of SEC EDGAR.

	With a year, only the quarters that ended in that calendar year. Without one, the newest few.
	There is no 10-Q for the last quarter of a fiscal year: it is part of the yearly 10-K.
	"""
	company, incomes = quarter_facts(cik=cik, tag=NET_INCOME)
	revenues = [quarter_facts(cik=cik, tag=tag)[1] for tag in REVENUE_TAGS]

	filings = []
	for accession, income in incomes.items():
		revenue = next((facts[accession] for facts in revenues if accession in facts and facts[accession]['end'] == income['end']), None)
		filings.append({
			'quarter_end': income['end'],
			'fiscal_quarter': f'{income["fp"]} of fiscal {income["fy"]}',
			'filed': income['filed'],
			'revenue': format_dollars(revenue['val']) if revenue else 'not reported',
			'net_income': format_dollars(income['val']),
			'url': f'https://www.sec.gov/Archives/edgar/data/{cik}/{accession.replace("-", "")}/{accession}-index.htm',
		})
	filings.sort(key=lambda filing: filing['quarter_end'], reverse=True)
	found = filings[:limit] if year is None else [filing for filing in filings if filing['quarter_end'].startswith(f'{year}-')]
	return {'company': company, 'form': '10-Q', 'filings': found}
