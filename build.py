#!/usr/bin/env python3
"""build.py — gera os arquivos distribuíveis a partir da pasta-fonte `estudo-concursos/`.

A ÚNICA fonte da verdade é a pasta `estudo-concursos/`. Os três arquivos abaixo são GERADOS:
  estudo-concursos.skill                 zip da skill (nomes com "/", ordem e datas fixas)
  estudo-concursos-prompt-unico.md       tudo em um texto só, para colar em qualquer chat
  estudo-concursos-prompt-nucleo.md      versão compacta (SKILL + sites + modelo de relatório)

Uso
  python build.py             valida e (re)gera os arquivos
  python build.py --check     não escreve nada; falha se os arquivos gerados estiverem desatualizados
  python build.py --validate  só valida a skill (frontmatter, tamanho, arquivos citados)

Só usa a biblioteca padrão do Python 3.11+. Nunca edite os arquivos gerados à mão.
"""
import argparse
import io
import re
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PASTA = RAIZ / "estudo-concursos"
SAIDA_ZIP = RAIZ / "estudo-concursos.skill"
SAIDA_UNICO = RAIZ / "estudo-concursos-prompt-unico.md"
SAIDA_NUCLEO = RAIZ / "estudo-concursos-prompt-nucleo.md"

DATA_FIXA = (1980, 1, 1, 0, 0, 0)  # builds reproduzíveis
IGNORAR = {"__pycache__", ".DS_Store", "Thumbs.db"}
LIMITE_DESCRICAO = 1024
LIMITE_LINHAS_SKILL = 500

# (letra, arquivo, título curto, entra no núcleo?)
ANEXOS = [
    ("A", "references/sites-provas.md", "sites-provas.md", True),
    ("B", "references/modelo-relatorio.md", "modelo-relatorio.md", True),
    ("C", "references/metodo-estudo.md", "metodo-estudo.md", False),
    ("D", "references/estilos-bancas.md", "estilos-bancas.md", False),
    ("E", "references/professores-e-fontes.md", "professores-e-fontes.md", False),
    ("F", "scripts/ranking.py", "scripts/ranking.py (só se puder executar código)", False),
]


# ----------------------------------------------------------------------------
# Leitura
# ----------------------------------------------------------------------------
def ler_texto(caminho: Path) -> str:
    """UTF-8, fim de linha sempre \\n (o build é igual no Windows, Mac e Linux)."""
    return caminho.read_bytes().decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


def separar_frontmatter(texto: str):
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", texto, re.S)
    if not m:
        raise ValueError("SKILL.md precisa começar com um bloco de frontmatter entre linhas '---'.")
    return m.group(1), m.group(2)


def campo_frontmatter(fm: str, nome: str):
    """Lê `nome: valor` simples ou `nome: >` / `nome: |` com linhas indentadas."""
    linhas = fm.split("\n")
    for i, linha in enumerate(linhas):
        m = re.match(rf"^{re.escape(nome)}:\s*(.*)$", linha)
        if not m:
            continue
        valor = m.group(1).strip()
        if valor in (">", "|", ">-", "|-"):
            partes = []
            for seguinte in linhas[i + 1:]:
                if seguinte.startswith((" ", "\t")) or not seguinte.strip():
                    partes.append(seguinte.strip())
                else:
                    break
            return " ".join(p for p in partes if p)
        return valor.strip("\"'")
    return None


def versao_da_skill(fm: str):
    m = re.search(r"^\s+version:\s*[\"']?([^\"'\n]+)[\"']?\s*$", fm, re.M)
    return m.group(1).strip() if m else None


# ----------------------------------------------------------------------------
# Validação
# ----------------------------------------------------------------------------
def validar():
    erros = []
    skill_md = PASTA / "SKILL.md"
    if not skill_md.exists():
        return [f"Não achei {skill_md}"]
    texto = ler_texto(skill_md)
    try:
        fm, corpo = separar_frontmatter(texto)
    except ValueError as e:
        return [str(e)]

    nome = campo_frontmatter(fm, "name")
    desc = campo_frontmatter(fm, "description")
    if nome != PASTA.name:
        erros.append(f"name ({nome!r}) deve ser igual ao nome da pasta ({PASTA.name!r}).")
    if not nome or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nome):
        erros.append("name deve usar só minúsculas, números e hífens.")
    if not desc:
        erros.append("description ausente.")
    elif len(desc) > LIMITE_DESCRICAO:
        erros.append(f"description tem {len(desc)} caracteres (limite {LIMITE_DESCRICAO}).")
    if not versao_da_skill(fm):
        erros.append("metadata.version ausente no frontmatter.")
    linhas = texto.count("\n") + 1
    if linhas > LIMITE_LINHAS_SKILL:
        erros.append(f"SKILL.md tem {linhas} linhas (limite recomendado {LIMITE_LINHAS_SKILL}); mova detalhes para references/.")

    citados = set(re.findall(r"`((?:references|scripts)/[\w./-]+)`", corpo))
    for rel in sorted(citados):
        if not (PASTA / rel).exists():
            erros.append(f"SKILL.md cita `{rel}`, que não existe.")
    for _, rel, _, _ in ANEXOS:
        if not (PASTA / rel).exists():
            erros.append(f"Anexo esperado não existe: {rel}")
    return erros


# ----------------------------------------------------------------------------
# Geração
# ----------------------------------------------------------------------------
def arquivos_da_skill():
    achados = []
    for caminho in sorted(PASTA.rglob("*")):
        if caminho.is_dir():
            continue
        if any(parte in IGNORAR for parte in caminho.parts) or caminho.suffix == ".pyc":
            continue
        achados.append(caminho)
    return achados


def montar_zip() -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for caminho in arquivos_da_skill():
            nome = caminho.relative_to(RAIZ).as_posix()  # SEMPRE barra normal
            info = zipfile.ZipInfo(nome, DATA_FIXA)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o644 << 16
            conteudo = ler_texto(caminho).encode("utf-8") if caminho.suffix in {".md", ".py", ".csv", ".txt"} else caminho.read_bytes()
            z.writestr(info, conteudo)
    return buf.getvalue()


def corpo_skill_completo() -> str:
    return ler_texto(PASTA / "SKILL.md").rstrip("\n")


def montar_prompt(nucleo: bool) -> str:
    fm, _ = separar_frontmatter(ler_texto(PASTA / "SKILL.md"))
    versao = versao_da_skill(fm) or "?"
    if nucleo:
        titulo = f"# ESTUDO PARA CONCURSOS (by Gabriel Henriques Sales) — versão compacta v{versao} para colar no chat"
        aviso = (
            "**Versão compacta:** inclui o método principal, a lista de sites e o modelo de relatório. "
            "NÃO inclui os anexos de estilos de bancas, método de estudo detalhado, professores/fontes e o script de ranking. "
            "Se o usuário pedir algo que dependa deles, diga que esse material não foi colado e sugira colar o "
            "prompt único completo; não invente o conteúdo desses anexos.\n\n"
        )
    else:
        titulo = f"# ESTUDO PARA CONCURSOS (by Gabriel Henriques Sales) — versão completa v{versao} para colar no chat"
        aviso = ""

    cabecalho = (
        f"{titulo}\n\n"
        "**Como usar:** cole TODO este texto no início de uma conversa com o assistente (Muse, ChatGPT, Gemini, Claude etc.) "
        "e escreva em seguida, por exemplo: \"Use as instruções acima. Quero estudar para o concurso da PRF\" ou "
        "\"Quero o ranking de Direito Constitucional na banca Cebraspe\" ou \"Monte um ciclo de estudos com minhas horas\".\n\n"
        "**Instrução ao assistente:** siga o método abaixo sempre que eu falar de concurso, edital, banca, provas anteriores, "
        "\"o que mais cai\", ciclo de estudos ou professores de concurso. Se você não tiver busca na web ou execução de código, "
        "use o modo de contingência. Onde o texto cita arquivos em references/ ou scripts/, use o conteúdo dos anexos ao final deste texto.\n\n"
        f"{aviso}"
        "<!-- GERADO por build.py a partir de estudo-concursos/. Não edite à mão. -->\n\n"
        "---\n\n"
    )
    partes = [cabecalho, corpo_skill_completo(), "\n"]
    for letra, rel, titulo_anexo, no_nucleo in ANEXOS:
        if nucleo and not no_nucleo:
            continue
        conteudo = ler_texto(PASTA / rel).rstrip("\n")
        if rel.endswith(".py"):
            conteudo = f"```python\n{conteudo}\n```"
        partes.append(f"\n---\n# ANEXO {letra} — {titulo_anexo}\n\n{conteudo}\n")
    return "".join(partes)


def artefatos_esperados():
    return {
        SAIDA_ZIP: montar_zip(),
        SAIDA_UNICO: montar_prompt(nucleo=False).encode("utf-8"),
        SAIDA_NUCLEO: montar_prompt(nucleo=True).encode("utf-8"),
    }


# ----------------------------------------------------------------------------
# Comparação (o deflate pode variar entre versões do zlib, então o zip é comparado por conteúdo)
# ----------------------------------------------------------------------------
def zip_para_dict(dados: bytes):
    with zipfile.ZipFile(io.BytesIO(dados)) as z:
        return {i.filename: z.read(i.filename) for i in z.infolist()}


def desatualizados(esperados):
    ruins = []
    for caminho, esperado in esperados.items():
        if not caminho.exists():
            ruins.append(f"{caminho.name}: não existe (rode `python build.py`).")
            continue
        atual = caminho.read_bytes()
        if caminho.suffix == ".skill":
            try:
                igual = zip_para_dict(atual) == zip_para_dict(esperado)
            except zipfile.BadZipFile:
                igual = False
        else:
            igual = atual.decode("utf-8").replace("\r\n", "\n") == esperado.decode("utf-8")
        if not igual:
            ruins.append(f"{caminho.name}: desatualizado em relação à pasta estudo-concursos/ (rode `python build.py`).")
    return ruins


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modo = ap.add_mutually_exclusive_group()
    modo.add_argument("--check", action="store_true", help="só confere se os arquivos gerados estão em dia")
    modo.add_argument("--validate", action="store_true", help="só valida a skill")
    a = ap.parse_args(argv)

    erros = validar()
    if erros:
        print("Validação falhou:", file=sys.stderr)
        for e in erros:
            print(f"  - {e}", file=sys.stderr)
        return 1
    if a.validate:
        print("Skill válida.")
        return 0

    esperados = artefatos_esperados()
    if a.check:
        ruins = desatualizados(esperados)
        if ruins:
            for r in ruins:
                print(f"  - {r}", file=sys.stderr)
            return 1
        print("Arquivos gerados estão em dia.")
        return 0

    for caminho, dados in esperados.items():
        caminho.write_bytes(dados)
        print(f"gerado: {caminho.name} ({len(dados) / 1024:.1f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
