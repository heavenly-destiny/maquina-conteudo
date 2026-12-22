#!/usr/bin/env python3
"""Segura o que é particular do dono antes de subir para este repositório PÚBLICO. Quem chama é o publicar.sh.

uso: trava_publicacao.py antes|limpar|conferir LISTA ["mensagem do commit"]

A LISTA mora fora daqui, no cérebro particular dele. Uma regra por linha (# é comentário):
  fora <caminho em cerebro/>   apaga do que foi copiado (aceita *)
  mantem <caminho>             deixa exatamente o que já está publicado (aceita *)
  trava <expressão>            aparecendo em nome, conteúdo, atalho ou mensagem, nada sobe
Na dúvida, reprova: lista que não abre, regra que não se entende ou busca que falha param o envio."""
import os, re, shutil, subprocess, sys, tempfile
from fnmatch import fnmatch
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def para(msg):
    sys.exit(f"Nada foi publicado. {msg}")


def git(*a, ok=(0,), env=None):
    r = subprocess.run(["git", "-C", str(RAIZ), *a], capture_output=True, env={**os.environ, **(env or {})})
    if r.returncode not in ok:
        para(f"O git falhou em '{a[0]}': {r.stderr.decode(errors='replace').strip()[:300]}")
    return r.stdout


def ler(lista):
    try:
        linhas = Path(lista).read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeError) as e:
        para(f"Não consegui ler a lista do que não pode sair: {e}")
    regras = {"fora": [], "mantem": [], "trava": []}
    for n, l in enumerate(linhas, 1):
        l = l.strip()
        if not l or l.startswith("#"):
            continue
        tipo, _, alvo = l.partition(" ")
        alvo = alvo.strip()
        if tipo not in regras or not alvo:
            para(f"Linha {n} da lista não faz sentido: {l!r}")
        if tipo != "trava" and (alvo.startswith(("/", "~", "*")) or ".." in Path(alvo).parts):
            para(f"Linha {n} da lista aponta para um caminho perigoso: {alvo!r}")
        if tipo == "trava":
            try:
                if re.search(alvo, ""):
                    para(f"Linha {n} da lista casa com qualquer coisa: {alvo!r}")
            except re.error as e:
                para(f"Linha {n} da lista tem expressão inválida ({e}): {alvo!r}")
        regras[tipo].append(alvo)
    if not regras["trava"]:
        para("A lista não tem nenhuma regra 'trava'.")
    return regras


def antes(regras):
    """o que é mantido volta para a versão publicada: edição ainda não enviada ali se perderia"""
    if regras["mantem"]:
        mexido = git("status", "--porcelain", "--", *[f":(glob){m}" for m in regras["mantem"]], *[f":(glob){m}/**" for m in regras["mantem"]]).decode(errors="replace")
        if mexido:
            para("Você mexeu em arquivo que esta publicação deixa como está. Faça o commit dele antes:\n" + mexido)


def limpar(regras):
    for f in regras["fora"]:
        for p in sorted((RAIZ / "cerebro").glob(f)):
            if not p.parent.resolve().is_relative_to((RAIZ / "cerebro").resolve()):
                para(f"{p.relative_to(RAIZ)} passa por um atalho para fora da Forja. Não apaguei nada ali.")
            if p.is_dir() and not p.is_symlink():
                shutil.rmtree(p)
            else:
                p.unlink(missing_ok=True)
    for m in regras["mantem"]:
        onde = [f":(glob){m}", f":(glob){m}/**"]
        if not git("ls-files", "--", *onde):
            para(f"A lista manda manter {m!r}, e isso não está publicado.")
        git("checkout", "-q", "HEAD", "--", *[o for o in onde if git("ls-files", "--", o)])
        git("clean", "-fdq", "--", *onde)


def textos(blobs):
    """conteúdo dos arquivos de texto, lido do git de uma vez só"""
    with tempfile.TemporaryFile() as pede:
        pede.write("".join(f"{s}\n" for s in blobs).encode())
        pede.seek(0)
        p = subprocess.Popen(["git", "-C", str(RAIZ), "cat-file", "--batch"], stdin=pede, stdout=subprocess.PIPE)
        for sha in blobs:
            cab = p.stdout.readline().split()
            if len(cab) != 3:
                para(f"Não consegui ler {sha} no git.")
            b = p.stdout.read(int(cab[2]))
            p.stdout.read(1)
            if b"\0" not in b[:8192]:
                yield sha, b.decode("utf-8", "replace")
        p.stdout.close()
        p.wait()


def conferir(regras, mensagem=""):
    """olha o que está pronto para subir, a pasta como ela subiria agora e todo commit que ainda não subiu"""
    junto = "|".join(f"(?:{x})" for x in regras["trava"])
    rx = re.compile(junto, re.I)
    corrido = lambda s: re.sub(r"[\s\"']+", " ", s)   # quebra de linha ou aspas no meio do nome não escondem
    achou = {f"mensagem do commit: {mensagem}"} if rx.search(corrido(mensagem)) else set()
    with tempfile.TemporaryDirectory() as tmp:
        env = {"GIT_INDEX_FILE": f"{tmp}/indice"}
        real = RAIZ / os.fsdecode(git("rev-parse", "--git-path", "index").strip())
        arvores = []
        if real.exists():
            arvores.append(git("write-tree").decode().strip())
            shutil.copy2(real, env["GIT_INDEX_FILE"])
        git("add", "-A", env=env)
        arvores.append(git("write-tree", env=env).decode().strip())
    tem_head = subprocess.run(["git", "-C", str(RAIZ), "rev-parse", "-q", "--verify", "HEAD"], capture_output=True).returncode == 0
    pendentes = git("rev-list", "HEAD", "--not", "--remotes").decode().split() if tem_head else []
    for c in pendentes:
        if rx.search(corrido(git("log", "-1", "--format=%B", c).decode(errors="replace"))):
            achou.add(f"mensagem do commit {c[:7]}")
    onde = {}   # texto de até 3 MB (e destino de atalho) -> um nome de arquivo
    for a in dict.fromkeys([*arvores, *pendentes]):
        for item in git("ls-tree", "-r", "-l", "-z", a).split(b"\0"):
            if not item:
                continue
            meta, nome = item.split(b"\t", 1)
            modo, tipo, sha, tam = meta.decode().split()
            nome = os.fsdecode(nome)
            if rx.search(corrido(nome)) or rx.search(nome) or any(fnmatch(nome, f"cerebro/{f}") or fnmatch(nome, f"cerebro/{f}/*") for f in regras["fora"]):
                achou.add(nome)
            if tipo == "blob" and int(tam) <= 3_000_000:
                onde.setdefault(sha, nome + (" (atalho)" if modo == "120000" else ""))
        # -a: binário também conta. 1 = não achou; qualquer outro código é falha da busca
        r = subprocess.run(["git", "-C", str(RAIZ), "grep", "-lziaP", "-e", junto, a], capture_output=True)
        if r.returncode not in (0, 1):
            para(f"A busca falhou: {r.stderr.decode(errors='replace').strip()[:300]}")
        achou |= {os.fsdecode(x).split(":", 1)[1] for x in r.stdout.split(b"\0") if x}
    achou |= {onde[s] for s, txt in textos(list(onde)) if rx.search(corrido(txt))}
    if achou:
        para("Isto é particular e ia subir:\n" + "\n".join(f"  {x}" for x in sorted(achou)[:40]) + (f"\n  e mais {len(achou) - 40}" if len(achou) > 40 else ""))


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("antes", "limpar", "conferir"):
        sys.exit(__doc__)
    R = ler(sys.argv[2])
    if sys.argv[1] == "conferir":
        conferir(R, " ".join(sys.argv[3:]))
        print("limpo")
    else:
        globals()[sys.argv[1]](R)
