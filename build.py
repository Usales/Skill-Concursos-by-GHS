#!/usr/bin/env python3
"""Gera estudo-concursos.skill (zip POSIX) e os prompts a partir da pasta fonte.

Uso (na raiz do repo):
  python build.py
  python build.py --check   # também roda ranking --self-check
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL_DIR = ROOT / "estudo-concursos"
SKILL_ZIP = ROOT / "estudo-concursos.skill"
PROMPT_NUCLEO = ROOT / "estudo-concursos-prompt-nucleo.md"
PROMPT_COMPLETO = ROOT / "estudo-concursos-prompt-unico.md"

HEADER_NUCLEO = """# ESTUDO PARA CONCURSOS (by Gabriel Henriques Sales) — núcleo para colar no chat

**Como usar:** cole este texto no início da conversa e diga o concurso/banca.
Se o assistente precisar de bancas, método detalhado, professores ou do script, cole depois o anexo correspondente do repositório (`references/` ou o prompt completo).

**Instrução ao assistente:** siga o método abaixo. Sem busca na web ou Python, use o modo de contingência. Arquivos em `references/` e `scripts/` estão no repositório; se não tiver acesso, peça ao usuário o anexo.

---

"""

HEADER_COMPLETO = """# ESTUDO PARA CONCURSOS (by Gabriel Henriques Sales) — versão completa para colar no chat

**Como usar:** cole TODO este texto se não houver acesso aos arquivos do repositório.
Preferência: use `estudo-concursos-prompt-nucleo.md` e só cole anexos sob demanda (bancas, método, professores, script).

**Instrução ao assistente:** siga o método abaixo. Onde o texto cita `references/` ou `scripts/`, use os anexos ao final.

---

"""


def pack_skill() -> None:
    if not SKILL_DIR.is_dir():
        sys.exit(f"Pasta não encontrada: {SKILL_DIR}")
    if SKILL_ZIP.exists():
        SKILL_ZIP.unlink()
    # arcname com as_posix() → barras / (compatível Linux/macOS/claude.ai)
    with zipfile.ZipFile(SKILL_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(SKILL_DIR.rglob("*")):
            if path.is_file():
                arc = path.relative_to(ROOT).as_posix()
                zf.write(path, arcname=arc)
    names = zipfile.ZipFile(SKILL_ZIP).namelist()
    bad = [n for n in names if "\\" in n]
    if bad:
        sys.exit(f"Zip com barra invertida (inválido): {bad[:3]}")
    if "estudo-concursos/SKILL.md" not in names:
        sys.exit(f"SKILL.md ausente no zip. Entradas: {names[:8]}")
    print(f"OK  {SKILL_ZIP.name} ({len(names)} arquivos, separador /)")


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def write_prompts() -> None:
    skill = read(SKILL_DIR / "SKILL.md")
    PROMPT_NUCLEO.write_text(HEADER_NUCLEO + skill, encoding="utf-8", newline="\n")
    print(f"OK  {PROMPT_NUCLEO.name} ({PROMPT_NUCLEO.stat().st_size} bytes)")

    parts = [
        HEADER_COMPLETO,
        skill,
        "\n\n---\n# ANEXO A — sites-provas.md\n\n",
        read(SKILL_DIR / "references" / "sites-provas.md"),
        "\n\n---\n# ANEXO B — modelo-relatorio.md\n\n",
        read(SKILL_DIR / "references" / "modelo-relatorio.md"),
        "\n\n---\n# ANEXO C — metodo-estudo.md\n\n",
        read(SKILL_DIR / "references" / "metodo-estudo.md"),
        "\n\n---\n# ANEXO D — estilos-bancas.md\n\n",
        read(SKILL_DIR / "references" / "estilos-bancas.md"),
        "\n\n---\n# ANEXO E — professores-e-fontes.md\n\n",
        read(SKILL_DIR / "references" / "professores-e-fontes.md"),
        "\n\n---\n# ANEXO F — scripts/ranking.py\n\n```python\n",
        read(SKILL_DIR / "scripts" / "ranking.py").rstrip() + "\n",
        "```\n",
    ]
    PROMPT_COMPLETO.write_text("".join(parts), encoding="utf-8", newline="\n")
    print(f"OK  {PROMPT_COMPLETO.name} ({PROMPT_COMPLETO.stat().st_size} bytes)")


def check_ranking() -> None:
    script = SKILL_DIR / "scripts" / "ranking.py"
    r = subprocess.run([sys.executable, str(script), "--self-check"], cwd=ROOT)
    if r.returncode != 0:
        sys.exit("ranking --self-check falhou")


def main() -> None:
    ap = argparse.ArgumentParser(description="Build da skill Estudo para Concursos")
    ap.add_argument("--check", action="store_true", help="roda ranking.py --self-check")
    args = ap.parse_args()
    pack_skill()
    write_prompts()
    if args.check:
        check_ranking()
    print("build concluído")


if __name__ == "__main__":
    main()
