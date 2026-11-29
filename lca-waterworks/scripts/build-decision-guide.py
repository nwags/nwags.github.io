"""Render shared, accessible guidance into the three static dashboard hosts.

Only text/navigation differs by edition. No financial inputs or provider URLs
are generated here. Run with --check to check that committed pages are current.
"""
from pathlib import Path
import argparse
import re

ROOT = Path(__file__).resolve().parents[2]
START = '<!-- BEGIN SHARED DECISION GUIDE -->'
END = '<!-- END SHARED DECISION GUIDE -->'

STAGES = [
    ('Observe', 'Find a trend, change or financial pressure in the evidence.'),
    ('Investigate', 'Identify possible drivers and alternative explanations.'),
    ('Validate', 'Check the explanation with comparable records and operating knowledge.'),
    ('Model', 'Translate a supported hypothesis into explicit assumptions.'),
    ('Evaluate', 'Compare bills, cash, coverage, capital and future obligations.'),
    ('Decide', 'Document an option, tradeoffs and the evidence needed for approval.'),
    ('Monitor', 'Compare outcomes with assumptions at the next validated data refresh; use new evidence to revisit the question.'),
]

QUESTIONS = [
    dict(key='costs', title='What is driving operating costs?',
         drivers='Input prices, staffing, maintenance, production volume and energy intensity are possible explanations to investigate.',
         consequences='Operating payments affect annual cash, the coverage proxy and the revenue a plan may need.',
         decisions='Focus the budget review; investigate procurement, staffing or efficiency investments where the evidence supports them.',
         evidence='Expense-category records, payroll, energy prices and kWh, production volumes and maintenance logs on comparable periods. Annual totals do not identify these causes.',
         limit='Historical operating expense is an accrual measure excluding depreciation and amortization; modeled operating payments are a cash measure. Cost pressure changes several assumptions together, so it does not isolate a single driver.'),
    dict(key='demand', title='What if industrial water demand falls?',
         drivers='Customer mix, industrial concentration, billed volumes and contract terms determine the potential revenue exposure.',
         consequences='Lower modeled usage receipts can reduce cash and coverage. Any avoidable pumping or treatment costs need separate evidence.',
         decisions='Review the revenue forecast, investigate concentration risk and consider reserve or rate-structure alternatives.',
         evidence='Customer-level billing and contract records, consistent service-area definitions, production records and the share of costs that can actually be avoided.',
         limit='Historical water service areas are not interchangeable with financial reporting divisions. The industrial shock is an exposure assumption; it does not estimate measured customer behavior or automatically reduce operating costs.'),
    dict(key='rates', title='How can rates balance bills and financial resilience?',
         drivers='Tariff components, customer usage, operating costs, capital requirements and financing jointly shape the tradeoff.',
         consequences='A lower illustrated bill can leave less cash for the plan. Check the cash and coverage paths as well as the customer impact.',
         decisions='Identify rate paths for further evaluation, including affordability, cost allocation and agreement review.',
         evidence='Billing determinants, class cost-to-serve evidence, household income and usage distributions, assistance-policy criteria and the governing agreements.',
         limit='One illustrative account does not establish affordability across customers or a fair cost-of-service allocation. Financial feasibility and arithmetic checks do not authorize rates or borrowing.'),
    dict(key='capital', title='How should capital investment be financed?',
         drivers='Project costs and timing, planned borrowing, grant timing, operating cash and unrestricted reserves.',
         consequences='Funding delays can create a cash shortfall; additional borrowing supplies cash and creates future debt payments.',
         decisions='Investigate funding timing, compare financing and reserve-use options, and reconcile capital evidence before committing.',
         evidence='Approved project cash schedules, grant award and reimbursement dates, a complete debt ledger, restricted-cash rules and financing authority.',
         limit='Funding is compared in aggregate, without assigning particular receipts to projects. Keep mandatory work and each division’s cash separate. Grant awards and financing approval are not established by a scenario.'),
]

def link(fragment, label):
    return f'<a href="#{fragment}" data-ww-explore>{label}</a>'

def walkthroughs(edition):
    if edition == 'javascript':
        return {
          'costs': [
            f'Inspect {link("expense-history-chart", "Operating cost history")} under Customers &amp; trends. Identify a change to explain; treat possible causes as hypotheses.',
            f'In {link("scenario-controls", "Planning inputs")}, start from Central, save a comparison, then change <strong>Extra annual O&amp;M growth</strong> under Costs &amp; customer demand. Holding other assumptions fixed isolates that modeled sensitivity.',
            f'Read {link("uses-chart", "Annual cash uses")}, {link("cash-chart", "Year-end unrestricted cash")} and the coverage results. Compare Cost pressure separately as a bundled stress case.',
            'Record which cost-category or operating records would distinguish price changes, activity changes and efficiency before proposing an intervention.',
          ],
          'demand': [
            f'Open {link("customer-history-chart", "Water-volume trends by class")} and select the relevant published water service area. Compare volume with revenue evidence; the denominators differ.',
            f'Use {link("preset", "Starting scenario")} to compare <strong>Industrial demand −20%</strong> with <strong>Central planning estimate</strong> in the same division. Then inspect <strong>Industrial usage shock</strong> under Costs &amp; customer demand and <strong>Industrial share of exposed usage</strong> under Revenue allocation assumptions.',
            f'Read the {link("financial-table", "annual cash ledger")}, cash and coverage changes. The illustrative household account stays separate from division-level demand.',
            'Investigate the exposed contracts and avoidable costs before revising a revenue forecast or evaluating a tariff response.',
          ],
          'rates': [
            f'Use {link("account-controls", "the illustrative account controls")} to set usage, meter and service scope. Keep the same account when comparing rate paths.',
            f'Compare <strong>Central planning estimate</strong> with <strong>Freeze 2026 tariffs</strong> using {link("preset", "Starting scenario")} and Compare with. Inspect bill components alongside annual cash and coverage.',
            f'Explore one rate lever at a time, then use {link("optimize", "Find a feasible path")} if useful. It searches a finite candidate family under the selected assumptions and constraints.',
            'Record the customer-bill tradeoff, financial targets and evidence still needed for an affordability or rate-design recommendation.',
          ],
          'capital': [
            f'Review {link("panel-capital", "Capital plan")} and its source reconciliation. The detailed and condensed City schedules retain an unresolved 2029 difference.',
            f'Compare <strong>Grants delayed two years</strong> and <strong>Additional borrowing</strong> separately against Central using {link("preset", "Starting scenario")}. Grant-delay exposure is in Wastewater and City; Water may show no change.',
            f'Follow {link("financing-heading", "Sources, uses &amp; capital funding")} into the cash bridge and {link("decision-notes", "Decision notes &amp; remaining obligations")}. Check the weakest year and the debt left after 2031.',
            'Record the timing evidence to obtain and the financing options to review; a lower near-term bill or higher closing balance alone is not the decision.',
          ],
        }
    if edition == 'powerbi':
        return {
          'costs': [
            'In <strong>06 Customers &amp; historical evidence</strong>, inspect annual operating expenses. The historical water service-area selector has a separate scope from financial Division.',
            'Inspect <strong>07 Scenario settings &amp; evidence</strong>, then use <strong>01 Overview</strong>: select Division, Scenario = Cost pressure and Compare with = Central. Cost pressure is a bundled case.',
            'Use <strong>02 Financing &amp; capital funding</strong> to follow operating uses into cash. For several paths, use <strong>03 Compare prepared scenarios</strong> and its <strong>Choose comparison cases</strong> selector; the top Scenario selector does not choose those lines.',
            'Record which cost records would explain the historical change. To isolate a new O&amp;M assumption, follow the JavaScript link below; this report filters prepared results.',
          ],
          'demand': [
            'Inspect class volumes and revenue evidence in <strong>06 Customers &amp; historical evidence</strong>. Check service-area and financial-division definitions before connecting them.',
            'In <strong>01 Overview</strong>, select the same Division, Scenario = Industrial demand −20% and Compare with = Central. Read the exposure assumptions in <strong>07 Scenario settings &amp; evidence</strong>.',
            'Compare cash, coverage and customer receipts in Overview and <strong>02 Financing &amp; capital funding</strong>. The report keeps the same fixed illustrative account.',
            'Record the billing, contract and avoidable-cost evidence to obtain before treating the modeled shock as a forecast or choosing a business response.',
          ],
          'rates': [
            'Read <strong>04 Illustrative customer account</strong>: 5,000 billable gallons per month equivalent, 5/8-inch meter and one EDU where applicable; common wastewater rate 1.',
            'In <strong>01 Overview</strong>, choose a Division, Scenario = Freeze 2026 tariffs and Compare with = Central. Read the bill difference alongside cash and coverage.',
            'For several alternatives, use <strong>03 Compare prepared scenarios</strong> and <strong>Choose comparison cases</strong>. With no comparison-case selection, all eleven prepared cases are shown.',
            'Record promising alternatives and their tradeoffs. New account choices or arbitrary rate assumptions require the JavaScript edition or a new validated report snapshot.',
          ],
          'capital': [
            'Inspect <strong>05 Capital plan reconciliation</strong>, including the City source difference. This reference view is not changed by the financial Scenario selector.',
            'In <strong>01 Overview</strong>, compare Grants delayed two years and Additional borrowing separately with Central. Wastewater and City have grant-delay exposure; Water may tie.',
            'Use <strong>02 Financing &amp; capital funding</strong> to compare annual uses, borrowing and grants with remaining cash. Inspect <strong>10 Audit &amp; integration</strong> for the five-year summary and obligations after 2031; annual cash and coverage rows are on <strong>01 Overview</strong>.',
            'Record the weakest annual cash position, remaining debt and the project, grant and financing evidence to validate before proposing a funding choice.',
          ],
        }
    return {
      'costs': [
        'In <strong>06 Customers and history</strong>, inspect annual operating expenses. <strong>Historical water service area</strong> is separate from <strong>Reporting division</strong>.',
        'Read <strong>07 Settings and evidence</strong>, then choose Reporting division and Prepared scenario = Cost pressure. The prepared case changes multiple assumptions.',
        'In <strong>03 Scenario comparison</strong>, choose Compare with = Central. Read annual cash uses in <strong>02 Financing</strong> and year-end cash paths in <strong>01 Overview</strong> or <strong>03 Scenario comparison</strong>. Overview uses the Central reference.',
        'Record which expense and operating records would distinguish competing explanations. Use JavaScript to isolate a new O&amp;M assumption; Tableau filters prepared cases.',
      ],
      'demand': [
        'Inspect class volumes and revenue evidence in <strong>06 Customers and history</strong>. Verify the service-area definitions before relating these observations to a reporting division.',
        'Select Reporting division and Prepared scenario = Industrial demand −20%. Inspect the modeled exposure in <strong>07 Settings and evidence</strong>.',
        'Compare cash paths against Central in <strong>01 Overview</strong> or select Compare with in <strong>03 Scenario comparison</strong>. Read coverage in Overview or tab 03’s all-scenario summary, and customer receipts in <strong>02 Financing</strong> under Annual cash sources.',
        'Record the customer-contract and avoidable-cost evidence needed before updating the revenue forecast or evaluating a tariff response.',
      ],
      'rates': [
        'Read <strong>04 Customer bill detail</strong>. The account is fixed at 5,000 billable gallons per month equivalent, a 5/8-inch meter and one EDU where applicable; common wastewater rate 1.',
        'Select a Reporting division and Prepared scenario = Freeze 2026 tariffs. Overview compares with Central; use <strong>03 Scenario comparison</strong> for another explicit comparator.',
        'Compare bill components and bill paths with the cash and coverage results. An arithmetic pass does not establish financial-policy feasibility.',
        'Record tradeoffs and missing affordability or cost-allocation evidence. Arbitrary rates, account changes and live optimization are available only in the separate JavaScript planning environment.',
      ],
      'capital': [
        'Inspect <strong>05 Capital plan reconciliation</strong> and the City source difference. This reference view has its own scope, rather than changing with a prepared scenario.',
        'Compare Grants delayed two years and Additional borrowing separately against Central in <strong>03 Scenario comparison</strong>. Wastewater and City have grant exposure; Water may show no delay effect.',
        'Use <strong>02 Financing</strong> for sources, uses and funding, then <strong>10 Audit and integration</strong> for annual cash records. Check year-end cash throughout the horizon, not just 2031. Inspect debt remaining after 2031 in the <a href="../lca-waterworks/#decision-notes">JavaScript decision notes</a> or Power BI’s Audit &amp; integration page; Tableau does not display those terminal obligations.',
        'Record remaining debt and the timing or approval evidence needed before proposing a funding choice.',
      ],
    }

def render(edition):
    base = '' if edition == 'javascript' else '../lca-waterworks/'
    report = '#division-picker' if edition == 'javascript' else ('#report-title' if edition == 'powerbi' else '#tableau-report')
    mode = ('<strong>In this edition:</strong> change assumptions, compare scenarios and search a finite family of rate paths.' if edition == 'javascript' else '<strong>In this edition:</strong> filter and compare 33 prepared division/scenario cases. Use the <a href="../lca-waterworks/">JavaScript planner</a> for new assumptions and finite rate-path searches.')
    steps = ''.join(f'<li><strong>{name}</strong>{description}</li>' for name, description in STAGES)
    questions = []
    for q in QUESTIONS:
        walk = ''.join(f'<li>{step}</li>' for step in walkthroughs(edition)[q['key']])
        action = (f'<a href="{report}">Go to the report and follow these steps</a>' if edition != 'javascript' else '')
        questions.append(f'''<details class="ww-pathway" id="question-{q['key']}" name="business-question">
<summary>{q['title']}</summary><div class="ww-path-body">
<dl class="ww-driver-map"><div><dt>Drivers to investigate</dt><dd>{q['drivers']}</dd></div><div><dt>Financial consequences</dt><dd>{q['consequences']}</dd></div><div><dt>Decisions informed</dt><dd>{q['decisions']}</dd></div></dl>
<h3>Try this investigation</h3><ol class="ww-walkthrough">{walk}</ol>
<div class="ww-evidence"><p><strong>Evidence to obtain:</strong> {q['evidence']}</p><p><strong>Interpretation:</strong> {q['limit']}</p></div>
<div class="ww-actions">{action}<a href="{base}model.html#decision-record">Record the finding and next decision</a></div>
</div></details>''')
    return f'''{START}
<section class="ww-guide" id="purpose" aria-labelledby="ww-purpose-title">
<div class="ww-purpose"><div class="ww-purpose-grid">
<div class="ww-purpose-copy"><p class="ww-kicker">Exploratory business intelligence &amp; decision support</p>
<h2 id="ww-purpose-title">Understand the drivers. Test the choices.</h2>
<p>This lab provides a starting point for investigating what drives costs, revenue and customer bills, then translating those questions into financial scenarios and business decisions. Use the evidence to form hypotheses, test assumptions and compare the consequences of possible actions.</p>
<p class="ww-mode">{mode}</p><div class="ww-actions"><a href="#business-questions">Choose a business question</a><a href="{report}"{' data-ww-explore' if edition == 'javascript' else ''}>Go to {'the dashboard' if edition == 'javascript' else 'the report'}</a></div></div>
<aside class="ww-horizon" aria-labelledby="ww-horizon-title"><h3 id="ww-horizon-title">Annual planning · 2027–2031</h3>
<p>The financial model advances one year at a time, using the annual budget, capital schedules and historical evidence assembled for this demonstration. It does not resolve seasonality or cash shortfalls within a year. <strong>Monthly bill equivalents and quarterly invoice examples are not monthly or quarterly financial forecasts.</strong></p>
<a href="{base}model.html#time-horizon">Why annual, what it misses, and data needed next</a></aside>
</div>
<details class="ww-workflow" id="ww-workflow" open><summary>How to use the lab: from evidence to a decision</summary><ol class="ww-steps">{steps}</ol>
<p class="ww-loop">This is an iterative analytical workflow. A pattern suggests a question; it does not prove a cause. Monitoring describes the next evidence cycle, not a live data feed in this demonstration.</p></details></div>
<div class="ww-question-heading" id="business-questions"><h2>Start with a business question</h2><p>Open a pathway for the drivers, report steps and decisions it can inform.</p></div>
<div class="ww-questions">{''.join(questions)}</div>
<p class="ww-footnote">Keep observed evidence, hypotheses, scenario assumptions and recommended actions distinct. <a href="{base}model.html#decision-record">Use a short decision record</a> to carry the analysis into a review. Evidence cutoff: November 7, 2026; the approved 2027 budget and proposed 2027 tariff inputs retain their stated status.</p>
</section>
{END}'''

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for folder, edition in [('lca-waterworks', 'javascript'), ('lca-waterworks-powerbi', 'powerbi'), ('lca-waterworks-tableau', 'tableau')]:
        path = ROOT / folder / 'index.html'
        text = path.read_text(encoding='utf-8')
        if START not in text or END not in text:
            raise ValueError(f'Missing guidance markers: {path}')
        updated = re.sub(re.escape(START) + '.*?' + re.escape(END), lambda _: render(edition), text, flags=re.S)
        if args.check:
            if text != updated:
                raise SystemExit(f'Stale generated guidance: {folder}/index.html')
            print(f'Current: {folder}/index.html')
        else:
            path.write_text(updated, encoding='utf-8')
            print(f'Updated: {folder}/index.html')

if __name__ == '__main__':
    main()
