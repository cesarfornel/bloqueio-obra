# bloqueio-obra

Lista de bloqueio por DNS da rede **consórcio** do canteiro (usuário ufv), usada no `/ip dns adlist` da RB do canteiro.
As redes cliente e gerência não usam esta lista.

- `fontes.txt`: listas base (StevenBlack: adulto, bets, redes sociais).
- `extras.txt`: o que as listas base não cobrem (Kwai, Threads, bets brasileiras, apps de namoro).
- `liberados.txt`: nunca bloqueados, incluindo subdomínios (WhatsApp, LinkedIn; Instagram passou a ser bloqueado em 25/12/2026).
- O GitHub Actions roda todo dia e publica `obra.txt` no branch `dist`:
  https://raw.githubusercontent.com/cesarfornel/bloqueio-obra/dist/obra.txt
