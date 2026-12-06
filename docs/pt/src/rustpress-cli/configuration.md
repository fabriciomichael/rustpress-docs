# Configuração

O RustPress CLI gera uma estrutura de configuração para facilitar a gestão das principais definições de uma aplicação RustPress Web.

A configuração inicial está organizada em módulos Rust e utiliza variáveis de ambiente para definir parâmetros que podem variar entre ambientes de desenvolvimento e produção.

## 1. Ficheiros de configuração

Os ficheiros de configuração encontram-se em `src/config/`:

```text
src/
└── config/
    ├── mod.rs
    ├── server.rs
    ├── database.rs
    └── templates.rs
```

Cada módulo tem uma responsabilidade específica:

| Ficheiro | Responsabilidade |
|---|---|
| `mod.rs` | Declara os módulos e exporta as estruturas de configuração. |
| `server.rs` | Configura o endereço e a porta do servidor. |
| `database.rs` | Define os parâmetros de configuração da base de dados. |
| `templates.rs` | Inicializa e disponibiliza a instância partilhada do Tera. |

## 2. Variáveis de ambiente

O projecto inclui um ficheiro `.env.example` com as variáveis de ambiente utilizadas pela configuração inicial.

```env
# RustPress Server
RUSTPRESS_HOST=127.0.0.1
RUSTPRESS_PORT=3000

# Database
DB_DRIVER=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=rustpress_db
DB_USER=root
DB_PASSWORD=
```

Para utilizar estas definições, cria um ficheiro `.env` na raiz do projecto, com base no exemplo:

```powershell
Copy-Item .env.example .env
```

Edita o ficheiro `.env` e define os valores adequados ao teu ambiente.

O ficheiro `.env` está incluído no `.gitignore`, evitando que credenciais e configurações locais sejam adicionadas acidentalmente ao repositório.

**Importante:** não publiques credenciais reais nem palavras-passe no controlo de versões.

## 3. Configuração do servidor

O ficheiro `src/config/server.rs` disponibiliza a estrutura `ServerConfig`, responsável por carregar as definições do servidor.

As variáveis utilizadas são:

| Variável | Valor predefinido | Descrição |
|---|---|---|
| `RUSTPRESS_HOST` | `127.0.0.1` | Endereço de escuta do servidor. |
| `RUSTPRESS_PORT` | `3000` | Porta do servidor. |

A configuração pode ser carregada através de:

```rust
use config::ServerConfig;

let server_config = ServerConfig::from_env();
let address = server_config.address();
```

O método `from_env()` obtém os valores das variáveis de ambiente. Se não encontrar um valor válido, utiliza os valores predefinidos.

O método `address()` combina o endereço e a porta, produzindo uma string no formato `host:port`.

Por exemplo:

```text
127.0.0.1:3000
```

Para alterar o endereço e a porta, modifica as respectivas variáveis no ficheiro `.env`.

## 4. Configuração da base de dados

O ficheiro `src/config/database.rs` disponibiliza a estrutura `DatabaseConfig`, que reúne os parâmetros necessários para descrever uma configuração de base de dados.

As variáveis utilizadas são:

| Variável | Valor predefinido | Descrição |
|---|---|---|
| `DB_DRIVER` | `mysql` | Identifica o motor de base de dados configurado. |
| `DB_HOST` | `127.0.0.1` | Endereço do servidor da base de dados. |
| `DB_PORT` | `3306` | Porta de ligação. |
| `DB_NAME` | `rustpress_db` | Nome da base de dados. |
| `DB_USER` | `root` | Utilizador da base de dados. |
| `DB_PASSWORD` | Vazio | Palavra-passe do utilizador. |

Para carregar a configuração:

```rust
use config::DatabaseConfig;

let database_config = DatabaseConfig::from_env();
```

A estrutura disponibiliza ainda dois métodos:

- `connection_string()`: constrói uma string de ligação no formato MySQL.
- `is_mysql()`: verifica se o valor de `DB_DRIVER` corresponde a `mysql`, sem distinguir maiúsculas de minúsculas.

**Nota:** esta estrutura apenas disponibiliza parâmetros e uma string de ligação. O projecto gerado não inclui, por si só, um cliente de base de dados nem estabelece uma ligação efectiva. A integração com um SGBD deve ser implementada separadamente.

## 5. Configuração do Tera

O RustPress CLI integra o motor de templates [Tera](https://keats.github.io/tera/) nos projectos gerados.

A configuração encontra-se em `src/config/templates.rs`.

O módulo utiliza `OnceLock<Tera>` para disponibilizar uma única instância partilhada do motor de templates durante a execução da aplicação.

A função `init()` carrega os templates encontrados através do padrão:

```text
views/**/*.html
```

A função `get()` permite aceder à instância inicializada:

```rust
let tera = config::templates::get();
```

### Inicialização

No ficheiro `src/main.rs`, o Tera é inicializado antes do registo das rotas:

```rust
dotenvy::dotenv().ok();

config::templates::init()?;

let mut app = App::new();

routes::web::register(&mut app)?;
```

Esta ordem é importante porque os controladores podem precisar de aceder aos templates durante o processamento dos pedidos.

### Utilização nos controladores

Um controlador pode criar um contexto e renderizar um template através da instância partilhada:

```rust
use tera::Context;
use rustpress_web::Response;

pub fn index() -> Response {
    let mut context = Context::new();

    context.insert("titulo", "Página inicial");

    match crate::config::templates::get()
        .render("pages/home.html", &context)
    {
        Ok(html) => Response::new().html(html),
        Err(error) => {
            eprintln!("Erro ao renderizar template: {error}");

            Response::new()
                .status(500)
                .html("Erro interno do servidor")
        }
    }
}
```

Para conhecer melhor a utilização de layouts, blocos, inclusões e contextos, consulta a documentação do [Tera](https://keats.github.io/tera/).

## 6. Carregamento das variáveis de ambiente

O projecto gerado utiliza a biblioteca `dotenvy` para carregar as variáveis definidas no ficheiro `.env`.

A chamada:

```rust
dotenvy::dotenv().ok();
```

é executada no início da função `main()`, antes da leitura das configurações do servidor e da base de dados.

Desta forma, os módulos de configuração podem obter os valores através de `std::env`.

## 7. Dependências do projecto

O ficheiro `Cargo.toml` gerado inclui as dependências principais:

```toml
[dependencies]
rustpress-web = "0.3.1"
tokio = { version = "1", features = ["full"] }
dotenvy = "0.15"
tera = { version = "2.4", features = ["glob_fs"] }
```

Cada dependência desempenha uma função:

- `rustpress-web`: framework web utilizado pela aplicação.
- `tokio`: runtime assíncrono.
- `dotenvy`: carregamento de variáveis de ambiente.
- `tera`: motor de templates HTML.

O manifesto também define opções para compilações de produção:

```toml
[profile.release]
lto = true
codegen-units = 1
panic = "abort"
```

Estas opções activam a optimização por Link Time Optimization, limitam as unidades de geração de código e definem o comportamento de pânico para a compilação de produção.

## 8. Personalizar a configuração

Podes adaptar os ficheiros de configuração às necessidades da tua aplicação.

Por exemplo, podes:

- Alterar o endereço e a porta do servidor.
- Definir os parâmetros da base de dados.
- Adicionar novos módulos de configuração.
- Expandir a configuração do Tera.
- Introduzir outras variáveis de ambiente.

Recomenda-se manter as configurações organizadas por responsabilidade, evitando concentrar todas as definições num único ficheiro.

## 9. Próximos passos

Depois de configurar a aplicação, podes aprofundar a integração entre o CLI e o framework:

- [Integração com RustPress Web](rustpress-web.md): conhecer a utilização conjunta do CLI e do framework.
- [Exemplos práticos](examples.md): acompanhar exemplos de utilização do RustPress CLI.
