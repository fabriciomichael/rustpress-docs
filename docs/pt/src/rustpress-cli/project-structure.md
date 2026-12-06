# Estrutura dos projetos

O comando `rustpress new` cria uma estrutura inicial organizada para desenvolver aplicações web com RustPress Web.

A organização separa o código-fonte, as configurações, as rotas, os templates HTML, os recursos estáticos e os ficheiros armazenados pela aplicação.

## 1. Estrutura geral

Ao executar:

```bash
rustpress new my_app
```

O RustPress CLI cria uma estrutura semelhante à seguinte:

```text
my_app/
├── src/
│   ├── config/
│   │   ├── mod.rs
│   │   ├── server.rs
│   │   ├── database.rs
│   │   └── templates.rs
│   ├── controllers/
│   │   ├── mod.rs
│   │   └── home_controller.rs
│   ├── middleware/
│   │   └── mod.rs
│   ├── models/
│   │   └── mod.rs
│   ├── routes/
│   │   ├── mod.rs
│   │   └── web.rs
│   └── main.rs
├── views/
│   ├── layouts/
│   │   └── main.html
│   ├── pages/
│   │   └── home.html
│   ├── partials/
│   │   ├── header.html
│   │   ├── footer.html
│   │   ├── navbar.html
│   │   ├── flash.html
│   │   └── loading.html
│   ├── components/
│   └── errors/
│       ├── 400.html
│       ├── 401.html
│       ├── 403.html
│       ├── 404.html
│       ├── 405.html
│       └── 500.html
├── public/
│   ├── css/
│   ├── js/
│   └── images/
├── storage/
│   ├── uploads/
│   │   ├── images/
│   │   ├── documents/
│   │   ├── receipts/
│   │   ├── profiles/
│   │   ├── products/
│   │   └── others/
│   ├── temp/
│   ├── README.md
│   └── .gitkeep
├── tests/
├── Cargo.toml
├── README.md
├── .gitignore
└── .env.example
```

Esta estrutura constitui um ponto de partida. À medida que a aplicação cresce, podes adicionar novos módulos, controladores, modelos, rotas e templates.

## 2. Directório `src/`

O directório `src/` contém o código-fonte Rust da aplicação.

### `src/main.rs`

É o ponto de entrada da aplicação. O ficheiro gerado:

- Carrega as variáveis de ambiente.
- Inicializa o motor de templates Tera.
- Carrega as configurações do servidor e da base de dados.
- Cria a instância de `App`.
- Configura o serviço de ficheiros estáticos.
- Regista as rotas.
- Inicia o servidor.

### `src/config/`

Contém os módulos de configuração da aplicação.

| Ficheiro | Responsabilidade |
|---|---|
| `mod.rs` | Declara e exporta os módulos de configuração. |
| `server.rs` | Define a configuração do servidor, incluindo endereço e porta. |
| `database.rs` | Define os parâmetros de configuração da base de dados. |
| `templates.rs` | Inicializa e disponibiliza a instância partilhada do Tera. |

A configuração do servidor utiliza as variáveis `RUSTPRESS_HOST` e `RUSTPRESS_PORT`.

A configuração da base de dados utiliza variáveis como `DB_DRIVER`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` e `DB_PASSWORD`.

**Nota:** o ficheiro `database.rs` disponibiliza a estrutura de configuração e a construção de uma string de ligação MySQL. Não implementa, por si só, uma ligação efectiva à base de dados.

### `src/controllers/`

Contém os controladores responsáveis por processar as operações associadas às rotas e preparar as respostas da aplicação.

O projecto inicial inclui:

- `mod.rs`: regista os módulos de controladores.
- `home_controller.rs`: contém o controlador da página inicial.

Podes criar novos controladores com:

```bash
rustpress make controller User
```

### `src/middleware/`

Destina-se à implementação de middleware, utilizados para executar operações durante o processamento dos pedidos HTTP.

Por exemplo, podes adicionar componentes para autenticação, autorização e outras verificações.

Para gerar um middleware:

```bash
rustpress make middleware Auth
```

### `src/models/`

Destina-se à definição dos modelos utilizados pela aplicação, permitindo organizar as estruturas e a lógica associadas aos dados.

Para criar um modelo:

```bash
rustpress make model User
```

### `src/routes/`

Contém a definição e o registo das rotas da aplicação.

O ficheiro `web.rs` inclui o registo inicial da rota principal (`/`), enquanto `mod.rs` declara o módulo de rotas.

Podes expandir este módulo à medida que adicionas novas funcionalidades.

## 3. Directório `views/`

O directório `views/` contém os templates HTML utilizados para apresentar as páginas da aplicação.

O projecto gerado integra o motor de templates [Tera](https://keats.github.io/tera/), que permite utilizar herança de layouts, blocos, inclusão de ficheiros e variáveis nos templates.

### `views/layouts/`

Contém os layouts reutilizáveis da aplicação.

O ficheiro `main.html` define a estrutura HTML principal e disponibiliza um bloco de conteúdo para as páginas que herdam esse layout.

### `views/pages/`

Contém os templates das páginas da aplicação.

O projecto inicial inclui `home.html`, correspondente à página inicial.

### `views/partials/`

Contém fragmentos HTML reutilizáveis que podem ser incluídos em diferentes templates.

São gerados os seguintes ficheiros:

- `header.html`: cabeçalho.
- `footer.html`: rodapé.
- `navbar.html`: navegação.
- `flash.html`: área reservada para mensagens.
- `loading.html`: indicador de carregamento.

### `views/components/`

Destina-se a componentes HTML reutilizáveis, como botões, cartões, alertas e outros elementos de interface.

Podes criar componentes com:

```bash
rustpress make components button
```

### `views/errors/`

Contém páginas HTML para diferentes situações de erro HTTP.

O projecto inicial disponibiliza páginas para os códigos:

- 400 — Pedido inválido.
- 401 — Autenticação necessária.
- 403 — Acesso proibido.
- 404 — Página não encontrada.
- 405 — Método não permitido.
- 500 — Erro interno do servidor.

## 4. Directório `public/`

O directório `public/` destina-se aos recursos estáticos da aplicação, como folhas de estilo, scripts JavaScript e imagens.

A estrutura inicial inclui:

| Directório | Finalidade |
|---|---|
| `css/` | Folhas de estilo. |
| `js/` | Ficheiros JavaScript. |
| `images/` | Imagens e outros recursos visuais. |

No ponto de entrada gerado, o RustPress Web disponibiliza estes recursos através do prefixo `/assets`:

```rust
app.static_files("/assets", "public");
```

Por exemplo, um ficheiro localizado em `public/css/style.css` pode ser referenciado através do endereço `/assets/css/style.css`.

## 5. Directório `storage/`

O directório `storage/` destina-se ao armazenamento de ficheiros da aplicação,
