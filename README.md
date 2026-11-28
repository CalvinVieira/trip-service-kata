# Trip Service — Evolução e Modernização de um Sistema Legado

Trabalho da disciplina de Evolução de Software (UCSAL, 2026.2): análise, engenharia reversa e
refatoração do **Trip Service Kata**, um exemplo clássico de código legado com dependências
"hard-wired" (sessão HTTP e banco de dados acoplados direto na regra de negócio).

Base original: [sandromancuso/trip-service-kata](https://github.com/sandromancuso/trip-service-kata)
(versão Python de [bricef](https://github.com/bricef/trip-service-kata)). Mantivemos apenas a
implementação em Python. O README original está em [`docs/README_upstream.md`](docs/README_upstream.md).

## Regras de negócio

Imagine uma rede social para viajantes:

- É preciso estar logado para ver qualquer conteúdo; se não estiver, o código lança uma exceção.
- Só é possível ver as viagens de outro usuário se você for amigo dele.

## Estrutura

```
legacy/                  # Código legado CONGELADO. Não editar. Serve de "Antes" e para a demo.
  tripservice.py         #   ponto de partida exato do que está em src/
  tripservice_original.py
  tripservice_mechanical/ #  tradução literal do Java (tem bugs; ver docs/etapa-2)
src/trip_service/        # Código que está sendo refatorado ("Depois")
tests/                   # Testes automatizados (pytest)
docs/etapa-1..5/         # Entregáveis de cada etapa do projeto
.github/                 # CI, templates de issue e de pull request
```

## Como rodar

Requisitos: Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest                           # roda os testes com relatório de cobertura
```

## Etapas do projeto

| Etapa | Entregável | Peso |
|---|---|---|
| 1 | Escolha e descrição do sistema legado | 1,0 |
| 2 | Engenharia reversa e diagnóstico técnico | 2,0 |
| 3 | Refatoração prática + testes automatizados | 3,0 |
| 4 | Relatório técnico (ABNT, mín. 8 páginas) | 2,0 |
| 5 | Apresentação e demonstração (legado vs. refatorado) | 1,0 |

O andamento fica nas [Issues](../../issues). Antes de contribuir, leia o
[CONTRIBUTING.md](CONTRIBUTING.md).
