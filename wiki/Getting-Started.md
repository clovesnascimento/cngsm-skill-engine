# Getting Started

This guide provides the technical steps to initialize a **CNGSM Sovereign Node** using the Genesis Protocol.

## 🛠️ Prerequisites
To utilize the full bimodal security of CNGSM, your environment must have:
1.  **Rust Toolchain**: Required for compiling and running validation binaries.
2.  **Python 3.10+**: Recommended for building complex cognitive orchestrators.
3.  **Git**: For version control and module synchronization.

## 🚀 Initialization Sequence

### 1. Repository Setup
Clone the framework into your workspace:
```powershell
git clone https://github.com/clovesnascimento/cngsm-skill-engine.git
cd cngsm-skill-engine
```

### 2. Run the Genesis Setup
Execute the initialization script to prepare the **Vault** and verify dependencies:
```powershell
powershell -ExecutionPolicy Bypass -File ./setup.ps1
```

### 3. Understanding the Vault
Inside the `genesis/vault/` directory, you will find the `.cngsm.skill.json` manifests. These are the atomic units of your intelligence swarm.

### 4. Creating Your First Module
Use the integrated factory to generate a new skill scaffold:
```powershell
python ./factory/cngsm_module_factory.py ignite my-first-skill ./genesis/vault
```

## ⚙️ Environment Variables
While CNGSM is designed to be local-first, you can configure cloud bridge secrets in a `.env` file (ensure this file is listed in `.gitignore` to maintain sovereignty).

---
**Next Step:** Learn about the [Genesis Protocol](Genesis-Protocol) and bimodal execution.
