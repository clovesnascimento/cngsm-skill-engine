# The Genesis Protocol: Bimodal Execution

The **Genesis Protocol** is the architectural backbone of the CNGSM ecosystem. It defines a security-first approach to AI agency by implementing a **Bimodal Execution Model**.

## 🧠 Why Bimodal?
Traditional AI agents rely on a single execution loop where the LLM's output is directly piped into a shell interpreter. This creates a massive security surface and leads to "hallucination-driven system degradation."

The Genesis Protocol solves this by introducing a **Rust Shadowing Layer**.

## ⚙️ The Three Stages of Action

### 1. The Intent Phase (LLM Router)
The LLM receives a prompt and identifies the correct **CNGSM Module** from the Vault based on its semantic metadata. It prepares the parameters but DOES NOT execute them yet.

### 2. The Validation Phase (Rust)
The `validation_binary` (written in Rust) is invoked. Its sole purpose is to verify:
- **Parameter Integrity**: Are the inputs within safe bounds?
- **System Constraints**: Is the requested action authorized by local governance?
- **Cost/Entropy Check**: Does the action violate resource limits?

If the Rust binary returns `EXIT_SUCCESS`, the process continues. If not, the execution is **aborted** immediately.

### 3. The Orchestration Phase (Scripting)
The `orchestrator_binary` (Python, PowerShell, etc.) is finally executed. Because it has been pre-validated by the Rust layer, this script can run with the necessary privileges to perform the task efficiently.

## 🛡️ Memory Safety and Sovereignty
By using Rust as the gatekeeper, CNGSM ensures that memory-unsafe operations or buffer overflows—common in legacy C-based proxies—are mitigated. This technical rigors allows for the creation of **Sovereign Nodes** that can operate autonomously for long periods without human supervision.

---
**Technical Note:** All validation binaries must follow the standard CNGSM trait for result reporting.
