# Como contribuir

O professor avalia a participação individual pelo **histórico de commits, pull requests e
revisões de código** no GitHub. Por isso, **cada integrante precisa ter commits e PRs no próprio
nome.** Commit feito no computador de outra pessoa conta para a outra pessoa.

## 1. Configuração inicial (uma vez só)

```bash
git clone https://github.com/CalvinVieira/trip-service-kata.git
cd trip-service-kata

# Use o MESMO e-mail da sua conta do GitHub, senão o commit não é ligado ao seu perfil
git config user.name  "Seu Nome"
git config user.email "seu-email-do-github@exemplo.com"

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest                           # tem que passar antes de você mexer em qualquer coisa
```

## 2. Fluxo de trabalho

A `master` é protegida: **ninguém faz push direto nela**. Toda mudança entra por pull request.

1. **Pegue uma issue.** Atribua a issue a você (*Assignees*) para que ninguém trabalhe na mesma
   coisa. Se o que você quer fazer não tem issue, crie uma antes.
2. **Atualize a master e crie uma branch:**
   ```bash
   git checkout master
   git pull
   git checkout -b tipo/numero-descricao-curta
   ```
   Exemplos: `test/7-testes-caracterizacao`, `refactor/9-extrair-session`, `docs/3-ficha-tecnica`.
3. **Faça commits pequenos** (veja o padrão abaixo). Um commit = uma mudança com sentido.
4. **Suba a branch e abra o PR:**
   ```bash
   git push -u origin tipo/numero-descricao-curta
   ```
   No GitHub, abra o PR para a `master`, preencha o template e escreva `Closes #N` na descrição
   para a issue fechar sozinha no merge.
5. **Peça revisão** de pelo menos 1 colega. O merge só acontece com 1 aprovação e o CI verde.
6. **Revise o PR dos outros.** Revisão também conta como participação. Comente de verdade:
   aponte nomes ruins, testes faltando, lógica confusa. "LGTM" sozinho não demonstra nada.

## 3. Padrão de commits

Usamos [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/), em português:

```
<tipo>: <descrição no imperativo, minúscula, sem ponto final>
```

| Tipo | Quando usar |
|---|---|
| `test` | adicionar ou ajustar testes |
| `refactor` | mudar a estrutura do código **sem mudar comportamento** |
| `fix` | corrigir um bug |
| `feat` | adicionar comportamento novo |
| `docs` | documentação e entregáveis das etapas |
| `chore` | configuração, dependências, CI |

Exemplos:

```
test: cobre caso de usuário não logado
refactor: extrai busca de usuário logado para método próprio
docs: adiciona relatório de débito técnico da etapa 2
```

## 4. Regras da refatoração

Estas regras vêm do próprio kata e do livro do Feathers (*Trabalho Eficaz com Código Legado*):

- **`legacy/` é congelado.** Nunca edite essa pasta. Ela é o "Antes" do relatório e da demo.
- **Teste antes de refatorar.** Não altere código de `src/` que ainda não está coberto por
  testes. A única exceção é a mudança mínima necessária para tornar o código testável (por
  exemplo, extrair a chamada à sessão para um ponto que o teste consiga substituir).
- **Os testes unitários não podem chamar a sessão nem o DAO reais.** Eles lançam
  `DependendClassCallDuringUnitTestException` de propósito. Use dublês (mock/stub/fake).
- **Não mude a interface pública de `getTripsByUser`** enquanto os testes de caracterização não
  estiverem prontos.
- **Refatoração não muda comportamento.** Se um teste precisou mudar de resultado esperado, isso
  não foi refatoração. Explique no PR.
- **Registre o "Antes vs. Depois".** Ao abrir um PR de refatoração, cole no template o trecho
  antes, o trecho depois e a técnica aplicada (nome do catálogo do Fowler, quando houver). Isso
  vira material direto para a Etapa 3 e para o relatório.

## 5. Antes de abrir o PR

- [ ] `pytest` passa localmente
- [ ] A cobertura não caiu
- [ ] Não mexi em `legacy/`
- [ ] A branch está atualizada com a `master` (`git pull origin master`)
- [ ] O PR referencia a issue (`Closes #N`)

## 6. Documentos das etapas

Os entregáveis ficam em `docs/etapa-N/`, em Markdown, e também entram por PR. O relatório final
em ABNT (Etapa 4) é montado a partir deles.
