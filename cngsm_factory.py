import os, json, zipfile, shutil, datetime
from pathlib import Path

class CNGSMFactory:
    """CNGSM — Cognitive Neural & Generative Systems Management
    Cloves Nascimento — Arquiteto de Ecossistemas Cognitivos
    
    A CNGSM-Factory substitui a antiga Meta-Factory para evitar conflitos de marca 
    e estabelecer o ponto de convergência absoluto do ecossistema."""

    @staticmethod
    def ignite(skill_name, target_path):
        """Inicializa a estrutura de DNA de uma nova skill."""
        base = Path(target_path) / skill_name
        if base.exists():
            print(f"[CNGSM] Alerta: Caminho {base} já existe.")
            return
        
        for sub in ['scripts', 'references', 'assets']:
            (base / sub).mkdir(parents=True, exist_ok=True)
            
        skill_md_content = f"""# {skill_name}

## 🜂 INTENÇÃO SINTÉTICA
Esta skill foi gerada pela **CNGSM-FACTORY**. 
Responsável pela governança e monitoramento ético/financeiro do enxame.

## ⚙️ INSTRUMENTAÇÃO
- TODO: Definir binário Rust de validação de custos.
- TODO: Implementar orquestração de limites de API.

---
**Assinatura Digital:**
CNGSM — Cognitive Neural & Generative Systems Management
Cloves Nascimento — Arquiteto de Ecossistemas Cognitivos
"""
        (base / 'SKILL.md').write_text(skill_md_content, encoding='utf-8')
        print(f"[CNGSM] 🚀 Skill '{skill_name}' IGNITED em {target_path}")

    @staticmethod
    def snapshot(workspace_path):
        """Protocolo Safe Evolution: Backup atômico antes da mutação."""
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
            print(f"[CNGSM] 🛡️ Snapshot Safe Evolution criado: {zip_path}")
        except Exception as e:
            print(f"[CNGSM] Erro no Snapshot: {e}")

if __name__ == '__main__':
    # Interface CLI simples para o Arquiteto
    import sys
    if len(sys.argv) > 2:
        action = sys.argv[1].lower()
        if action == 'ignite':
            CNGSMFactory.ignite(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ".")
        elif action == 'snapshot':
            CNGSMFactory.snapshot(sys.argv[2])
    else:
        print('CNGSM-FACTORY | Selecione: ignite <name> <path> | snapshot <path>')
