# CAD Toolkit engineering contract and work compact

Proposed for review with MS-1. Effective only on explicit PO approval.

## Authority

The Product Owner sets product priorities, resolves tradeoffs and gives explicit Agreement and Approval. The PO performs native product acceptance and decides any exceptions. The Coordinator discusses the complete scope, records decisions, then issues the assignment following approval. The Coordinator reviews evidence, briefs the PO on consequences and remaining risk, maintains status and records closure. The Engineer independently checks the actual baseline, investigates only missing facts, implements within authorization, verifies and returns a reviewable package to the current project.

The current authorized PO decision governs its stated scope. Flag material conflicts before affected work. Preserve earlier accepted behavior elsewhere. Evidence describes what happened. It cannot confer approval. Keep workflow here, product behavior in its guide and state in STATUS.md.

## Work compact and workflow

1. Start with the task, status, relevant decisions, baseline, active code and tests. Check prior findings and reuse sound work. Do not rerun a broad investigation or treat archived experiments as accepted code.
2. Keep one daily problem in scope. Consolidate consequential questions and recommendations in one briefing. Explain user impact, choices, risk and preferred option. Resolve routine engineering details independently.
3. Work on copies. Preserve drawing units, coordinates, reference ownership and unrelated tools. Do not send drawings to third parties. Keep drawings, private paths, raw evidence, secrets, caches and temporary files out of submissions and Git.
4. Verify the changed behavior, negative cases, restoration and regression boundaries. Record package identity, baseline, environment, inputs, steps, expected versus observed results, warnings and outstanding gates. PASS requires observed success at the stated level. FAIL means a tested mismatch. PARTIAL means limited coverage. BLOCKED identifies a missing prerequisite. PENDING NATIVE ACCEPTANCE is reserved for PO desktop review. Record an explicit waiver separately with scope, reason and residual risk.
5. Submit a report, repository-relative changes, manifest, verification evidence, native instructions and limitations in AutoCAD. Check retrieval. If only conversation delivery is possible, state that limitation and link actual files. End at the authorized boundary.
6. Coordinator checks the manifest and current upstream delta, reports changed behavior, risks, evidence and a concise native checklist. PO records acceptance or corrections. Neither a successful test nor a handoff closes a milestone.

## Integration

Engineer access is read-only on GitHub. Coordinator handles integration under explicit PO approval for the named Git actions. Acceptance alone grants no Git authority. Preserve unrelated changes, stop on conflicts, verify resulting commit and remote state where applicable and record the outcome. No implied authority to merge, tag, release or start a new milestone.

Derived from the role split and workflow of Progress Studio, the separation of collaboration and product contracts in Mapper, Revit Toolkit's native gates and OKD's documentation and evidence practices. No unrelated host, deployment or release requirements imported.
