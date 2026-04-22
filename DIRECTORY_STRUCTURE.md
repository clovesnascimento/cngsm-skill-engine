# Estrutura de Diretórios Recomendada (Ecossistema CNGSM)

Para garantir a máxima performance e organização do seu Node Soberano, o ecossistema deve seguir a hierarquia abaixo. Esta estrutura é otimizada para ser compatível com a **CNGSM-Factory**.

---

## 📂 Layout do Repositório

```text
/cngsm-skill (Root)
│
├── .cngsm_archive/         # Snapshots automáticos (Safe Evolution)
│
├── genesis/                # Núcleo da transição de arquitetura
│   └── vault/              # Onde residem os arquivos .cngsm.skill.json
│       ├── core-modules/   # Módulos fundamentais do sistema
│       └── community/      # Módulos expandidos pela comunidade
│
├── factory/                # Unidade de produção de tecnologia
│   ├── cngsm_factory.py    # Gerador central de DNA de skills
│   └── cngsm_module_factory.py # Gerador de módulos atômicos
│
└── docs/                   # Documentação técnica expandida
    ├── README.md           # Manifesto principal
    └── MANIFESTO.md        # Especificação técnica
```

---

## 🛡️ O Protocolo de Vault
Os arquivos no `vault/` são **imutáveis pelo orquestrador**. Qualquer mutação ou evolução de um módulo deve passar pela **CNGSM-Factory**, que cria um novo snapshot antes de atualizar o manifesto JSON. Isso garante o "Safe Evolution" do ecossistema.

## ⚙️ Integração com o PATH
Recomenda-se que o diretório `vault/` seja adicionado ao seu ambiente global de execução, permitindo que a LLM invoque subcomandos via roteamento dinâmico sem a necessidade de caminhos absolutos complexos.

---

**Assinatura Digital:**  
CNGSM — Cognitive Neural & Generative Systems Management  
Cloves Nascimento — Arquiteto de Ecossistemas Cognitivos
