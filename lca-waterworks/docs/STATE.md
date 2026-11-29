# Project state

## Current intent — November 29, 2026

- Repository: `nwags/nwags.github.io`; working branch: `work/lca-demand-drivers-20261129`.
- Last verified publication: `f5ea231443a7a44a94139ee44f9d56200536bb2d` on `main`, the owner’s merge of [PR #7](https://github.com/nwags/nwags.github.io/pull/7). [Pages deployment 46291808568](https://github.com/nwags/nwags.github.io/actions/runs/46291808568) succeeded; the purpose/annual-limit guidance is verified live on all three website routes.
- Current milestone: add industrial and residential “what could cause this?” pathways that connect hypotheses, evidence, model assumptions and business decisions.
- Higher-level purpose: help an analyst investigate the causes behind a demand assumption before interpreting its financial consequences.
- JavaScript interface: 0.4. Reference model: 0.2.0; scenario schema: 2.0; financial evidence cutoff: November 7, 2026; annual horizon: 2027–2031.
- Preserve separate funds, all numerical inputs/calculations, prepared cases, existing provider identities and public-data boundaries. Native archives remain outside this public repository.

## Completed

- Shared **What drives water use?** section on all three website routes, linked from the purpose panel and relevant business questions.
- Industrial pathway: customer activity/production mix, purchased water intensity/reuse/supply mix, and timing or recorded-data changes. Each links a hypothesis to evidence and a decision to investigate.
- Residential pathway: active accounts/occupancy, use within the home, and weather/outdoor use. It separates customer-base growth from gallons per account.
- Two explicitly hypothetical examples: 10% more output and 15% less purchased process water per unit give −6.5% for that process; 2% more residential accounts and 3% lower use per account give −1.06% residential class volume.
- Edition-specific links to existing JavaScript controls and native report pages. Prepared BI reports do not claim to calculate either new example.
- Clear rules for matching class/geographic scope, mapping gallons to receipt exposure, counting each demand effect once, and keeping illustrative household bills separate from division receipts.
- Model explanation, manual, data guide and methodology explain the demand-to-assumption mapping and annual timing limits. EPA background supports general mechanisms without changing LCA evidence or the financial cutoff.
- Native V2 candidates preserve Overview as first/active and add **00 Purpose & decisions** plus **00 Demand drivers**. The prior purpose-only candidates remain fallback artifacts.

## Verification observed

- This follow-up: 6 Power BI and 12 Tableau host/navigation tests passed. Shared generation `--check`, whitespace checks and an independent review of 153 local HTML/Markdown fragments passed; dynamic control IDs were checked against the application.
- Browser: industrial guidance inspected at desktop width; expanded residential guides inspected in three 390-pixel iframe viewports. All three documents had 375-pixel content/scroll widths, with stacked cause cards and no horizontal document overflow. This is browser viewport verification, not a physical-device test.
- Browser: Industrial share, Water-volume trends, Exposed total-volume growth and Volumetric price elasticity links selected the correct view/control, opened containing disclosures and preserved the selected Industrial demand scenario. A full-page Power BI-to-JavaScript link opened the volume control via its initial fragment.
- Financial engine, app/navigation module, chart module, numerical data and Tableau loader are byte-unchanged from the published baseline. The 38 financial/model/chart passes recorded for PR #7 remain prior validation; no new financial test run is claimed for this explanatory follow-up.
- Native V2: 29 changed/added Power BI JSON files pass vendor schemas; all 31 semantic-model files remain byte-identical. Tableau preserves all 19 Hyper extracts, 19 CSVs, 37 worksheets, 345 calculation elements and four parameters. The comparative XSD check retains the same existing workbook-root diagnostic.
- Native archives pass integrity checks and reproduce byte-for-byte. Static text/layout checks are separate from native application rendering, which remains UNVERIFIED. Provider replacement was NOT PERFORMED.
- Independent analytical review checked hypothesis framing, both calculations, receipt scope, annual timing, actual control/page names and the two general EPA references.

## Deviation

The published PR #7 guidance explained the financial effect of demand changes more fully than their possible causes. This follow-up adds the missing investigative layer. It introduces no causal estimator, customer-class forecasting engine, new prepared scenario or change to the annual equations. Native guides use a second page so the new material does not crowd the purpose guide.

## Risks / open items

- Hypotheses are not measured LCA causes. Class volumes, historical revenue shares and modeled receipt exposure have different denominators.
- Industrial shock is a level factor repeated in every modeled year; a dated shutdown/recovery needs a different time profile. Monthly operating evidence can support an annual assumption without providing a monthly financial forecast.
- The analyst must include account growth once in an aggregate volume estimate and avoid applying an industrial or price effect through both that estimate and a separate control.
- Native Desktop opening/text-fit review is deferred at the owner’s request. Structural checks do not establish native rendering.
- PR #7 remains live. The demand-driver follow-up is prepared for owner review; provider identities stay stable. Reconcile host scope/page-count labels when native V2 reports are eventually published.

## State and next objective

**Demand-driver implementation ready for review; publication pending.** Review and merge the website follow-up. Resume the deferred native opening/visual review, then replace provider reports only after successful review and authorization. Preserve the November 7 model evidence cutoff and known-good native source files.

---

## Prior release context

- Repository `nwags/nwags.github.io`, branch `main`; publication-copy baseline `38bb76b6e0ed9c6e3656f5d64863fd730dea218c`.
- Preserve three parallel public routes: `/lca-waterworks/`, `/lca-waterworks-powerbi/`, `/lca-waterworks-tableau/`.
- Reference model 0.2.0; JavaScript interface 0.3; horizon 2027–2031; evidence cutoff November 7, 2026.
- Owner priority: publish broad populated Tableau coverage before exhaustive presentation refinement. Opening and material calculation errors block publication; cosmetic issues are follow-up work.
- Native workbooks, extracts and private execution records remain outside this public repository. Only public/synthetic information belongs in public BI models.

## Latest milestone — expanded Tableau publication observed, November 16, 2026

Owner screenshots show the expanded workbook inside the existing companion website. This supersedes the earlier unopened-candidate and publication-pending states.

### Observed evidence

- Expanded tab navigation includes visible numbered tabs 01–08 and an overflow arrow. Not every tab fits in the screenshot.
- Hosted **01 Overview**, Suburban Water / Central: $38.30 monthly equivalent, 27.2 minimum cash days, 1.53 coverage proxy and $43,516,250 capital.
- Hosted **04 Customer bill detail**, City Division / Historical trend: $126.58 monthly equivalent, $379.73 quarterly and $1,518.92 annual, with populated quarterly component bars and exact invoice-line rows.
- Host and native independence notices are visible. Static screenshots alone do not demonstrate scroll behavior or every interaction.
- Earlier owner Desktop screenshots of T02a showed populated scenario comparison and customer detail, establishing native opening and these sampled calculations.

The current embed identity remains `WaterWorksOverviewandFinancing/01Overview`; it is not renamed or replaced. These observations establish expanded hosted delivery, not the exact overwrite sequence, remote binary checksum, every hosted tab or scenario, a fresh all-33 T02a audit run, or the sign-in state of these particular screenshots. No further upload or opening-repair cycle is required merely to repeat this milestone.

### Website reconciliation

Updated Tableau host headings and scope to **WaterWorks: Tableau Scenario Explorer** and **10 dashboards + arithmetic audit**. Removed the obsolete two-dashboard/planned-view wording. Overview still compares with Central; tab 03 permits an independent comparator. Homepage Tableau description now reflects the expanded edition.

Provider URLs, embed parameters, loader, CSS, shared notice and reciprocal navigation are unchanged. No Tableau workbook, extract, financial data, formulas, JavaScript application, Power BI report or Excel file changed. Updated host tests and roadmap. Check this commit's Pages deployment separately from the write and provider evidence.

### Observed authoring checks

- Reopened the exact delivered T02a: SHA-256 `460a82ac60c10b7f81b755d3118c97397d825fb853c41add312dc22a29cf8191`; ten dashboards, 37 worksheets and nineteen Hyper files.
- Edited HTML/test baselines match current repository Git blob hashes before modification.
- Eight Tableau host contracts and six Power BI embed contracts passed. The latter use the previously retrieved embed fixture; no new Power BI Service test is claimed.
- Additional guards preserve all provider links, parameters, scripts and the host disclosure.
- Six offline Chromium layout cases passed: Tableau host and homepage at 1440x1000, 768x1024 and 390x844. Checked overflow, host sticky notice and stacked homepage links. External resources were blocked; this did not run Tableau's remote report.
- No financial or native Tableau tests were rerun for this copy-only update. Current owner screenshots and earlier database checks remain distinct evidence.

## Expanded release scope

Ten dashboards: Overview; Financing; Scenario comparison; Customer bill detail; Capital plan reconciliation; Customers and history; Settings and evidence; Rules and agreements; Glossary and sources; Audit and integration. Standalone **Acceptance - all 33 cases** is the eleventh intended visible tab. Supporting worksheets remain hidden from ordinary navigation, not deleted. Hosted pages outside supplied screenshots remain uninspected here.

Three divisions x eleven scenarios x five years = 165 annual records. Overview uses Central; independent comparison is on tab 03. Bills distinguish quarterly invoice lines from annual/monthly equivalents. Historical service-area selection is separate from financial reporting division. No arbitrary financial recalculation, live optimizer or live Munis connection.

Retain the November 7 cutoff and fixed account: 5,000 monthly gallons equivalent, 5/8-inch meter, one EDU where applicable, common wastewater rate 1. Negative cash/days remain modeled shortfalls, not clipped to zero. Arithmetic reconciliation is not financial-policy feasibility or authority to adopt rates or borrow.

## Retained repair and data evidence

T02 failed native opening with one misplaced source-style block and fourteen unsupported text-wrap hints. T02a moved the block and removed those hints only. Nineteen extracts and nineteen CSVs, 345 calculation elements, parameters, filters and connections were preserved. Qualified schema comparison eliminated the fifteen reported defects but retained one diagnostic also present in native-working T01d; no clean full-schema certificate was claimed. Owner T02a screenshots subsequently established opening.

T02 creation queried all nineteen extracts: 4,684 added records matched generated records, all 33 annual/five-year cash/capital cases reconciled, and 605 components matched 165 annual bills. Detailed capital $361,312,000 versus condensed $355,712,000 preserves City 2029's $5,600,000 difference. These database checks do not validate every Tableau calculation/visual.

T01c/T01d native all-33 passes remain historical checks, not a fresh T02a audit execution. Preserve T01d and the seed as fallback. Full prior repair, tooling, model and deployment history remains at https://github.com/nwags/nwags.github.io/blob/38bb76b6e0ed9c6e3656f5d64863fd730dea218c/lca-waterworks/docs/STATE.md. Tooling branch `build/tableau-t02-20261115` stays separate from main.

## Next objective

Keep the expanded release available. Verify the copy-change deployment, then collect specific readability/navigation defects without restarting an exhaustive prepublication gate. Prioritize material errors; table widths, long labels, Overview whitespace and mobile layouts can be refined incrementally. Unsampled hosted pages/audit rows remain follow-up checks, not fabricated completed validation.

Keep the JavaScript/Power BI/Excel behavior and public provider identity stable. Production ERP, complete debt principal, internal billing determinants, executed agreements and governed operational analysis are separate work. Removing a website embed alone does not withdraw provider-side public access.
