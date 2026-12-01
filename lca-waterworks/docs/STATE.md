# Project state

## Current milestone — V5.1 development and AI attribution

### Intent

Repository `nwags/nwags.github.io`; branch `work/lca-ai-credit-v5-1-20261130`; baseline `a38b59e6134a1fa97a4177566ce9bc55897d7fde` (merged PR #12). On November 30, 2026, the owner reported updating the LinkedIn post and authorized adding AI credit to the reports. This is a copy and attribution update to the accepted V5 release.

### Completed

- Canonical `content/development-credit.json` credits ChatGPT for substantial implementation code, report/guide text and validation scripts, and assistance with review. It credits Nicholas Wagner for direction, revisions, questioning assumptions, reviewing outputs and checking published dashboards. It also explains that the tools run without a live AI service.
- The three edition hosts and both analytical/executive companions display a short credit linked to the full **Development and AI assistance** section in `guide.html#development`. The manual contents include that section. The generator now checks six HTML outputs.
- Both V5.1 native candidates append the full credit and companion link to the existing **00 Purpose & decisions** view. No page or dashboard was added; Overview remains first/default. The page canvas is taller to accommodate the credit while retaining the existing content and positions.
- The data guide and methodology clarify runtime independence from AI. The financial model, source data, prepared cases, evidence cutoff and provider URLs are preserved.

### Verification observed

- All six generated HTML outputs are current. Six Power BI host tests, twelve Tableau host/navigation tests and whitespace checks passed. The credit links resolve to the one manual anchor. Removing the attribution changes recovers the six baseline HTML files byte-for-byte; runtime code and styles are unchanged.
- Power BI: only Purpose page height changes and one static textbox is added. All 193 existing visuals and 31 semantic-model members are byte-identical to V5. Both changed/added documents pass the Microsoft JSON schemas. The internal project remains `WaterWorks_ScenarioExplorer_v09.pbip`, with 18 pages.
- Tableau: only the Purpose dashboard changes. All 37 worksheets, 345 calculations, four parameters, 19 Hyper extracts and 19 CSVs are preserved. There are still 18 dashboards plus the standalone acceptance worksheet, totaling 19 visible tabs. Reversing the attribution/height edits recovers the baseline XML byte-for-byte and canonically. Re-encoding the existing normalized coordinates changes decoded positions/heights by at most 0.0073 px.
- Archive integrity and measured text/bounds checks passed. Both full-page layout proxies were visually reviewed. One independent rebuild matched all six outputs byte-for-byte. The comparative Tableau XSD check retains the same pre-existing workbook-root diagnostic; it is not a clean full-schema certificate.
- Root integration review independently verified the exact allowed archive edits and preservation of the rest of each package. These checks establish package preservation, not native Desktop rendering or provider publication.

### Native checkpoint and publication boundary

- Power BI: `WaterWorks_ScenarioExplorer_v09_AICredit_V5_1_Candidate.zip`; SHA-256 `4da80a17e8e35ca1a250c89758ce2b8d8fd1a8d3abed651de55f0d3cfd14323f`.
- Tableau: `WaterWorks_Tableau_T02a_AICredit_V5_1_Candidate.twbx`; SHA-256 `20607f4fee4e54b9a5480279fbe61062b6cc07089360014b113b9403bd7b498d`.
- Shared credit SHA-256: `e2f00b8f80109266a6243fe16e390f6064be90a90a028d3ee23dc703ecc1f8b7`.

Native packages, pinned V5 baselines, build scripts, vendor schema cache and layout review files are kept outside this public repository. The owner's V5 refresh/publication confirmation remains valid evidence for V5. V5.1 Desktop rendering and provider publication remain unverified until the owner checks the new credit and replaces the existing reports. Keep the Power BI project name and existing workspace/report identity; keep Tableau Public **WaterWorks — Overview and Financing**, URL identity `WaterWorksOverviewandFinancing/01Overview`.

### State and next objective

Attribution implementation and focused verification are complete. The website patch uses the existing GitHub Pages publication workflow; a source commit alone is not a deployment check. Native V5.1 is prepared for owner review/publication under the existing identities. The next native check is the appended credit on Purpose, followed by confirmation through the existing website links. This update introduces no numerical change and does not require repeating the full V5 financial review.

## Prior milestone — V5 publication and scope reconciliation

PR #12 merged at `a38b59e6134a1fa97a4177566ce9bc55897d7fde`. Pages run [46572950773](https://github.com/nwags/nwags.github.io/actions/runs/46572950773) succeeded. The scope-copy deployment recorded as the next checkpoint below is complete; the earlier preparation record follows.

### Intent

Repository `nwags/nwags.github.io`; branch `work/lca-v5-release-counts-20261201`; baseline `8a7d3e866cf08b1b3666c76be295211ecff76f7f` (merged PR #11). Reconcile the hosts and portfolio to the owner-confirmed Power BI and Tableau V5 publication. The analytical and implementation guides support executive decisions across the JavaScript, Power BI and Tableau editions.

### Completed

- Canonical `content/analytical-guide.json` generates `analysis.html` and a driver-analysis link on each edition host. The executive companion also links to the analysis guide. The website adds two worked pathways, a question-to-method comparison, sources and a printable commissioning brief.
- Three new native pages are **00 Driver pathways**, **00 Analytical methods**, and **00 Validate & decide**. They sit between Demand drivers and Strategy to execution. All prior guides remain and Overview is first/default.
- Published V5 contains **18 Power BI pages** and **18 Tableau dashboards plus the standalone Acceptance - all 33 cases worksheet (19 visible tabs)**. The two report hosts and portfolio source now describe that scope under the existing provider identities.
- The guide distinguishes upstream influences from squared/interaction terms, statistical decomposition from causal explanation, prediction from intervention, and hypothetical scenarios from fitted impulse responses. It maps supported annual changes to existing receipt/payment controls and identifies required evidence and management follow-up.

### Publication evidence

The owner confirmed both native V5 replacements were published and checked through nwags.com. The owner also reported that a subsequent full Power BI Desktop refresh completed without an error dialog in the same V5 copy. These are owner-reported checks. Independent inspection of the provider binaries and every individual hosted view remains unverified.

### Verification observed

- V5 scope copy passed six Power BI host tests, twelve Tableau host/navigation tests, the five-output guide generator check, and `git diff --check`. A source comparison verified that both hosts retain their provider URLs.

The following checks were recorded during preparation of PR #11 and the V5 native packages.

- Independent semantic review corrected the purchased-process-water identity, total/direct-effect language, IRF identification, forecast-input timing and exact control mapping. Official MSTL and EPA wet-weather sources were added. The two final phrasing clarifications were applied; no broader financial changes were made.
- All five generated HTML outputs are current. All 61 local links/fragments in the new companion resolve; 30 IDs are unique and there is one H1. Essential native-page copy is present in the web guide.
- Removing only the new analysis callout recovers each host's baseline HTML byte-for-byte. Removing only the navigation link recovers the executive companion. All 47 other tracked edition files outside the intended generator/docs changes are byte-identical, including financial data, application/chart modules and provider integration.
- Existing checks passed: 38 financial/chart tests, six Power BI host tests and twelve Tableau host/navigation tests. Whitespace checks passed. No new model tests or numerical features were introduced.
- Cloud Chrome rendered the guide and successfully followed its link from all three hosts. Desktop width 1348 px and narrow frame content widths 375/753 px had no horizontal page overflow. The small view uses one-column cards with 16 px body text; the comparison table scrolls within its labeled, keyboard-focusable region. Print pagination remains unverified.
- V5 Power BI: all 34 changed/added documents pass vendor JSON schemas; all 163 prior visuals and 31 semantic-model members are byte-identical to V4. Only page-order metadata changes outside the additions.
- V5 Tableau: removal of the inserts recovers V4 workbook XML byte-for-byte and canonically. All 37 worksheets, 345 calculations, four parameters, 19 Hyper extracts and 19 CSVs are preserved. The comparative XSD check retains the same pre-existing workbook-root diagnostic; it is not a clean full-schema certificate.
- All 30 new native text blocks pass measured-font, bounds and overlap checks. The three 1280 px layout proxies were visually reviewed at heights 1140, 1240 and 1140 px. All eight outputs match an independent rebuild byte-for-byte. Proxies do not establish native Desktop rendering.

### Exact native checkpoint

Shared content SHA-256: `0ca1d523862ca19afb1064a58445dfb5807c349a6b8eb3e8edd4e6b0e2d3f608`.

- Power BI candidate: `WaterWorks_ScenarioExplorer_v09_AnalyticalGuide_V5_Candidate.zip`; SHA-256 `15d24d40a197987a3f91cf955666611767c421115391dde8b7ad5fc3ae92af8e`.
- Tableau candidate: `WaterWorks_Tableau_T02a_AnalyticalGuide_V5_Candidate.twbx`; SHA-256 `063fcc91f4835e1f5a673df13b777ba81d648bed8c937dd1c666ee5b43ebb0c1`.

### Deviation, risks and next objective

Model 0.2.0, scenario schema 2.0, all 33 cases, annual 2027–2031 resolution, separate funds and the November 7, 2026 financial cutoff are preserved. No statistical model is fitted and no operational/employee records are added. General method references support the guidance only.

The successful Power BI refresh closes the refresh check by owner report. The cause of the earlier refresh errors remains unverified. The next checkpoint for this metadata patch is review and verification of the deployed scope copy through GitHub Pages.

## Prior milestone — executive implementation guide, November 30, 2026

The following source-preparation record is historical. PR #10 subsequently merged at `49fababc3d8a2d652908912d230f67e0ac648f05`; Pages run [46528166195](https://github.com/nwags/nwags.github.io/actions/runs/46528166195) succeeded and the companion, stylesheet and three hosts matched source. The owner's November 30 screenshots established visual review of all six new V4 native guide views. Native V4 publication was not confirmed, and the Power BI refresh outcome remained unresolved. V5 carries those guides forward.

### Intent

Repository `nwags/nwags.github.io`; branch `work/lca-executive-guide-20261130`; baseline `76a2e0da3297166f18bc170cb525b0f2fbc5787d` (merged PR #9). The owner requested guidance across all three editions and clarified the audience: **decision support for the executive team** on creating and implementing metrics, procedures, responsibilities, resources and reviews that make strategy real for employees. This is an executive implementation guide, not an employee handbook or an actual performance scorecard.

### Completed

- Shared source `content/executive-guide.json` generates a complete `strategy.html` companion and a prominent executive-guide link on all three edition hosts. It distinguishes six long-term priorities from the seven initiative areas and 34 targets reported on July 13, 2026.
- Six priority cards reference adopted-plan strategies. A worked customer-responsiveness pilot starts with strategy 15 and the priority's complaints-per-1,000-accounts measure, then proposes owners, evidence, procedures, resources, review and employee feedback. Examples and connections are explicitly proposals, not an official crosswalk or reported LCA performance.
- The sample due-action measure defines its cohort, scoring due date, reporting cutoff, verification, reschedules and backlog. The guide includes a printable implementation charter and an electricity-cost example with the actual annual control limits.
- Three static guide pages were added to separate Power BI and Tableau V4 candidates: **00 Strategy to execution**, **00 Metrics & routines**, **00 Pilot & review**. Candidate scope is 15 Power BI pages and 15 Tableau dashboards plus the standalone acceptance worksheet (16 visible tabs). Essential guidance is inside both native packages; the companion adds extended examples and the charter.
- V3 remains the owner-confirmed published native version. Existing provider URLs, Overview identities and live coverage descriptions remain unchanged. Native packages, layout proxies, builder and review bundle are outside this public repository.

### Verification observed

- Independent content review resolved the strategy-grounding, sample-metric reproducibility and electricity-control findings. Primary sources are LCA's adopted strategic plan, published priorities and July 13, 2026 progress report.
- All four generated HTML outputs pass generator freshness. Static checks cover local links/fragments, headings, source references and shared-content coverage. Six Power BI and twelve Tableau host/navigation tests passed during this change; later content edits were confined to the guide.
- Removing the added executive callout and stylesheet query change from each host recovers the baseline HTML byte-for-byte. The financial engine, numerical data, application/chart modules, existing guide content, provider identities and Tableau loader are preserved.
- V4 Power BI: 36 changed/added JSON documents passed vendor schemas; all 131 prior visuals and 31 semantic-model files are byte-identical. Only the page-order metadata changes outside the new pages.
- V4 Tableau: removing the new dashboard/window inserts recovers the V3 workbook XML byte-for-byte and canonically. All 37 worksheets, 345 calculations, four parameters, 19 Hyper extracts and 19 CSVs are preserved. The comparative XSD check retains the same existing workbook-root diagnostic; this is not a clean full-schema certificate.
- All 32 new native text blocks passed geometry and measured-font checks; three layout proxy images were visually inspected. These proxies do not establish native Desktop rendering. Browser access to the local preview was unavailable, so current browser rendering and print pagination are unverified.

### Deviation and open items

The owner's clarification changed the audience from direct employee guidance to executive implementation decisions. Model 0.2.0, scenario schema 2.0, all 33 prepared cases, separate funds, the annual 2027–2031 horizon and November 7, 2026 financial evidence cutoff are unchanged. The guide introduces no employee data collection, live operational KPI, causal estimator or new financial calculation.

### State and next objective

Implementation and static validation are complete; website publication and the new native Desktop review/publication remain pending. Review only the three added native guide pages and the companion, preserving the already completed V3 review. Keep native live-count descriptions at V3 until the owner confirms V4 replacement. Public portfolio publication follows the owner's review gate; a review branch or PR is not a deployed release.

---

## Prior milestone — V3 publication and scope reconciliation

PR #9 merged at `76a2e0da3297166f18bc170cb525b0f2fbc5787d`. Pages run [46498012740](https://github.com/nwags/nwags.github.io/actions/runs/46498012740) succeeded, and the homepage and three edition hosts matched the merged source. The owner confirmed both native V3 replacements and their nwags.com checks. The following is the earlier preparation/reconciliation record, retained as historical evidence.

### V3 intent — November 30, 2026

- Repository: `nwags/nwags.github.io`; working branch: `work/lca-native-v3-publication-20261129`, based on `076ef88af5556729c6eda6cd29ca9643067acc89`.
- Website guidance baseline: `076ef88af5556729c6eda6cd29ca9643067acc89`, the owner’s merge of [PR #8](https://github.com/nwags/nwags.github.io/pull/8). [Pages deployment 46299180266](https://github.com/nwags/nwags.github.io/actions/runs/46299180266) succeeded. The purpose/annual-limit and demand-driver guidance is live on all three website routes.
- Current milestone: owner-confirmed native V3 publication and [PR #9](https://github.com/nwags/nwags.github.io/pull/9) website scope reconciliation to twelve Power BI pages and twelve Tableau dashboards plus one standalone audit worksheet.
- On November 30, the owner confirmed that both Power BI V3 and Tableau V3 were saved, published and checked successfully through nwags.com, following targeted Desktop review and publication approval. This records owner-reported provider publication and website checks; it does not claim independent inspection of provider binaries or every hosted view, or a Pages deployment for PR #9.
- JavaScript interface: 0.4. Reference model: 0.2.0; scenario schema: 2.0; financial evidence cutoff: November 7, 2026; annual horizon: 2027–2031.
- Preserve separate funds, all numerical inputs/calculations, prepared cases, existing provider identities and public-data boundaries. Native archives remain outside this public repository.

### Completed

- PR #7’s exploratory purpose, decision workflow and annual-model explanation, followed by PR #8’s industrial and residential “what could cause this?” pathways, are published website guidance.
- Approved native V3 keeps Overview first/active and adds **00 Purpose & decisions** and **00 Demand drivers**. Power BI has **12 pages**. Tableau has **12 dashboards** plus standalone **Acceptance - all 33 cases**, totaling **13 visible tabs**.
- Both native Demand guides make the deeper activity/intensity/record and accounts/usage/weather groups explicit, connecting possible explanations to evidence, reconciled annual assumptions and business decisions. Existing hypothetical examples, receipt exposure and double-counting limits remain intact.
- V3 gives Power BI guide cards more room and distinguishes the Overview/detail scenario selector from comparison-chart cases. Tableau widens bill labels and the existing two-line scenario summary, and clarifies that different cases can share a bill path.
- The owner completed targeted Desktop review, authorized the exact V3 publication and website updates, and then confirmed successful publication and website checks for both native editions. Original packages and prior candidates remain preserved outside this repository.
- This release reconciles the two host pages, portfolio descriptions, relevant READMEs and scope assertions. Shared generated guide sections, provider integration and analytical behavior are unchanged.

### Verification observed

- Native V3: 34 changed/added Power BI JSON files pass vendor schemas; all 31 semantic-model files are byte-identical. Queries, sync groups, filters and interactions are preserved across all 106 original visuals. Six original visuals have allowed text-only changes; the two guides add 25 static text visuals.
- Native V3: all 19 Tableau Hyper extracts, 19 CSVs, 345 calculation elements and four parameters are preserved. All 37 worksheets are preserved apart from the two documented text-fit styles. Whole-workbook canonical XML matches the original after restoring the allowed guide/text/style edits. The comparative XSD check retains the same existing workbook-root diagnostic; it is not a clean full-schema certificate.
- Native archive integrity and static geometry checks passed. The owner’s subsequent targeted Desktop review established opening and the changed-view presentation; this is distinct from the static checks and does not certify every hosted interaction.
- Owner report, November 30: both native V3 editions were saved, published and checked successfully through nwags.com. This is the publication evidence for the native replacement; it is separate from the prior artifact checks and the website-copy deployment.
- Prior PR #8 website validation: six Power BI and twelve Tableau host/navigation tests, generator freshness and local fragment checks passed. Its desktop/mobile-viewport and control-link checks remain prior browser evidence; no new browser or financial test run is claimed for this copy-only publication follow-up.
- PR #9 copy checks: six existing Power BI and twelve existing Tableau host/navigation tests passed; shared-guide generation `--check` reports all three hosts current; whitespace checks passed. Only stale Tableau scope assertions changed. These checks were not rerun for the November 30 documentation-only status reconciliation.
- Preservation comparison: all provider/link/script/style/id attributes and independence notices are identical to the branch baseline. All three generated guide sections, Tableau loader, relevant styles/scripts, financial modules/data and Power BI builder assets are byte-identical. Only two WaterWorks BI description text spans changed on the portfolio homepage; other project content is unchanged. Exactly nine existing copy/docs/test files changed, with no native artifacts or untracked files added.

### Deviation

The explanatory changes preserve model 0.2.0, all 33 prepared cases and the November 7 evidence cutoff. They add no causal estimator, customer-class forecast, new financial scenario or subannual cash model. The native Desktop-review deferral recorded for V2 is superseded by completed V3 review, explicit approval and owner-confirmed publication.

### Risks / open items

- Hypotheses are not measured LCA causes. Class volumes, historical revenue shares and modeled receipt exposure have different denominators.
- Industrial shock is a level factor repeated in every modeled year; a dated shutdown/recovery needs a different time profile. Monthly operating evidence can support an annual assumption without providing a monthly financial forecast.
- Include account growth once in aggregate volume and avoid applying industrial or price effects through both that estimate and separate controls.
- The owner’s publication and website confirmation does not establish an independently inspected remote binary or an exhaustive hosted-view audit. Preserve the existing public URLs and default Overview identities when maintaining the reports.

### State and next objective

**Native V3 publication and nwags.com checks confirmed by the owner.** This release aligns the website scope with the reviewed native coverage. Maintain the existing provider identities and address concrete defects as they are reported. Keep native artifacts, private review material and supporting records outside this public repository.

---

## Prior release context

- Repository `nwags/nwags.github.io`, branch `main`; publication-copy baseline `38bb76b6e0ed9c6e3656f5d64863fd730dea218c`.
- Preserve three parallel public routes: `/lca-waterworks/`, `/lca-waterworks-powerbi/`, `/lca-waterworks-tableau/`.
- Reference model 0.2.0; JavaScript interface 0.3; horizon 2027–2031; evidence cutoff November 7, 2026.
- Owner priority: publish broad populated Tableau coverage before exhaustive presentation refinement. Opening and material calculation errors block publication; cosmetic issues are follow-up work.
- Native workbooks, extracts and private execution records remain outside this public repository. Only public/synthetic information belongs in public BI models.

## Prior milestone — expanded Tableau publication observed, November 16, 2026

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

## Historical T02a release scope — November 16, 2026

Ten dashboards: Overview; Financing; Scenario comparison; Customer bill detail; Capital plan reconciliation; Customers and history; Settings and evidence; Rules and agreements; Glossary and sources; Audit and integration. Standalone **Acceptance - all 33 cases** is the eleventh intended visible tab. Supporting worksheets remain hidden from ordinary navigation, not deleted. Hosted pages outside supplied screenshots remain uninspected here.

Three divisions x eleven scenarios x five years = 165 annual records. Overview uses Central; independent comparison is on tab 03. Bills distinguish quarterly invoice lines from annual/monthly equivalents. Historical service-area selection is separate from financial reporting division. No arbitrary financial recalculation, live optimizer or live Munis connection.

Retain the November 7 cutoff and fixed account: 5,000 monthly gallons equivalent, 5/8-inch meter, one EDU where applicable, common wastewater rate 1. Negative cash/days remain modeled shortfalls, not clipped to zero. Arithmetic reconciliation is not financial-policy feasibility or authority to adopt rates or borrow.

## Retained repair and data evidence

T02 failed native opening with one misplaced source-style block and fourteen unsupported text-wrap hints. T02a moved the block and removed those hints only. Nineteen extracts and nineteen CSVs, 345 calculation elements, parameters, filters and connections were preserved. Qualified schema comparison eliminated the fifteen reported defects but retained one diagnostic also present in native-working T01d; no clean full-schema certificate was claimed. Owner T02a screenshots subsequently established opening.

T02 creation queried all nineteen extracts: 4,684 added records matched generated records, all 33 annual/five-year cash/capital cases reconciled, and 605 components matched 165 annual bills. Detailed capital $361,312,000 versus condensed $355,712,000 preserves City 2029's $5,600,000 difference. These database checks do not validate every Tableau calculation/visual.

T01c/T01d native all-33 passes remain historical checks, not a fresh T02a audit execution. Preserve T01d and the seed as fallback. Full prior repair, tooling, model and deployment history remains at https://github.com/nwags/nwags.github.io/blob/38bb76b6e0ed9c6e3656f5d64863fd730dea218c/lca-waterworks/docs/STATE.md. Tooling branch `build/tableau-t02-20261115` stays separate from main.

## Historical next objective — November 16, 2026

Keep the expanded release available. Verify the copy-change deployment, then collect specific readability/navigation defects without restarting an exhaustive prepublication gate. Prioritize material errors; table widths, long labels, Overview whitespace and mobile layouts can be refined incrementally. Unsampled hosted pages/audit rows remain follow-up checks, not fabricated completed validation.

Keep the JavaScript/Power BI/Excel behavior and public provider identity stable. Production ERP, complete debt principal, internal billing determinants, executed agreements and governed operational analysis are separate work. Removing a website embed alone does not withdraw provider-side public access.
