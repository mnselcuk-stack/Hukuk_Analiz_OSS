> English translation of the corresponding Turkish public operating document. Native names, command tokens and schema identifiers are retained; the Turkish source is authoritative in case of ambiguity. Translation has not been independently reviewed.

# WBS and common work packages

## WBS-00 — Project management and initiation
Input: Permitted case roots
Output and acceptance: Personalized plan, charter, placement, tracking and access tests. Concrete source/output and independent control record are required.
Dependency: None; gate: G0.

## WBS-01 — Sources, inventory and evidence integrity
Input: WBS-00
Output and acceptance: Canonical inventory, complete reading, source/exception links. Concrete source/output and independent control record are required.
Dependency: WBS-00; gate: G1.

## WBS-02 — Procedure, chronology and service
Input: Court and authority records
Output and acceptance: Action and service/deadline calendar; critical date types and sources. Concrete source/output and independent control record are required.
Dependency: WBS-01; gate: G1.

## WBS-03 — Claims, defense and interim orders
Input: Party statements and court records
Output and acceptance: Matrix of each material claim, response, evidence and gap. Concrete source/output and independent control record are required.
Dependency: WBS-01,02; gate: G2.

## WBS-04 — Parties, companies, reports and registers
Input: Identity, reports and transfer records
Output and acceptance: Identity, report and transfer chain; contradictions/duplicates. Concrete source/output and independent control record are required.
Dependency: WBS-01,03; gate: G2.

## WBS-05 — Financial, tax and quantitative calculation
Input: Reports, invoices, payments and field data
Output and acceptance: Source/formula, period/unit, transaction status and double-count test. Concrete source/output and independent control record are required.
Dependency: WBS-01,04; gate: G2.

## WBS-06 — Technical evidence and causation
Input: Technical actions and records
Output and acceptance: Two-source matching, unmatched items, uncertainty and expert questions. Concrete source/output and independent control record are required.
Dependency: WBS-01,04,05; gate: G2.

## WBS-07 — Legal rules and case law
Input: Event dates and actual texts
Output and acceptance: Rule version, full decision text and legal issue matrix. Concrete source/output and independent control record are required.
Dependency: WBS-02..06; gate: G3.

## WBS-08 — Counterarguments and weaknesses
Input: Adverse sources and defenses
Output and acceptance: Strong counterargument, alternative interpretation and risks. Concrete source/output and independent control record are required.
Dependency: WBS-03,07; gate: G3.

## WBS-08.R — Litigation costs and attorney fees
Input: Official tariff and procedural documents
Output and acceptance: Fixed/proportional fees, legal aid, amendment/waiver and loss-of-rights scenarios. Concrete source/output and independent control record are required.
Dependency: Urgent workstream; gate: G3.

## WBS-09 — Comprehensive case-specific analysis report
Input: Verified WBS-01..08
Output and acceptance: Source-grounded final report per case, counter-defense and open issues. Concrete source/output and independent control record are required.
Dependency: WBS-02..08; gate: G4.

## WBS-10 — Common strategy and case effects
Input: Case reports
Output and acceptance: Common and distinct claims, options, schedule and effects. Concrete source/output and independent control record are required.
Dependency: WBS-09; gate: G4.

## WBS-10.D — Petition and evidence submission plan
Input: Approved claims and evidence
Output and acceptance: Filed/unfiled evidence, production orders, expert review, deadlines and user decisions. Concrete source/output and independent control record are required.
Dependency: WBS-09; gate: G4.

## WBS-11 — Independent quality review
Input: WBS outputs and original sources
Output and acceptance: Non-producing-party review of critical data, calculations, versions and contrary results. Concrete source/output and independent control record are required.
Dependency: WBS-09,10; gate: G4.

## WBS-12 — Archive, delivery and new documents
Input: Approved versions
Output and acceptance: Delivery manifest, access check and delta impact record. Concrete source/output and independent control record are required.
Dependency: WBS-11; gate: G4.

# Common work packages
O-00: Group initiation and case map
O-01: Preceding case and procedural chain
O-02: Common application/action/response/payment chain
O-03: Scope and overlap of claims
O-04: Common evidence/identity/period/causation
O-05: Financial reconciliation and double counting
O-06: Common rules, counterarguments and deadlines
O-07: Common strategy and case effects
O-08: Independent cross-case review and common report

Common finding → affected case → case output and reverse linking are mandatory. The common layer does not replace independent case WBS packages.

## Concrete package acceptance details
- WBS-02: separate decision, dispatch, UETS delivery, legal service, awareness and payment dates; no definitive deadline without confirmed service.
- WBS-03: matrix includes every material party claim, court request, response and filed/unfiled evidence; explain unanswered items, do not assume an undated latest version.
- WBS-04: do not disregard authority-confirmed transfer/identity links without contrary evidence; record name, identity and period discrepancies.
- WBS-06: internal consistency of one party's tables is not independent evidence; show source links and failed matches for critical matches.
- WBS-08: code uncertainty, supported adverse fact and alternative legal interpretation separately.
- WBS-09: each material finding traceable to precise source, with counter-defense and limitations. G3 main analysis and G4 delivery acceptance distinct; no promise of winning.
- WBS-11/12: actual review scope, producer/reviewer roles, critical gaps, correction and retest; accessible output in correct case folder with version/source trace.
- Each subtask includes source, concrete output, finish criterion, owner, status, verification result/date and reopening condition. Limited output, WBS acceptance, G/OG and court decision are distinct. Absence of external documents does not prove a fact or entitlement; independent available work continues. Ask a concrete owner question once under the same ID and record yes/no answer. Unassigned RACI roles remain ATANMADI; a report does not confer legal representation.
Binding v2.1 interim G1, full G3 and original-source links replace earlier full-corpus G1 and physical-copy rules.
