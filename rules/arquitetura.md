# Regras de Arquitetura e Design

Baseadas em boas práticas de engenharia de software otimizadas para manutenção humana e desenvolvimento assistido por agentes de IA (baixo acoplamento, fronteiras claras e baixo custo de contexto).

---

## 1. Padrão Arquitetural Recomendado (Para Projetos Novos)

Quando iniciar um projeto novo sem arquitetura pré-existente, combine os 3 pilares abaixo:

1. **Vertical Slice Architecture (Organização por Feature):**
   - Organize o código por **funcionalidade / caso de uso** (ex.: `features/checkout/`, `features/auth/`), não espalhando uma mesma feature por 6 pastas técnicas separadas (`controllers/`, `services/`, `repositories/`, `dtos/`, `mappers/`).
   - **Por quê:** reduz o número de arquivos que humanos e agentes precisam abrir para entender ou alterar uma feature, evitando erros de integração e *context rot*.

2. **Functional Core / Imperative Shell (Domínio Puro vs. I/O):**
   - **Functional Core:** coloque regras de negócio, cálculos, validações e transições de estado em **funções puras** (recebem dados, retornam resultado, zero dependência de banco, HTTP, relógio real ou filesystem).
   - **Imperative Shell:** mantenha uma camada fina nas bordas que faz I/O (rotas HTTP, queries SQL, chamadas externas, UI) e delega decisões ao núcleo puro.
   - **Por quê:** testes unitários ficam instantâneos, determinísticos e livres de mocks frágeis.

3. **Modular Monolith / Fronteiras Explícitas:**
   - Cada módulo/feature expõe uma **interface pública mínima** (ex.: `index.ts`, `__init__.py`, pacote público).
   - Proibido importar arquivos internos privados de outra feature diretamente.

*(Em projetos já existentes, **respeite a arquitetura local** documentada em `PROJECT_CONTEXT.md` — só proponha migração com aprovação explícita.)*

---

## 2. Regra de Locais Compartilhados (*Blast Radius*)

Código compartilhado (`shared/`, `common/`, `core/`, `utils/`, componentes base de UI, tipos globais) é a maior fonte de regressões em projetos que crescem:

- **Regra da Terceira Ocorrência (Rule of Three):** não mova código para `shared/` na primeira ou segunda vez. Só extraia quando houver **3 usos reais** e semânticas realmente idênticas (duplicação leve é melhor que abstração errada).
- **Mapeamento obrigatório de impacto:** antes de alterar qualquer arquivo em `shared/` ou `core/`, busque **todos os chamadores** no repositório e liste o impacto.
- **Compatibilidade retroativa:** evite mudar assinaturas ou valores padrão de utilitários compartilhados silenciosamente; se precisar alterar, atualize todos os consumidores e adicione testes cobrindo os usos críticos.

---

## 3. Princípios de Design Obrigatórios

- **SRP (Responsabilidade Única):** cada função ou módulo deve ter um motivo claro para mudar.
- **Injeção de Dependências nas Fronteiras:** clientes HTTP, relógio (`now()`), geradores de ID e repositórios devem ser injetáveis para permitir testes isolados.
- **Separação de Regra de Negócio vs. Framework:** regras descritas em `docs/BUSINESS_RULES.md` não devem ficar escondidas dentro de handlers de UI ou middlewares de framework.
- **Anti-Patterns Proibidos:**
  - *God Objects / God Services* (arquivos com >400–500 linhas misturando domínios).
  - Dependências circulares entre módulos.
  - Estado global mutável oculto.
  - Abstrações especulativas (interfaces/factories com 1 única implementação sem necessidade real de polimorfismo ou teste).
