# Staged delivery plan

## Current milestone — native V3 publication approved, November 29, 2026

PR #7 and PR #8 are merged and their purpose, workflow, annual-limit and **What drives water use?** guidance is live on all three website routes. Native V3 adds **00 Purpose & decisions** and **00 Demand drivers**, makes the deeper driver groups explicit, and resolves the targeted guide/selector/table presentation findings. The owner completed targeted Desktop review and approved publication. General EPA background remains distinct from the retained LCA evidence cutoff.

Approved V3 scope is **12 Power BI pages** and **12 Tableau dashboards plus standalone Acceptance - all 33 cases**, for **13 visible Tableau tabs**. Provider replacement has not yet been observed. Prepare the matching website copy in a draft PR and release it only after the approved native packages replace the existing provider reports. Keep numerical evidence, scenarios and provider identities stable. Causal estimation, class-level demand forecasting, dated operational events and subannual cash modeling remain evidence-dependent future work.

## Shared guidance maintenance

Edit `scripts/build-decision-guide.py`, regenerate the three committed host sections, and run its `--check` mode. Shared styling and disclosure preference are in `decision-guide.css` and `decision-guide.js`. Model methodology and source availability belong in the existing methodology/data guide, with the business-facing explanation in `model.html`. Avoid claiming that a new guide implements a new financial calculation.

## Prior milestone — T02a Tableau release published, November 16, 2026

The owner prioritized broad populated coverage before exhaustive refinement. T02a opened in Desktop with populated comparison and bill-detail views. November 16, 2026 owner screenshots showed Overview and Customer bill detail inside the existing companion website, with expanded tab navigation. That T02a publication was observed; the current V3 replacement is a separate pending step. STATE.md records the verification boundary: not every hosted page or audit row has been inspected.

Preserve the working `WaterWorksOverviewandFinancing/01Overview` identity and three parallel websites. Reconcile stale two-dashboard descriptions; do not request another upload, rename the provider item or repeat extract/format repairs merely to confirm this milestone.

## Approved V3 coverage and incremental refinements

| Area | Approved workbook coverage | Follow-up after provider replacement |
|---|---|---|
| 01 Overview | Headline measures and Central-reference charts; prior T02a hosted evidence | Planning-status presentation and excess vertical space. |
| 00 Purpose & decisions | Exploratory workflow, business questions and annual-model limits; V3 Desktop review complete | Observe the guide at the existing provider identity. |
| 00 Demand drivers | Industrial/residential cause groups, evidence checks, examples and annual input/decision mapping; V3 Desktop review complete | Observe the guide at the existing provider identity. |
| 02 Financing | Sources/uses, borrowing/grants, reserves and paired funding | Additional period-bridge presentation. |
| 03 Scenario comparison | Independent comparator, bill/cash paths, difference cards and all-preset summary; V3 summary text fit reviewed in Desktop | Additional comparison modes. |
| 04 Customer bill detail | Quarterly components, exact lines and monthly/quarterly/annual cards; V3 bill-label width reviewed in Desktop | Arbitrary account selection is not implemented. |
| 05 Capital reconciliation | Division program, detailed/condensed amounts and administration bridge | Project drilldowns; retain City 2029's $5.6m discrepancy. |
| 06 Customers/history | Service-area volume/units, division expenses and revenue classes | Readability and geography/denominator explanations. |
| 07 Settings/evidence | Prepared settings, assumptions, descriptions and identity | Friendly input-key labels. |
| 08 Rules/agreements | Scope/evidence/implementation/status/source register | Long-text formatting; no new legal certification. |
| 09 Glossary/sources | Fifty glossary records and twenty-one references | Column widths and source-link presentation. |
| 10 Audit/integration | All-case audit, annual ledger and synthetic ERP mapping | Hosted audit review and period detail; no live ERP. |

Standalone **Acceptance - all 33 cases** brings V3 to thirteen visible tabs. This matrix describes the approved workbook contents, not observed V3 provider replacement or independent inspection of every hosted view. Prior all-case native passes are not a new V3 audit execution.

## Next work

1. Replace the existing provider reports with the owner-approved V3 packages, preserving their identities, and observe the new guide tabs.
2. After provider replacement is observed, reconcile STATE.md and merge the prepared host/homepage scope copy. Preserve embed URLs, loader, notices and other editions; verify the later Pages deployment separately.
3. Keep the release available while collecting specific defects. Use separate working copies, retain successful checkpoints and test calculations when they change.
4. Inspect remaining hosted pages, audit rows and mobile behavior incrementally. The completed targeted Desktop review does not require another exhaustive screenshot collection.

## Preserved analytical boundaries

Reuse Power BI v09's snapshot and validated annual/chart extracts. Keep annual financial records separate from invoice-component and historical grains. Do not pool division funds, sum cash-balance stocks or add published subtotals to their components. Negative cash/days remain scenario shortfalls.

Overview uses Central; tab 03 offers an independent comparator. Prepared settings are not arbitrary what-if calculations or live optimization. Historical service areas are not financial divisions. Preserve the fixed account, November 7, 2026 cutoff, 2027–2031 horizon and independence disclosures.

JavaScript retains editable assumptions/finite optimization; Power BI and Tableau display prepared results. Layouts and interactions need not be pixel-identical. The older v08 Power BI engine remains development work, not a publication prerequisite.

## Execution and governance

Use one integration stream for overlapping workbook/extract definitions. Routine copy/layout work does not warrant parallel competing writers; aggregation, schema, financial semantics and security require stronger review. Claim review, tests, commits and deployments only from observed evidence. Native workbooks, extracts and private records stay outside this public repository.

The earlier T02a candidate-publication plan is retained at https://github.com/nwags/nwags.github.io/blob/38bb76b6e0ed9c6e3656f5d64863fd730dea218c/lca-waterworks/docs/ROADMAP.md. Its publication-pending state was superseded by the November 16 T02a evidence, not by an observation of the still-pending V3 replacement.

Production requires governed ERP extracts, complete debt schedules, executed agreements, reviewed allocations and authorized internal evidence. Public portfolio publication does not establish those. Provider-side removal/restriction is needed to withdraw direct access; removing the embed alone is insufficient.
