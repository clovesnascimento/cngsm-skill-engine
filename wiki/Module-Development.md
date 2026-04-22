# Module Development Guide

A **CNGSM Module** is an atomic cognitive unit encapsulated in a `.cngsm.skill.json` manifesto. This guide explains how to build and integrate new modules into the engine.

## 📁 Manifesto Structure (.cngsm.skill.json)

Every module must adhere to the three-node schema:

### 1. cngsm_metadata
- `id`: Human-readable identifier.
- `signature`: Digital proof of origin.
- `intent_routing_vector`: Semantic keywords.

### 2. cognitive_module
- `synthetic_intuition`: Dense technical description used by the LLM to understand the module's utility. 
- `trigger_threshold`: Confidence level (0.0 - 1.0).

### 3. execution_node
This node contains the actual code blocks for the bimodal loop.

---

## 🛠️ The Module Factory
Using the `cngsm_module_factory.py` is the recommended way to scaffolding new modules.

### Ignite a New Skill
```powershell
python ./factory/cngsm_module_factory.py ignite [skill-name] ./genesis/vault
```
This generates a folder with the following structure:
- `scripts/`: Implementation code.
- `references/`: Documentation and datasets.
- `SKILL.md`: Human-readable manifesto.

### Snapshot (Safe Evolution)
Before making critical changes to a production module, create an atomic backup:
```powershell
python ./factory/cngsm_module_factory.py snapshot ./genesis/vault
```

## 🧪 Best Practices
1.  **Isolation**: Ensure your orchestrator logic does not depend on global environment variables that might change.
2.  **Lean Rust**: Keep the `validation_binary` fast. Its job is to verify, not to process large amounts of data.
3.  **Semantic Density**: Spend time on the `synthetic_intuition`. The better you describe the module, the better the LLM will choose it during the intent routing phase.
