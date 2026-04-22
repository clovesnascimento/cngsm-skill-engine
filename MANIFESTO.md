# Manifesto Técnico: Especificação .cngsm.skill (.json)

O padrão **.cngsm.skill** é a unidade atômica de inteligência do ecossistema **CNGSM**. Ele foi projetado para substituir empacotamentos complexos por um payload JSON purificado e de alta performance.

---

## 1. Estrutura do Manifesto

### 1.1 `cngsm_metadata`
Contém os metadados de identificação e segurança do Módulo.
- `id`: Identificador único (ex: `cngsm-module-name`).
- `version`: Versão semântica (padrão `1.0.0-genesis`).
- `status`: Estado operacional (ex: `Operacional`).
- `cngsm_signature`: Assinatura digital do Arquiteto (Cloves Nascimento).
- `intent_routing_vector` (Opcional): Lista de keywords para o roteamento semântico da LLM.

### 1.2 `cognitive_module`
A camada de "Intuição Sintética" que guia o comportamento da LLM.
- `synthetic_intuition`: Uma descrição densa e técnica que explica para a IA *quando* e *como* usar esta skill. Atua como um "mini-contexto" focado.
- `trigger_threshold`: Nível de confiança estatística (0.0 a 1.0) exigido para disparar a execução.

### 1.3 `execution_node`
A camada bimodal de execução e segurança.
- `validation_binary`: Bloco de código (geralmente **Rust**) responsável por verificar a integridade do sistema ou dados antes da ação principal.
- `orchestrator_binary`: Bloco de código (Python, PowerShell ou JS) que executa a tarefa real no sistema operacional.

---

## 2. Pilares de Design

### 2.1 Execução Bimodal (Rust Shadowing)
O sistema opera sob o princípio de **"Confie, mas Valide"**. O código de orquestração (PowerShell/Python) só é invocado se o binário de validação (Rust) retornar um código de sucesso. Isso protege o host contra alucinações destrutivas da IA.

### 2.2 Baixa Entropia I/O
Ao centralizar scripts, lógica e metadados em um único arquivo JSON, o CNGSM minimiza as chamadas ao sistema de arquivos, permitindo que o orquestrador carregue e execute competências em tempo real (Hot-Swapping).

---

## 3. Exemplo de Implementação

```json
{
  "cngsm_metadata": {
    "id": "cngsm-disk-monitor",
    "version": "1.1.0",
    "cngsm_signature": "CNGSM - Cloves Nascimento"
  },
  "cognitive_module": {
    "synthetic_intuition": "Utilize esta skill para monitorar o health dos discos rígidos.",
    "trigger_threshold": 0.85
  },
  "execution_node": {
    "validation_binary": {
      "language": "rust",
      "filename": "security_gate.rs",
      "code": "fn main() { /* Lógica de validação */ }"
    },
    "orchestrator_binary": {
      "language": "powershell",
      "filename": "action.ps1",
      "code": "Write-Host 'System Status OK'"
    }
  }
}
```

---

**Assinatura:**  
CNGSM — Cognitive Neural & Generative Systems Management
Cloves Nascimento — Arquiteto de Ecossistemas Cognitivos
