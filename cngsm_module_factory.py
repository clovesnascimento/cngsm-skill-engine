import os, json, zipfile, shutil, datetime
from pathlib import Path

class CNGSMModuleFactory:
    """CNGSM — Cognitive Neural & Generative Systems Management
    Cloves Nascimento — Arquiteto de Ecossistemas Cognitivos
    
    A CNGSM-Module-Factory é a autoridade na criação de módulos
    atômicos de inteligência para o ecossistema Soberano."""

    @staticmethod
    def ignite(module_name, target_path):
        """Inicializa a estrutura de DNA de um novo módulo CNGSM."""
        base = Path(target_path) / module_name
        if base.exists():
            print(f"[CNGSM] Alerta: O território {base} já está ocupado.")
            return
        
        for sub in ['scripts', 'references', 'assets']:
            (base / sub).mkdir(parents=True, exist_ok=True)
            
        skill_md_content = f"""# {module_name}

## 🜂 INTENÇÃO SINTÉTICA
Este módulo foi forjado pela **CNGSM-FACTORY**. 
Foco: Monitoramento ético, financeiro e técnico da execução autônoma.

## ⚙️ INSTRUMENTAÇÃO
- TODO: Definir binário Rust para Check de Integridade em tempo de execução.
- TODO: Implementar lógica de controle de custos de API.

---
**Assinatura Digital:**
CNGSM — Cognitive Neural & Generative Systems Management
Cloves Nascimento — Arquiteto de Ecossistemas Cognitivos
"""
        (base / 'SKILL.md').write_text(skill_md_content, encoding='utf-8')
        print(f"[CNGSM] Módulo '{module_name}' IGNITED com sucesso em {target_path}")

    @staticmethod
    def snapshot(workspace_path):
        """Protocolo Safe Evolution: Backup atômico antes de qualquer mutação."""
        archive_dir = Path(workspace_path) / '.cngsm_archive'
        archive_dir.mkdir(exist_ok=True)
        ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        zip_path = archive_dir / f'snapshot_{ts}.zip'
        
        try:
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
                for root, dirs, files in os.walk(workspace_path):
                    if '.cngsm_archive' in root: continue
                    for f in files:
                        file_path = os.path.join(root, f)
                        z.write(file_path, os.path.relpath(file_path, workspace_path))
            print(f"[CNGSM] Snapshot Safe Evolution criado em .cngsm_archive")
        except Exception as e:
            print(f"[CNGSM] Falha no Snapshot: {e}")

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 2:
        action = sys.argv[1].lower()
        if action == 'ignite':
            CNGSMModuleFactory.ignite(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ".")
        elif action == 'snapshot':
            CNGSMModuleFactory.snapshot(sys.argv[2])
    else:
        print('CNGSM MODULE-FACTORY | ignite <name> <path> | snapshot <path>')
