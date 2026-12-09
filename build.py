#!/usr/bin/env python3
"""Gera obra.txt (um dominio por linha) para o /ip dns adlist da RB do canteiro."""
import re, sys, urllib.request, datetime

FONTES = [l.split("#")[0].strip() for l in open("fontes.txt", encoding="utf-8")]
FONTES = [f for f in FONTES if f]
NOME = re.compile(r"^(?=.{1,253}$)([a-z0-9_-]{1,63}\.)+[a-z0-9-]{2,63}$")

def ler_dominios(linhas):
    for l in linhas:
        l = l.split("#")[0].strip().lower()
        if not l:
            continue
        p = l.split()
        d = p[1] if len(p) >= 2 and p[0] in ("0.0.0.0", "127.0.0.1", "::1", "::") else p[0]
        if d in ("localhost", "0.0.0.0", "broadcasthost", "local"):
            continue
        if NOME.match(d):
            yield d

def baixar(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bloqueio-obra"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8", "ignore").splitlines()

def main():
    total = set()
    for url in FONTES:
        try:
            d = set(ler_dominios(baixar(url)))
        except Exception as e:
            print(f"ERRO ao baixar {url}: {e}", file=sys.stderr)
            sys.exit(1)  # nao publica lista incompleta
        print(f"{len(d):>7}  {url}")
        total |= d
    extras = set(ler_dominios(open("extras.txt", encoding="utf-8")))
    print(f"{len(extras):>7}  extras.txt")
    total |= extras
    # liberados: remove o dominio e todos os subdominios
    lib = [l.split("#")[0].strip().lower() for l in open("liberados.txt", encoding="utf-8")]
    lib = tuple(x for x in lib if x)
    antes = len(total)
    total = {d for d in total if not any(d == x or d.endswith("." + x) for x in lib)}
    print(f"{antes - len(total):>7}  removidos por liberados.txt")
    if len(total) < 20000:
        print("Lista pequena demais, algo deu errado. Nao publicado.", file=sys.stderr)
        sys.exit(1)
    agora = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with open("obra.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# bloqueio-obra - gerado em {agora} - {len(total)} dominios\n")
        f.write("\n".join(sorted(total)) + "\n")
    print(f"{len(total):>7}  TOTAL em obra.txt")

if __name__ == "__main__":
    main()
