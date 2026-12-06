# Integração com RustPress Web

O RustPress CLI foi desenvolvido para facilitar a criação e o desenvolvimento de aplicações baseadas no [RustPress Web](https://github.com/fabriciomichael/rustpress-web).

Ao criar um novo projecto, o CLI gera uma aplicação Rust que utiliza o RustPress Web como framework HTTP, o Tokio como runtime assíncrono e o Tera como motor de templates.

Este capítulo apresenta a forma como os componentes gerados se integram com o framework.

## 1. Dependência do RustPress Web

O projecto gerado inclui o RustPress Web no ficheiro `Cargo.toml`:

```toml
[dependencies]
rustpress-web = "0.3.1"
tokio = { version = "1", features = ["full"] }
dotenvy = "0.15"
tera = { version = "2.4", features = ["glob_fs"] }
```

A dependência `rustpress-web` disponibiliza as funcionalidades do framework utilizadas pela aplicação, incluindo:

- Criação e configuração da aplicação através de `App`.
- Registo de rotas HTTP.
- Processamento de pedidos e respostas.
- Disponibilização de ficheiros estáticos.
- Inicialização do servidor HTTP.

Para conhecer todas as funcionalidades do framework, consulta a documentação do RustPress Web.

## 2. Estrutura da aplicação

O CLI cria uma estrutura organizada para separar as responsabilidades da aplicação:

```text
meu-projecto/
├── src/
│   ├── config/
│   │   ├── database.rs
│   │   ├── server.rs
│   │   ├── templates.rs
│   │   └── mod.rs
│   ├── controllers/
│   │   ├── home_controller.rs
│   │   └── mod.rs
│   ├── middleware/
│   │   └── mod.rs
│   ├── models/
│   │   └── mod.rs
│   ├── routes/
│   │   ├── web.rs
│   │   └── mod.rs
│   └── main.rs
├── views/
│   ├── components/
│   ├── errors/
│   ├── layouts/
│   ├── pages/
│   └── partials/
├── public/
│   ├── css/
│   ├── images/
│   └── js/
├── storage/
├── tests/
├── .env.example
├── Cargo.toml
└── README.md
```

Esta organização permite manter o encaminhamento, a lógica dos controladores, os modelos, o middleware e a configuração em módulos separados.

## 3. Inicialização da aplicação

O ponto de entrada da aplicação é `src/main.rs`.

O CLI gera uma função `main()` assíncrona que inicializa as configurações, prepara o Tera, cria a aplicação e inicia o servidor.

Exemplo simplificado:

```rust
mod routes;
mod controllers;
mod models;
mod middleware;
mod config;

use rustpress_web::App;
use config::{DatabaseConfig, ServerConfig};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    dotenvy::dotenv().ok();

    config::templates::init()?;

    let server_config = ServerConfig::from_env();
    let address = server_config.address();

    let database_config = DatabaseConfig::from_env();
    let _database_url = database_config.connection_string();

    let mut app = App::new();

    app.static_files("/assets", "public");

    routes::web::register(&mut app)?;

    app.listen(&address).await?;

    Ok(())
}
```

A aplicação segue esta sequência:

1. Carrega as variáveis de ambiente.
2. Inicializa o motor de templates Tera.
3. Obtém as configurações do servidor e da base de dados.
4. Cria uma instância de `App`.
5. Configura a disponibilização de ficheiros estáticos.
6. Regista as rotas.
7. Inicia o servidor HTTP.

## 4. Registo de rotas

O ficheiro `src/routes/web.rs` contém as rotas da aplicação.

O CLI gera uma função `register()` que recebe uma referência mutável à instância de `App` e regista a rota inicial:

```rust
use rustpress_web::{App, Request, Response};

pub fn register(app: &mut App) -> Result<(), rustpress_web::HandlerError> {
    app.get("/", |_request: Request, _response: Response| {
        Ok(crate::controllers::home_controller::index())
    })?;

    Ok(())
}
```

Neste exemplo:

- `App` representa a aplicação RustPress Web.
- `app.get()` regista uma rota HTTP GET.
- `/` representa o caminho da página inicial.
- O controlador `home_controller::index()` é responsável por produzir a resposta.

À medida que a aplicação cresce, podes adicionar novas rotas e encaminhá-las para os respectivos controladores.

Para conhecer os métodos de encaminhamento disponíveis, consulta o capítulo de routing da documentação do RustPress Web.

## 5. Controladores e respostas

Os controladores são responsáveis por executar a lógica associada às rotas e produzir as respostas da aplicação.

O CLI gera inicialmente `src/controllers/home_controller.rs`.

O exemplo seguinte demonstra a utilização do Tera para renderizar uma página:

```rust
use rustpress_web::Response;
use tera::Context;

pub fn index() -> Response {
    let mut context = Context::new();

    context.insert("titulo", "Minha aplicação");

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

O controlador cria um contexto, disponibiliza dados ao template e utiliza o Tera para gerar o HTML.

Quando a renderização é concluída, o conteúdo é devolvido através de `Response::new().html(html)`.

Se ocorrer um erro durante a renderização, o exemplo devolve uma resposta com o estado HTTP 500.

## 6. Templates HTML

O projecto gerado utiliza o Tera para organizar a apresentação das páginas.

Os templates encontram-se na pasta `views/`:

```text
views/
├── components/
├── errors/
├── layouts/
│   └── main.html
├── pages/
│   └── home.html
└── partials/
    ├── flash.html
    ├── footer.html
    ├── header.html
    ├── loading.html
    └── navbar.html
```

O layout principal permite reutilizar elementos comuns entre páginas, enquanto os ficheiros parciais permitem separar componentes da interface.

A página inicial gerada utiliza a herança de templates do Tera:

```html
{% extends "layouts/main.html" %}

{% block content %}
<section>
    <h2>Começa a desenvolver</h2>

    <p>A tua aplicação web está a funcionar!</p>
</section>
{% endblock content %}
```

Podes expandir esta estrutura com novos layouts, páginas, componentes e parciais.

## 7. Ficheiros estáticos

O RustPress CLI configura a disponibilização dos ficheiros estáticos através do método `static_files()`:

```rust
app.static_files("/assets", "public");
```

Esta configuração associa o prefixo `/assets` à pasta `public`.

Assim, os recursos colocados nessa pasta podem ser disponibilizados pelo servidor através do prefixo configurado.

Por exemplo, um ficheiro localizado em:

```text
public/css/style.css
```

pode ser referenciado no HTML através de:

```html
<link rel="stylesheet" href="/assets/css/style.css">
```

A pasta `public` está destinada a recursos como folhas de estilo, ficheiros JavaScript e imagens.

## 8. Executar a aplicação

Depois de criar o projecto, entra na respectiva pasta:

```powershell
cd meu-projecto
```

Instala e compila as dependências através de:

```powershell
cargo check
```

Para iniciar a aplicação:

```powershell
cargo run
```

Por predefinição, o servidor utiliza o endereço:

```text
http://127.0.0.1:3000
```

Se alterares `RUSTPRESS_HOST` ou `RUSTPRESS_PORT` no ficheiro `.env`, a aplicação utilizará os valores configurados.

## 9. Desenvolvimento com o RustPress CLI

Além da integração com o framework, o CLI disponibiliza comandos que facilitam o trabalho durante o desenvolvimento:

- `rustpress dev`: executa a aplicação em modo de desenvolvimento, com reinicializações automáticas.
- `rustpress routes`: apresenta as rotas registadas no projecto.
- `rustpress make`: gera componentes da aplicação.
- `rustpress check`: verifica a estrutura e a configuração do projecto.
- `rustpress build`: prepara a compilação do projecto para distribuição.

Estes comandos complementam as funcionalidades do RustPress Web e ajudam a organizar o fluxo de desenvolvimento.

## 10. Responsabilidades do CLI e do framework

É importante distinguir as responsabilidades dos dois componentes:

| RustPress CLI | RustPress Web |
|---|---|
| Cria a estrutura inicial do projecto. | Disponibiliza a infraestrutura do servidor HTTP. |
| Gera ficheiros e componentes. | Processa pedidos e respostas. |
| Organiza os módulos da aplicação. | Disponibiliza o sistema de routing. |
| Disponibiliza comandos de desenvolvimento. | Fornece funcionalidades para construir aplicações web. |
| Prepara configurações e templates iniciais. | Executa a aplicação web. |

O CLI não substitui o framework. Funciona como uma ferramenta de apoio que automatiza tarefas e prepara uma estrutura inicial para desenvolver aplicações com RustPress Web.

## 11. Documentação do RustPress Web

Para aprofundar a utilização do framework, consulta a documentação específica do RustPress Web.

Nela encontrarás informações sobre:

- Configuração da aplicação.
- Routing e encaminhamento.
- Controladores e respostas.
- Middleware.
- Autenticação e autorização.
- Sessões e protecção CSRF.
- Uploads e ficheiros estáticos.
- WebSockets.
- Templates e renderização HTML.
