"""Render shared guidance into the three static hosts and companion guides.

Only text/navigation differs by edition. No financial inputs or provider URLs
are generated here. Run with --check to check that committed pages are current.
"""
import argparse
from html import escape
import json
from pathlib import Path
import re
from analytical_guide import render_analytical_callout, render_analytical_guide

ROOT = Path(__file__).resolve().parents[2]
START = '<!-- BEGIN SHARED DECISION GUIDE -->'
END = '<!-- END SHARED DECISION GUIDE -->'
CREDIT_START = '<!-- BEGIN DEVELOPMENT CREDIT -->'
CREDIT_END = '<!-- END DEVELOPMENT CREDIT -->'
CREDIT_DATA = ROOT / 'lca-waterworks/content/development-credit.json'
MANUAL_PAGE = ROOT / 'lca-waterworks/guide.html'
EXECUTIVE_GUIDE_DATA = ROOT / 'lca-waterworks/content/executive-guide.json'
EXECUTIVE_GUIDE_PAGE = ROOT / 'lca-waterworks/strategy.html'
ANALYTICAL_GUIDE_DATA = ROOT / 'lca-waterworks/content/analytical-guide.json'
ANALYTICAL_GUIDE_PAGE = ROOT / 'lca-waterworks/analysis.html'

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

def demand_pathways(edition, analytical_callout):
    """Explanatory pathways only: do not supply or change model assumptions."""
    base = '' if edition == 'javascript' else '../lca-waterworks/'
    def control(fragment, label):
        return link(fragment, label) if edition == 'javascript' else f'<a href="{base}#{fragment}">{label} in JavaScript</a>'
    history = (f'Inspect {link("customer-history-chart", "Water-volume trends by class")} for the relevant published water service area.' if edition == 'javascript' else
               'Inspect class volumes in <strong>06 Customers &amp; historical evidence</strong>.' if edition == 'powerbi' else
               'Inspect class volumes in <strong>06 Customers and history</strong>.')
    prepared = ('' if edition == 'javascript' else '<p class="ww-mode">This report can inspect history and compare prepared cases in 01 Overview and 03. The examples below are explanatory arithmetic, not additional prepared scenarios. Use the linked JavaScript controls for new assumptions; 07 records this report’s prepared settings.</p>')
    return f'''<section class="ww-demand" id="demand-drivers" aria-labelledby="ww-demand-title">
<div class="ww-question-heading"><h2 id="ww-demand-title">What drives water use?</h2><p>Ask what could cause the change before choosing a scenario.</p></div>
<p class="ww-demand-intro">Follow a possible explanation through evidence, an explicit demand assumption and a business decision. These are hypotheses to investigate, not findings about LCA or a fitted demand forecast.</p>
{prepared}{render_analytical_callout(analytical_callout, base)}<div class="ww-questions">
<details class="ww-pathway" name="demand-pathway" id="industrial-demand-pathway"><summary>What could change industrial demand?</summary><div class="ww-path-body">
<div class="ww-cause-grid">
<article><h3>Activity and production mix</h3><p>Could customer orders, operating hours, a change in products, expansion, closure or a shutdown explain the change?</p><p><strong>Check:</strong> matched-period output, operating schedules and documented facility events alongside purchased water.</p><p><strong>Decision to investigate:</strong> revise the demand outlook, assess customer concentration, or review the timing of capacity investment.</p></article>
<article><h3>Water per unit and supply mix</h3><p>Could process changes, cooling, reuse, leaks or a switch in water source change utility purchases while production stays steady or grows?</p><p><strong>Check:</strong> output and process-meter records; reconcile utility purchases, other supplies and reuse.</p><p><strong>Decision to investigate:</strong> distinguish efficiency gains from lost business before changing revenue or capacity assumptions.</p></article>
<article><h3>Timing and recorded data</h3><p>Could an estimated meter read, a different billing period or a customer-class change explain the apparent movement?</p><p><strong>Check:</strong> actual versus estimated readings, service dates, classification changes and contract scope.</p><p><strong>Decision to investigate:</strong> correct the comparison or establish the event’s duration before extrapolating it.</p></article>
</div>
<div class="ww-worked-example"><h3>Illustrative example: more production, less purchased water</h3><p>If output rises <strong>10%</strong> and purchased process water per unit falls <strong>15%</strong>, that process’s purchases change by <strong>1.10 × 0.85 − 1 = −6.5%</strong>.</p><p>This is hypothetical arithmetic for one process. Reconcile ancillary uses, other facilities and the relevant receipt exposure before setting a model assumption. An efficiency change and a temporary shutdown can call for different forecasts and follow-up decisions.</p></div>
<h3>Connect the investigation to a scenario</h3><ol class="ww-walkthrough">
<li>{history} Verify geography, class definitions and period before interpreting a trend.</li>
<li>Translate supported evidence into {control('industrialShock', 'Industrial usage shock')} and check {control('industrialShare', 'Industrial share of exposed usage')}. This share is a receipt-exposure proxy, not automatically the observed industrial share of gallons.</li>
<li>Compare customer receipts, annual cash and coverage with Central. The shock changes only exposed usage and add-on receipts; fixed and nonretail receipts remain separate. Investigate contracts and avoidable costs separately: a demand change does not automatically reduce operating payments.</li>
</ol><p class="ww-evidence"><strong>Time matters:</strong> the industrial shock is a level adjustment applied in every modeled year. It does not schedule a temporary shutdown or recovery. A dated event needs a separate time profile before it can be represented faithfully.</p>
<div class="ww-actions"><a href="{base}model.html#decision-record">Record the hypothesis, evidence and decision</a></div>
</div></details>
<details class="ww-pathway" name="demand-pathway" id="residential-demand-pathway"><summary>What could change residential usage?</summary><div class="ww-path-body">
<div class="ww-cause-grid">
<article><h3>Accounts and occupancy</h3><p>Could new connections, housing development, vacancies or changing occupancy explain the pattern?</p><p><strong>Check:</strong> consistent active-account counts, connection dates and housing/occupancy evidence. Published units served, homes and billing accounts are not interchangeable.</p><p><strong>Decision to investigate:</strong> separate customer-base growth from changing use per account when reviewing revenue and service-capacity plans.</p></article>
<article><h3>Use within the home</h3><p>Could household size, efficient fixtures, conservation, leaks or a response to prices explain changing use per account?</p><p><strong>Check:</strong> comparable meter-read periods, customer mix, tariff dates and documented program or repair changes.</p><p><strong>Decision to investigate:</strong> assess conservation, leak assistance or billing explanations before treating a trend as a lasting demand shift.</p></article>
<article><h3>Weather and outdoor use</h3><p>Could heat, rainfall, irrigation or restrictions explain seasonal changes?</p><p><strong>Check:</strong> aligned monthly usage, local weather and restriction dates; compare similar accounts and seasons.</p><p><strong>Decision to investigate:</strong> build a weather-aware annual demand assumption. Peak-capacity and seasonal cash decisions need finer time resolution.</p></article>
</div>
<div class="ww-worked-example"><h3>Illustrative example: more accounts, less total use</h3><p>If active residential accounts rise <strong>2%</strong> while annual gallons per account fall <strong>3%</strong>, residential class volume changes by <strong>1.02 × 0.97 − 1 = −1.06%</strong>.</p><p>Combine class volumes on the same baseline, geography and period before choosing a division-level assumption. A residential percentage alone does not describe every customer. The result can inform separate fixed-receipt and usage-receipt sensitivities.</p></div>
<h3>Connect the investigation to a scenario</h3><ol class="ww-walkthrough">
<li>{history} Separate the number of accounts from gallons per account; investigate competing explanations with matched records.</li>
<li>Use {control('customerGrowth', 'Exposed account growth')} for the supported change in the exposed fixed-receipt base. Use {control('volumeGrowth', 'Exposed total-volume growth')} for the reconciled exposed aggregate usage path, including the account effect once.</li>
<li>Compare annual receipts, cash and coverage. Document whether the evidence supports a lasting trend, a seasonal explanation or an unresolved hypothesis before proposing a rate, conservation or capacity response.</li>
</ol><p class="ww-evidence"><strong>Keep the scopes separate:</strong> changing {control('account-controls', 'the illustrative household account')} changes its bill only. It does not estimate residential-class demand or change the division’s demand assumptions.</p>
<div class="ww-actions"><a href="{base}model.html#decision-record">Record the hypothesis, evidence and decision</a></div>
</div></details></div>
<details class="ww-demand-method"><summary>Translate causes into assumptions without counting an effect twice</summary>
<p>Account growth adjusts exposed fixed receipts; total-volume growth adjusts exposed usage and add-on receipts. Include the account effect once in the aggregate volume estimate. If that estimate already includes an industrial change or price response, use either the combined estimate or the separate shock/elasticity controls for that effect. Applying both counts it twice. Reconcile the residual assumption to the model’s reference path.</p>
<p>{control('elasticity', 'Volumetric price elasticity')} is an optional assumed sensitivity, not an estimated class-specific response. Aggregate gallons, historical class revenue shares and exposed receipts need a documented mapping; they are not interchangeable measures.</p>
<p>Monthly operational evidence can support an annual assumption without turning this into a monthly financial model. Keep private account or facility records in a governed environment; this public demonstration uses public evidence and declared assumptions. <a href="{base}model.html#demand-assumptions">Read the demand-to-model mapping</a>.</p>
</details>
<p class="ww-source-note">General background: <a href="https://www.epa.gov/sustainability/lean-water-toolkit-chapter-2">EPA on industrial water use and production efficiency</a>; <a href="https://www.epa.gov/watersense/when-its-hot">EPA on weather and outdoor use</a>. These explain mechanisms to investigate; they do not establish LCA-specific causes or change the model’s November 7, 2026 evidence cutoff.</p>
</section>'''

def render_executive_callout(callout, base):
    return f'''<aside class="ww-executive-guide" aria-labelledby="ww-executive-title">
<div><h3 id="ww-executive-title">{escape(callout['title'])}</h3><p>{escape(callout['text'])}</p></div>
<a href="{base}strategy.html">{escape(callout['link_label'])}</a>
</aside>'''


def render_credit_note(credit, style, base=''):
    return (f'<p class="{style}">{escape(credit["short_credit"])} '
            f'<a href="{base}guide.html#development">{escape(credit["title"])}</a></p>')


def render_development_section(credit):
    paragraphs = '\n'.join(f'<p>{escape(paragraph)}</p>' for paragraph in credit['paragraphs'])
    return f'''{CREDIT_START}
<section id="development" aria-labelledby="development-title">
<h2 id="development-title">{escape(credit['title'])}</h2>
{paragraphs}
</section>
{CREDIT_END}'''


def render_executive_guide(guide, credit_note):
    sources = {source['id']: source for source in guide['sources']}

    def source_note(section):
        links = (f'<a href="#source-{escape(key)}">{escape(sources[key]["title"])}</a>'
                 for key in section['source_ids'])
        return f'<p class="strategy-meta">Public references · {" · ".join(links)}</p>'

    def definitions(items):
        return '\n'.join(f'<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>'
                         for label, value in items)

    def render_page(page, additional=''):
        cards = []
        for card in page['cards']:
            paragraphs = ''.join(f'<p>{escape(paragraph)}</p>' for paragraph in card['paragraphs'])
            reference = card.get('strategy_reference')
            plan_reference = f'<p class="strategy-meta">{escape(reference)}</p>' if reference else ''
            cards.append(f'<article class="strategy-card"><h3>{escape(card["title"])}</h3>{plan_reference}{paragraphs}</article>')
        card_markup = '\n'.join(cards)
        bridge = f'<p>{escape(page["model_bridge"])}</p>' if 'model_bridge' in page else ''
        return f'''<section class="strategy-section" id="{escape(page['id'])}">
<h2>{escape(page['title'])}</h2>
<p>{escape(page['intro'])}</p>
<div class="strategy-grid">
{card_markup}
</div>
<div class="strategy-callout"><h3>{escape(page['closing_title'])}</h3><p>{escape(page['closing'])}</p>{bridge}</div>
{additional}
{source_note(page)}
</section>'''

    framework = guide['framework']
    design, metrics, pilot = guide['pages']
    initiatives = guide['initiatives']
    initiative_cards = []
    for row in initiatives['rows']:
        fields = definitions([
            ('Executive design question', row['design_decision']),
            ('Implementation record', row['implementation_record']),
            ('What changes for employees', row['employee_effect']),
        ])
        initiative_cards.append(f'''<article class="strategy-card">
<h3>{escape(row['name'])}</h3><p class="strategy-meta">{row['targets']} targets in the July 2026 report</p>
<dl>{fields}</dl></article>''')
    initiative_markup = '\n'.join(initiative_cards)

    worked_pilot = guide['pilot_example']
    pilot_fields = definitions([
        ('Decision', worked_pilot['decision']),
        ('Ownership and authority', worked_pilot['ownership']),
        ('Measures and baseline', worked_pilot['measures']),
        ('Procedure and exceptions', worked_pilot['procedure']),
        ('Resources', worked_pilot['resources']),
        ('Review and escalation', worked_pilot['review']),
        ('Decision and follow-up', worked_pilot['closure']),
    ])
    pilot_example = f'''<article class="strategy-card strategy-example" id="worked-pilot">
<h3>{escape(worked_pilot['title'])}</h3>
<p>{escape(worked_pilot['basis'])}</p>
<dl>{pilot_fields}</dl>
{source_note(worked_pilot)}
</article>'''
    metric = guide['metric_example']
    metric_fields = definitions([
        ('Decision', metric['decision']),
        ('Formula', metric['formula']),
        ('Scope and denominator', metric['scope']),
        ('Source records and quality checks', metric['data']),
        ('Balancing checks', metric['balance']),
        ('Target and escalation threshold', metric['target']),
        ('Response and follow-up', metric['response']),
    ])
    metric_example = f'''<article class="strategy-card strategy-example">
<h3>{escape(metric['title'])}</h3>
<dl>{metric_fields}</dl>
<p class="strategy-meta">{escape(metric['limit'])}</p>
</article>'''
    metric_examples = '\n'.join((pilot_example, metric_example))
    financial = guide['financial_example']
    financial_fields = definitions([
        ('Investigate the cause', financial['investigation']),
        ('Translate the evidence into an assumption', financial['translation']),
        ('Choose the planning control', financial['controls']),
        ('Record the management decision', financial['decision']),
    ])
    charter = guide['charter']
    charter_fields = '\n'.join(f'<div><dt>{escape(field["label"])}</dt><dd>{escape(field["prompt"])}</dd></div>'
                               for field in charter['fields'])
    use = guide['edition_use']
    source_entries = '\n'.join(
        f'<li id="source-{escape(item["id"])}"><a href="{escape(item["url"])}">{escape(item["title"])}</a>'
        f' <span class="strategy-meta">· {escape(item["locator"])}. {escape(item["supports"])}</span></li>'
        for item in guide['sources']
    )

    return f'''<!doctype html>
<!-- Generated by scripts/build-decision-guide.py from content/executive-guide.json and content/development-credit.json. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(guide['subtitle'])}">
<title>WaterWorks | Executive strategy implementation guide</title>
<link rel="canonical" href="https://nwags.com/lca-waterworks/strategy.html">
<link rel="stylesheet" href="site-notice.css?v=010">
<link rel="stylesheet" href="strategy.css?v=20261130">
</head>
<body>
<a class="skip-link" href="#main">Skip to the executive guide</a>
<aside class="independence-banner" role="note" aria-label="Independence and scope"><p><strong>Independent educational exercise — not affiliated with or endorsed by Lehigh County Authority (LCA).</strong> {escape(guide['status'])}</p></aside>
<header class="strategy-header"><div class="strategy-bar">
<a class="strategy-brand" href="./">WaterWorks</a>
<nav class="strategy-editions" aria-label="Dashboard editions">
<a href="./">JavaScript planner</a><a href="../lca-waterworks-powerbi/">Power BI report</a><a href="../lca-waterworks-tableau/">Tableau dashboard</a><a href="analysis.html">Driver analysis guide</a>
</nav>
</div></header>
<main class="strategy-main" id="main" tabindex="-1">
<div class="strategy-hero">
<p class="strategy-audience">{escape(guide['audience'])}</p>
<h1>{escape(guide['title'])}</h1>
<p>{escape(guide['subtitle'])}</p>
{credit_note}
<nav class="strategy-nav" aria-label="On this page">
<a href="#{escape(design['id'])}">Strategic priorities</a><a href="#initiatives">2026 initiatives</a><a href="#{escape(metrics['id'])}">Metrics and procedures</a><a href="#worked-pilot">Worked pilot</a><a href="#{escape(pilot['id'])}">Pilot and review</a><a href="#financial-example">Financial handoff</a><a href="#sources">Sources</a><a href="#charter">Implementation charter</a>
</nav>
</div>
<section class="strategy-section" id="framework">
<h2>{escape(framework['title'])}</h2>
<p>{escape(framework['text'])}</p>
<p>{escape(framework['existing_practice'])}</p>
{source_note(framework)}
</section>
{render_page(design)}
<section class="strategy-section" id="initiatives">
<h2>{escape(initiatives['title'])}</h2>
<p>{escape(initiatives['note'])}</p>
{source_note(initiatives)}
<div class="strategy-grid">
{initiative_markup}
</div>
</section>
{render_page(metrics, metric_examples)}
{render_page(pilot)}
<section class="strategy-section" id="financial-example">
<h2>{escape(financial['title'])}</h2>
<div class="strategy-card strategy-example"><dl>{financial_fields}</dl></div>
</section>
<section class="strategy-section" id="dashboards">
<h2>{escape(use['title'])}</h2>
<p>{escape(use['text'])}</p>
<div class="strategy-grid">
<article class="strategy-card"><h3>JavaScript planner</h3><p>{escape(use['javascript'])}</p><p><a href="./#scenario-controls">Open annual scenario controls</a></p></article>
<article class="strategy-card"><h3>Power BI and Tableau</h3><p>{escape(use['native'])}</p><p><a href="../lca-waterworks-powerbi/">Open Power BI</a> · <a href="../lca-waterworks-tableau/">Open Tableau</a></p></article>
</div>
<p class="strategy-callout">{escape(use['time_limit'])} <a href="model.html#time-horizon">Read about the annual model scope</a>.</p>
</section>
<section class="strategy-section" id="sources">
<h2>Public source evidence</h2>
<ul class="strategy-sources">
{source_entries}
</ul>
</section>
<section class="strategy-section strategy-charter" id="charter">
<h2>{escape(charter['title'])}</h2>
<p>{escape(charter['intro'])}</p>
<dl>{charter_fields}</dl>
</section>
</main>
</body>
</html>
'''


def render(edition, executive_callout, analytical_callout, credit):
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
<div class="ww-actions">{action}{'<a href="#demand-drivers">Explore what could cause a demand change</a>' if q['key'] in ('demand', 'rates') else ''}<a href="{base}model.html#decision-record">Record the finding and next decision</a></div>
</div></details>''')
    return f'''{START}
<section class="ww-guide" id="purpose" aria-labelledby="ww-purpose-title">
<div class="ww-purpose"><div class="ww-purpose-grid">
<div class="ww-purpose-copy"><p class="ww-kicker">Exploratory business intelligence &amp; decision support</p>
<h2 id="ww-purpose-title">Understand the drivers. Test the choices.</h2>
<p>This lab provides a starting point for investigating what drives costs, revenue and customer bills, then translating those questions into financial scenarios and business decisions. Use the evidence to form hypotheses, test assumptions and compare the consequences of possible actions.</p>
<p class="ww-mode">{mode}</p>
{render_credit_note(credit, 'ww-mode', base)}
<div class="ww-actions"><a href="#business-questions">Choose a business question</a><a href="#demand-drivers">What drives water use?</a><a href="{report}"{' data-ww-explore' if edition == 'javascript' else ''}>Go to {'the dashboard' if edition == 'javascript' else 'the report'}</a></div></div>
<aside class="ww-horizon" aria-labelledby="ww-horizon-title"><h3 id="ww-horizon-title">Annual planning · 2027–2031</h3>
<p>The financial model advances one year at a time, using the annual budget, capital schedules and historical evidence assembled for this demonstration. It does not resolve seasonality or cash shortfalls within a year. <strong>Monthly bill equivalents and quarterly invoice examples are not monthly or quarterly financial forecasts.</strong></p>
<a href="{base}model.html#time-horizon">Why annual, what it misses, and data needed next</a></aside>
</div>
{render_executive_callout(executive_callout, base)}
<details class="ww-workflow" id="ww-workflow" open><summary>How to use the lab: from evidence to a decision</summary><ol class="ww-steps">{steps}</ol>
<p class="ww-loop">This is an iterative analytical workflow. A pattern suggests a question; it does not prove a cause. Monitoring describes the next evidence cycle, not a live data feed in this demonstration.</p></details></div>
<div class="ww-question-heading" id="business-questions"><h2>Start with a business question</h2><p>Open a pathway for the drivers, report steps and decisions it can inform.</p></div>
<div class="ww-questions">{''.join(questions)}</div>
{demand_pathways(edition, analytical_callout)}
<p class="ww-footnote">Keep observed evidence, hypotheses, scenario assumptions and recommended actions distinct. <a href="{base}model.html#decision-record">Use a short decision record</a> to carry the analysis into a review. Evidence cutoff: November 7, 2026; the approved 2027 budget and proposed 2027 tariff inputs retain their stated status.</p>
</section>
{END}'''

def replace_section(path, start, end, markup):
    text = path.read_text(encoding='utf-8')
    pattern = re.escape(start) + '.*?' + re.escape(end)
    updated, count = re.subn(pattern, lambda _: markup, text, flags=re.S)
    if count != 1:
        raise ValueError(f'Expected one guidance section: {path}')
    return updated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    guide = json.loads(EXECUTIVE_GUIDE_DATA.read_text(encoding='utf-8'))
    analytical = json.loads(ANALYTICAL_GUIDE_DATA.read_text(encoding='utf-8'))
    credit = json.loads(CREDIT_DATA.read_text(encoding='utf-8'))
    credit_note = render_credit_note(credit, 'strategy-meta')
    outputs = {
        EXECUTIVE_GUIDE_PAGE: render_executive_guide(guide, credit_note),
        ANALYTICAL_GUIDE_PAGE: render_analytical_guide(analytical, credit_note),
        MANUAL_PAGE: replace_section(MANUAL_PAGE, CREDIT_START, CREDIT_END, render_development_section(credit)),
    }
    for folder, edition in [('lca-waterworks', 'javascript'), ('lca-waterworks-powerbi', 'powerbi'), ('lca-waterworks-tableau', 'tableau')]:
        path = ROOT / folder / 'index.html'
        updated = render(edition, guide['callout'], analytical['callout'], credit)
        outputs[path] = replace_section(path, START, END, updated)
    for path, updated in outputs.items():
        name = path.relative_to(ROOT)
        if args.check:
            if not path.is_file() or path.read_text(encoding='utf-8') != updated:
                raise SystemExit(f'Stale generated guidance: {name}')
            print(f'Current: {name}')
        else:
            path.write_text(updated, encoding='utf-8')
            print(f'Updated: {name}')

if __name__ == '__main__':
    main()
