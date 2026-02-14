# FUTURE_PLANS.md

## Overview

This document outlines architectural improvements, performance optimizations, and experimental directions for future versions of the Java-to-Python translation agent.

The focus is on:

- Reducing token consumption  
- Improving determinism  
- Improving observability  
- Reducing runtime on limited local hardware  
- Preparing for containerization and scalable execution  

---

# 1. Token Consumption Analysis

The following benchmarks were collected while running the agent locally on:

- Machine: 2021 MacBook Pro  
- Model: `qwen3:4b`  
- Task: Translate a medium-sized Java class  

All values are approximate averages from multiple runs.

---

## 1.1 Contract Comparison

| Contract Type        | Avg Input Tokens | Avg Output Tokens | Avg Total Tokens | Observations |
|----------------------|-----------------|------------------|------------------|--------------|
| Verbose / Default    | ~3.6k–4k        | ~6.6k–8k         | ~10k–12k+        | Heavy planning + reflection + verbose final answer. High orchestration overhead. |
| Lean Structured      | ~2.4k–3k        | ~5.9k–6.5k       | ~8k–9k           | Reduced reflection cost. Translation dominates total tokens. |
| Ultra Restrictive    | ~2.4k–2.6k      | ~3.8k–4.2k



---

# Behavioral Validation Pipeline (V2+ Architecture)

## Motivation

The current validator concept focuses on reasoning about translated code.
However, in a production scenario, we assume:

- The original Java application compiles and runs.
- If properly developed, it likely includes its own tests.
- The goal is behavioral equivalence, not semantic interpretation.

Therefore, validation should be execution-based, not reasoning-based.

---

## High-Level Validation Strategy

Instead of asking the LLM to "understand" the translation, we shift toward:

Deterministic behavioral verification.

---

## Proposed Production Flow

### Phase 1 — Translation

Java Source  
→ Translator Agent  
→ Python Source

No validation yet.

---

### Phase 2 — Test Detection

If Java tests exist:
- Enter Test Translation Mode

If Java tests do NOT exist:
- Enter Synthetic Test Mode

---

## 🟢 Test Translation Mode (Gold Standard)

1. Run Java test suite.
2. Capture structured execution summary (e.g., JSON).
3. Translate Java test files to Python.
4. Run Python test suite.
5. Compare:
   - Number of tests
   - Pass/fail results
   - Optional output diff

If equivalent → SUCCESS  
If mismatch → FAILURE

This establishes behavioral parity between languages.

---

## 🟡 Synthetic Test Mode (Fallback)

If no Java tests exist:

1. Validator agent generates minimal deterministic tests
   for each public method in the translated Python file.
2. Run generated Python tests.
3. If all tests pass → ACCEPT.
4. If tests fail → REJECT.

This is weaker than mirrored testing but ensures minimal correctness.

---

## Deterministic Execution Layer

Important architectural principle:

- LLMs translate.
- Tools execute.
- Comparisons are deterministic.

The comparison between Java and Python test results
should not rely on LLM reasoning.

Instead:

Java Test Output → JSON  
Python Test Output → JSON  
Diff Engine → PASS / FAIL

This reduces token cost and hallucination risk.

---

## Long-Term Direction (V3+)

- Parallel Java/Python execution
- Floating-point tolerance handling
- Test fixture translation
- Framework mapping (JUnit → pytest)
- Automatic retry loop on mismatch
- Containerized execution environment

This evolves the system from an "agent experiment"
into a migration-grade translation engine.
