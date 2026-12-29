# FYP Decisions Log

Final Year Project, Software Design, TUS Athlone. Student: Yu Lin Wan (Steven). Supervisor: Dr Muhammad Naveed Abbas.

**How to use this file:** add a new dated entry whenever a decision is made or changed. Never delete old entries; mark them *Superseded* and link to the new one. Check this file before suggesting changes to anything marked *Settled*.

## Project in one paragraph

Evaluating Prompt Rewriting Strategies for Reliable LLM-Generated Code: A Prototype-Based Approach. Two equal parts: (A) a prototype web app that rewrites coding prompts using three strategies, built with Agile practice; (B) a controlled experiment measuring whether each strategy beats the original prompt on code correctness and consistency.

## People and roles

- **Supervisor:** Dr Muhammad Naveed Abbas. Works professionally in AI, so expect technical questions on method and statistics. Gave written feedback on 2026-10-18.
- **Lecturer (a different person from the supervisor):** raised the scope concerns on 2026-10-15 (topic too broad, "enhancing" ambiguous).

## Settled decisions

### D1. Topic direction: LLM / prompt rewriting (2026-10-12)
- **Decision:** do the FYP on AI/LLM prompt rewriting, not a Unity/XR project.
- **Why:** a web app with LLM API integration, evaluation and measurable results is strong evidence for a software engineering CV. Dr. Abbas later confirmed the idea is suitable (2026-10-18).
- **Status:** Settled.

### D2. Narrow the scope: define "enhanced" as measurable (2026-10-15)
- **Trigger:** lecturer said the topic was too broad and "enhancing" was ambiguous.
- **Decision:** "enhanced" means the generated code **passes more unit tests** and **passes them more consistently across repeated runs**. Not "looks better".
- **Dropped:** multi-domain claims, the user study, Unity focus, LLM-as-judge scoring.
- **Status:** Settled.

### D3. Non-determinism is measured, not eliminated (2026-10-15, refined 2026-10-20)
- **Decision:** treat run-to-run variation as a result. Run each prompt 10 times and report variation.
- **Refinement (2026-10-20):** a fixed seed at temperature 0 would make runs near-identical and the consistency metric meaningless. So: **fixed non-zero temperature (e.g. 0.2), seeds 1-10, identical across all conditions**, plus a **temperature-0 control run** to measure residual non-determinism.
- **Status:** Settled. The exact temperature value is to be confirmed in the pilot.

### D4. Benchmark: about 40 tasks from HumanEval/MBPP, Python only (2026-10-15)
- **Why:** objective unit tests, established pass@k metric, replicable. Unity code is too hard to auto-test.
- **Known risk:** the benchmark may be in the model's training data (contamination). Mitigation: pilot early, use harder or lightly rephrased tasks, state it as a limitation.
- **Status:** Settled.

### D5. Model: small open model run locally via Ollama (2026-10-15, speed test added 2026-11-05)
- **Candidate:** Qwen2.5-Coder 3B (fallback: 1.5B, or a hosted API with a capped budget).
- **Why:** control, no API cost, repeatable. Laptop has an RTX 3050 laptop GPU, so a 7B model is likely too slow.
- **Optional:** one hosted-model check on a subset, to see if results transfer.
- **Status:** Decided. The speed test supports keeping the 3B model. Confirm after the pilot measures time per generation including the sandbox.
- **Speed test (2026-10-24, evidence in docs/ollama-speed-test.md):** about 72 tokens/s on runs 2 and 3. Run 1 was 8 tokens/s (warm-up, cause not confirmed). `ollama ps` showed 100% GPU, 2.2 GB loaded, 4096-token context. Only one short prompt was tested.
- **Licence (checked 2026-10-24):** Qwen Research License. Non-commercial research use only, and do not redistribute the weights in the repo.


### D6. Three rewriting strategies, deterministic and template-based (2026-10-20)
- **Strategies:** (1) role and context, (2) few-shot examples, (3) structured specification.
- **Decision:** each is a deterministic template, so the same input always gives the same rewrite. Rewrites may only restructure the original information, never add hints or answers. Few-shot examples come from tasks outside the test set.
- **Status:** Settled.

### D7. Statistics (2026-10-20)
- **Decision:** paired Wilcoxon signed-rank test on per-task pass rates; bootstrap 95% confidence intervals; Holm correction across the three comparisons.
- **Status:** Settled.

### D8. Metric definitions (2026-10-20, per supervisor feedback point 4)
- **Correctness:** per task, pass rate = runs passing all unit tests / 10. Per condition, the mean over about 40 tasks. Higher is better.
- **Consistency:** share of tasks whose 10 runs all have the same outcome (all pass or all fail). Secondary: mean per-task standard deviation of pass/fail.
- **Caveat:** always read consistency together with correctness, since a task that always fails is consistent but useless.
- **Status:** Settled.

### D9. Prototype is a core deliverable, built with Agile practice (2026-10-18 feedback, applied 2026-10-20)
- **Trigger:** Dr. Abbas said the project looked too research-oriented and asked for stronger software design, implementation and Agile practice.
- **Decision:**
  - Two-week sprints; user stories and backlog on a GitHub Projects board.
  - One branch per story, merged by pull request.
  - GitHub Actions CI running pytest (back end and rewriting module) and Vitest (React).
  - Sprint reviews at Dr. Abbas meetings; short retrospective in the repo after each sprint.
  - Definition of Done: merged via pull request, tests passing in CI, acceptance criteria shown at the sprint review.
- **Status:** Settled.
- **Amendment (early Nov 2026, confirmed by the supervisor by email):** the weekly progress document, sent every Sunday, counts as the sprint review. A meeting schedule is to follow separately.

### D10. Architecture and tech stack (2026-10-20)
- React front end -> FastAPI back end (REST/JSON) -> rewriting module (pure Python) -> LLM client (local Ollama API).
- The evaluation harness **reuses the same rewriting module and LLM client**, runs generated code against pytest tests in a Docker sandbox, and writes CSV results. The results page reads that CSV.
- Tooling: Python, pytest, Docker, Ollama, SciPy/statsmodels, pandas, React, FastAPI, Vitest, Git/GitHub.
- **Status:** Settled.

### D11. Initial product backlog (2026-10-20)
- **US1 (Must):** enter a prompt, choose a strategy, get the rewrite (median response time <= 500 ms).
- **US2 (Must):** original and rewrite side by side with a note on what changed.
- **US3 (Must):** send either prompt to the local LLM and see the generated code (<= 60 s).
- **US4 (Should):** results page showing pass rate, consistency and confidence intervals per strategy.
- **US5 (Could):** copy or export the rewritten prompt.
- **Status:** Settled. May be re-prioritised at sprint reviews.

### D12. Prototype evaluation criteria (2026-10-20, per supervisor feedback point 5)
- All Must stories meet their acceptance criteria.
- 100% of unit tests pass in CI; at least 80% line coverage on the rewriting module.
- Median rewrite latency <= 500 ms; generation <= 60 s on the local model.
- 100% of the 120 rewrites (40 prompts x 3 strategies) keep the full original task text and contain every required section (automated check).
- **Status:** Settled. Targets may be adjusted after the pilot measures real speed.

### D13. Out of scope (2026-10-15, expanded 2026-10-20)
Model training or fine-tuning; Unity or game-engine code; other languages or domains; user accounts and deployment; user studies; commercial use.

### D14. Title (2026-10-20, per supervisor feedback point 1)
"Evaluating Prompt Rewriting Strategies for Reliable LLM-Generated Code: A Prototype-Based Approach"
- **Supersedes:** earlier title "Does Prompt Rewriting Improve LLM-Generated Code? Measuring Correctness and Consistency, with a Prototype Tool".

### D15. Course milestones and rules (logged 2026-11-05)
- **Milestones:** Demo 1 (15%) week of 9 Nov 2026; Demo 2 (15%) week of 1 Feb 2027; paper (25%) before 5 Apr 2027; final demo (30%) week of 5 Apr 2027; Engineering Expo poster (15%) date TBA.
- **Commit rule:** commit small and often, at least bi-weekly. Large commits are read as bulk AI generation and count in the demo rubrics.
- **Repo access:** supervisor and second readers need read/write access.
- **Effect:** 26 Oct to the week of 5 Apr is about 23 weeks including Christmas, so the 24-week timeline below overshoots by about a week and needs re-fitting.
- **Status:** Settled (fixed by the course).

### D16. Python version (about 2026-11-01, logged 2026-11-05)
- **Decision:** Python 3.12 for CI, Docker and the proposal, for consistency and library compatibility. A newer Python (3.15.2) is installed locally.
- **Status:** Settled.

### D17. Sprint 1 scope: US1 and US3 (decided 2026-11-09, logged 2026-11-16)
- **Decision:** Sprint 1 runs 9 Nov to 22 Nov. Scope is US1 (rewriting module) and US3 (LLM client). US2 moves back to the Backlog.
- **Why:** US2 is mostly front end, and the timeline puts the front end in Sprints 5-6. US1 and US3 are the code the experiment harness reuses (D10). Re-prioritising at a sprint review is allowed under D11.
- **Status:** Settled.

### D18. Task selection: seeded random sample (proposed 2026-11-02, logged 2026-11-16)
- **Decision:** Pilot and final tasks are drawn by seeded random sample (seed 42) from HumanEval and MBPP. Only tasks that cannot be auto-tested are excluded. The seed and any exclusions are recorded in the repository.
- **Why:** it avoids the objection that tasks were hand-picked.
- **Status:** Settled.

### D19. Few-shot examples and MBPP pool (2026-11-22)
- **Decision:** the few_shot template contains two short examples written by me (subtraction and multiplication), outside the test set as D6 requires. MBPP tasks are drawn from the sanitized test split only; the 7-task prompt split is excluded.
- **Why:** keeps the rewriting module free of dataset loading (D10).
- **Limitation:** both examples are simple arithmetic.
- **Status:** Settled.

### D20. Sprint 2 scope (planned 2026-11-29, logged 2026-12-23)
- **Decision:** Sprint 2 runs 23 Nov to 6 Dec. Scope is code extraction, LLM client fixes (HTTP errors, temperature) and the pilot run.
- **Why:** the pilot needs the extraction and client fixes first.
- **Outcome:** none of the scope was merged during the sprint; it carried into Sprint 3.
- **Status:** Closed.

### D21. Sprint 3 scope (logged 2026-12-23)
- **Decision:** Sprint 3 runs 7 Dec to 20 Dec. Scope is the work carried over from Sprint 2: code extraction, the client fixes and the pilot run.
- **Why:** unfinished Sprint 2 work blocks the pilot.
- **Outcome:** code extraction and client fixes merged (#17, #18, #19). The pilot moved to Sprint 4 because the sandbox runner does not exist yet.
- **Status:** Closed.

### D22. MBPP prompts name the required function (2026-12-29)
- **Decision:** add one line with the required function name to every MBPP task, identical in all four conditions (original and three rewrites). It counts as part of the original task text.
- **Why:** MBPP descriptions often do not name the function the tests call, so a correct solution with another name would be marked as a fail.
- **Limitation:** MBPP prompts differ slightly from the published ones, so results are not directly comparable with other MBPP studies.
- **Status:** Settled.

## Timeline (assumed 24 weeks; superseded in length by D15, needs re-fitting to about 23 weeks)

| Weeks | Activity |
|---|---|
| 1-3 | Literature review, metrics, backlog, proposal approval, repo and CI set up |
| 3-7 | Sprints 1-2: rewriting module and LLM client |
| 6-10 | Sprints 3-4: evaluation harness and pilot; design frozen by week 10 |
| 10-14 | Full experiments (about 1,600 generations) |
| 9-15 | Sprints 5-6: FastAPI back end and React front end |
| 14-19 | Sprints 7-8: statistical analysis and results page |
| 18-21 | Sprint 9: prototype evaluation and hardening |
| 20-24 | Final report, demo video, public repository |

## Open items

- [x] Test the local model on the laptop (done 2026-10-24, see D5).
- [x] Docker sandbox: run one HumanEval task end to end with time and memory limits.
- [ ] Pilot on about 10 tasks to check for a ceiling effect. Task selection method not yet decided (a seeded random sample was proposed).
- [ ] Confirm the temperature value (e.g. 0.2) after the pilot.
- [ ] Check the longest rewrite plus a typical answer fits in the 4096-token context.
- [ ] Verify every reference (title, authors, year, arXiv number) before submission.
- [ ] Confirm HumanEval and MBPP licences on the dataset pages before citing them.
- [ ] Re-fit the schedule to about 23 weeks.

## Change history of the proposal document

| Version | Date | What changed |
|---|---|---|
| v1 | 2026-10-12 | First draft: general "prompt enhancer" tool plus evaluation |
| v2 | 2026-10-15 | Narrowed to a measurable research question (after lecturer feedback) |
| v3 | 2026-10-20 | Prototype as core deliverable, Agile method, user stories, metric and prototype-evaluation tables (after Dr. Abbas feedback) |
