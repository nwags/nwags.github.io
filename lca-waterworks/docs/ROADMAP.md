# Staged delivery plan

## Current milestone — underlying demand guidance prepared, November 29, 2026

PR #7 was merged by the owner and its purpose, workflow and annual-limit guidance is verified live on all three website routes. The current follow-up adds **What drives water use?** with industrial and residential hypotheses, evidence checks, business decisions and two clearly hypothetical examples. Control mapping preserves account/volume scope and counts each effect once. General EPA background is distinct from the retained LCA evidence cutoff.

Website implementation and focused validation are complete as recorded in STATE.md. Next: owner review and publication of this follow-up. Native V2 candidates contain both Purpose and Demand drivers pages; Desktop review is deferred at the owner’s request. Keep numerical evidence, scenarios and provider identities stable. Causal estimation, class-level demand forecasting, dated operational events and subannual cash modeling remain evidence-dependent future work.

## Shared guidance maintenance

Edit `scripts/build-decision-guide.py`, regenerate the three committed host sections, and run its `--check` mode. Shared styling and disclosure preference are in `decision-guide.css` and `decision-guide.js`. Model methodology and source availability belong in the existing methodology/data guide, with the business-facing explanation in `model.html`. Avoid claiming that a new guide implements a new financial calculation.

## Prior milestone — expanded Tableau release published

The owner prioritized broad populated coverage before exhaustive refinement. T02a opened in Desktop with populated comparison and bill-detail views. November 16, 2026 owner screenshots show Overview and Customer bill detail inside the existing companion website, with expanded tab navigation. Publication is no longer pending. STATE.md records the verification boundary: not every hosted page or audit row has been inspected.

Preserve the working `WaterWorksOverviewandFinancing/01Overview` identity and three parallel websites. Reconcile stale two-dashboard descriptions; do not request another upload, rename the provider item or repeat extract/format repairs merely to confirm this milestone.

## Coverage and incremental refinements

| Area | Expanded workbook coverage | Follow-up, not a publication prerequisite |
|---|---|---|
| 01 Overview | Headline measures and Central-reference charts; owner-hosted evidence | Planning-status presentation and excess vertical space. |
| 02 Financing | Sources/uses, borrowing/grants, reserves and paired funding | Additional period-bridge presentation. |
| 03 Scenario comparison | Independent comparator, bill/cash paths, difference cards and all-preset summary; owner Desktop evidence | Styling and additional comparison modes. |
| 04 Customer bill detail | Quarterly components, exact lines and monthly/quarterly/annual cards; owner Desktop and hosted evidence | Table widths; arbitrary account selection is not implemented. |
| 05 Capital reconciliation | Division program, detailed/condensed amounts and administration bridge | Project drilldowns; retain City 2029's $5.6m discrepancy. |
| 06 Customers/history | Service-area volume/units, division expenses and revenue classes | Readability and geography/denominator explanations. |
| 07 Settings/evidence | Prepared settings, assumptions, descriptions and identity | Friendly input-key labels. |
| 08 Rules/agreements | Scope/evidence/implementation/status/source register | Long-text formatting; no new legal certification. |
| 09 Glossary/sources | Fifty glossary records and twenty-one references | Column widths and source-link presentation. |
| 10 Audit/integration | All-case audit, annual ledger and synthetic ERP mapping | Hosted audit review and period detail; no live ERP. |

Standalone **Acceptance - all 33 cases** remains the eleventh tab. This matrix describes workbook contents, not independent inspection of every hosted view. T01d's all-case native pass is not a new T02a audit execution.

## Next work

1. Reconcile host/homepage copy while preserving embed URLs, loader, notices and other editions. Verify static contracts and deployment separately.
2. Keep the release live while collecting specific defects. Correct material errors first; group cosmetic table/label refinements rather than repeatedly withholding the report.
3. Use separate working copies for later workbook changes. Retain a successful checkpoint, briefly check opening and representative changed views, and test calculations when they change.
4. Inspect remaining hosted pages, audit rows and mobile behavior incrementally. No exhaustive screenshot collection is required merely to acknowledge the successful publication.

## Preserved analytical boundaries

Reuse Power BI v09's snapshot and validated annual/chart extracts. Keep annual financial records separate from invoice-component and historical grains. Do not pool division funds, sum cash-balance stocks or add published subtotals to their components. Negative cash/days remain scenario shortfalls.

Overview uses Central; tab 03 offers an independent comparator. Prepared settings are not arbitrary what-if calculations or live optimization. Historical service areas are not financial divisions. Preserve the fixed account, November 7, 2026 cutoff, 2027–2031 horizon and independence disclosures.

JavaScript retains editable assumptions/finite optimization; Power BI and Tableau display prepared results. Layouts and interactions need not be pixel-identical. The older v08 Power BI engine remains development work, not a publication prerequisite.

## Execution and governance

Use one integration stream for overlapping workbook/extract definitions. Routine copy/layout work does not warrant parallel competing writers; aggregation, schema, financial semantics and security require stronger review. Claim review, tests, commits and deployments only from observed evidence. Native workbooks, extracts and private records stay outside this public repository.

The previous candidate-publication plan is retained at https://github.com/nwags/nwags.github.io/blob/38bb76b6e0ed9c6e3656f5d64863fd730dea218c/lca-waterworks/docs/ROADMAP.md. Its publication-pending state is superseded, not its broader analytical intent.

Production requires governed ERP extracts, complete debt schedules, executed agreements, reviewed allocations and authorized internal evidence. Public portfolio publication does not establish those. Provider-side removal/restriction is needed to withdraw direct access; removing the embed alone is insufficient.
