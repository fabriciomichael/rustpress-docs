# App e Routing

O RustPress Web disponibiliza um sistema de encaminhamento HTTP que permite registar rotas, associar handlers e organizar endpoints através de grupos.

O ponto de entrada da configuração é a estrutura `App`.

## Criar uma aplicação

Para começar, importa `App`, `Request` e `Response`:

```rust
use rustpress_web::{App, Request, Response};

let mut app = App::new();
```

`App::new()` cria uma nova aplicação, pronta para receber rotas e middlewares.

## Registar rotas

Uma rota associa um método HTTP e um caminho a uma função handler.

O RustPress Web suporta cinco métodos HTTP:

| Método | Utilização |
|---|---|
| GET | Consultar recursos. |
| POST | Criar ou submeter recursos. |
| PUT | Substituir um recurso. |
| PATCH | Atualizar parcialmente um recurso. |
| DELETE | Remover um recurso. |

### Rota GET

```rust
app.get("/", |_req: Request, res: Response| {
    Ok(res.html("<h1>Página inicial</h1>"))
})?;
```

### Rota POST

```rust
app.post("/utilizadores", |_req: Request, res: Response| {
    Ok(res.json(r#"{"mensagem":"Utilizador criado"}"#))
})?;
```

### Rota PUT

```rust
app.put("/utilizadores/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("desconhecido");

    Ok(Response::new().send(format!("Utilizador {id} atualizado")))
})?;
```

### Rota PATCH

```rust
app.patch("/utilizadores/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("desconhecido");

    Ok(Response::new().send(format!(
        "Utilizador {id} parcialmente atualizado"
    )))
})?;
```

### Rota DELETE

```rust
app.delete("/utilizadores/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("desconhecido");

    Ok(Response::new().send(format!("Utilizador {id} removido")))
})?;
```

Todos os métodos de registo de rotas aceitam handlers que devolvem:

```rust
Result<Response, HandlerError>
```

Isto permite devolver uma resposta normal através de `Ok()` ou encaminhar um erro através de `Err()`.

Por exemplo:

```rust
use rustpress_web::HandlerError;

app.get("/privado", |_req, _res| {
    Err(HandlerError::with_status(
        403,
        "Não tens autorização para aceder a este recurso.",
    ))
})?;
```

Os erros devolvidos pelos handlers são encaminhados para o mecanismo de tratamento de erros da aplicação.

## Parâmetros dinâmicos

As rotas podem conter segmentos dinâmicos identificados pelo prefixo `:`.

Por exemplo:

```rust
app.get("/utilizadores/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("desconhecido");

    Ok(Response::new().send(format!("ID do utilizador: {id}")))
})?;
```

Quando um pedido chega a `/utilizadores/42`, o parâmetro `id` contém o valor `42`.

Para consultar o parâmetro, utiliza:

```rust
req.param("id")
```

O método devolve `Option<&str>`:

- `Some(value)` quando o parâmetro existe;
- `None` quando não existe.

### Vários parâmetros

Também é possível utilizar vários parâmetros na mesma rota:

```rust
app.get(
    "/utilizadores/:user_id/publicacoes/:post_id",
    |req: Request, _res: Response| {
        let user_id = req.param("user_id").unwrap_or("");
        let post_id = req.param("post_id").unwrap_or("");

        Ok(Response::new().send(format!(
            "Utilizador: {user_id}, Publicação: {post_id}"
        )))
    },
)?;
```

Os nomes dos parâmetros devem ser únicos dentro da mesma rota.

## Parâmetros da query string

Para obter valores enviados na query string, utiliza `Request::query()`.

```rust
app.get("/produtos", |req: Request, _res: Response| {
    let pagina = req.query("pagina").unwrap_or("1");
    let limite = req.query("limite").unwrap_or("10");

    Ok(Response::new().send(format!(
        "Página: {pagina}, Limite: {limite}"
    )))
})?;
```

Exemplo de pedido:

```text
GET /produtos?pagina=2&limite=20
```

Resultado:

```text
Página: 2, Limite: 20
```

`query()` devolve `Option<&str>`:

- `Some(value)` quando encontra o parâmetro;
- `None` quando o parâmetro não existe ou não está presente na query string.

**Nota:** o método procura o nome exato do parâmetro e devolve o primeiro valor correspondente. Os valores são devolvidos sem descodificação automática de percent-encoding.

## Prioridade das rotas

Quando existem várias rotas compatíveis com um caminho, o router dá prioridade aos segmentos estáticos em relação aos segmentos dinâmicos.

Por exemplo:

```rust
app.get("/produtos/:id", |_req, _res| {
    Ok(Response::new().send("Produto dinâmico"))
})?;

app.get("/produtos/novo", |_req, _res| {
    Ok(Response::new().send("Novo produto"))
})?;
```

Um pedido para `/produtos/novo` corresponde à rota estática, mesmo que a rota dinâmica também possa corresponder.

Esta prioridade permite definir endpoints específicos sem que sejam interpretados como valores de parâmetros dinâmicos.

## Grupos de rotas

O método `App::group()` permite organizar rotas relacionadas sob um prefixo comum.

É especialmente útil para APIs e áreas da aplicação, como utilizadores, produtos e administração.

```rust
app.group("/utilizadores", |users| {
    users.get("/", |_req, _res| {
        Ok(Response::new().json(
            r#"{"mensagem":"Lista de utilizadores"}"#
        ))
    })?;

    users.get("/:id", |req, _res| {
        let id = req.param("id").unwrap_or("desconhecido");

        Ok(Response::new().json(
            format!(r#"{{"utilizador":"{}"}}"#, id)
        ))
    })?;

    users.post("/", |_req, _res| {
        Ok(Response::new().json(
            r#"{"mensagem":"Utilizador criado"}"#
        ))
    })?;

    Ok(())
})?;
```

As rotas registadas ficam disponíveis em:

| Método | Caminho final |
|---|---|
| GET | `/utilizadores/` |
| GET | `/utilizadores/:id` |
| POST | `/utilizadores/` |

O prefixo do grupo é combinado automaticamente com os caminhos das rotas.

### Métodos HTTP nos grupos

Um `RouteGroup` suporta GET, POST, PUT, PATCH e DELETE.

```rust
app.group("/api/produtos", |products| {
    products.get("/", |_req, _res| {
        Ok(Response::new()
            .status(200)
            .json(r#"{"metodo":"GET"}"#))
    })?;

    products.post("/", |_req, _res| {
        Ok(Response::new()
            .status(201)
            .json(r#"{"metodo":"POST"}"#))
    })?;

    products.put("/:id", |_req, _res| {
        Ok(Response::new()
            .status(200)
            .json(r#"{"metodo":"PUT"}"#))
    })?;

    products.patch("/:id", |_req, _res| {
        Ok(Response::new()
            .status(200)
            .json(r#"{"metodo":"PATCH"}"#))
    })?;

    products.delete("/:id", |_req, _res| {
        Ok(Response::new()
            .status(200)
            .json(r#"{"metodo":"DELETE"}"#))
    })?;

    Ok(())
})?;
```

### Grupos aninhados

É possível criar grupos dentro de outros grupos.

```rust
app.group("/admin", |admin| {
    admin.group("/utilizadores", |users| {
        users.get("/", |_req, _res| {
            Ok(Response::new()
                .status(200)
                .json(r#"{"area":"admin/utilizadores"}"#))
        })?;

        users.get("/:id", |req, _res| {
            let id = req.param("id").unwrap_or("desconhecido");

            Ok(Response::new().send(format!("Utilizador: {id}")))
        })?;

        Ok(())
    })?;

    Ok(())
})?;
```

Neste exemplo, os caminhos finais são:

- `/admin/utilizadores/`
- `/admin/utilizadores/:id`

Os prefixos dos grupos são combinados automaticamente.

## Middleware nos grupos

Os grupos também permitem associar middlewares a todas as suas rotas.

```rust
app.group("/admin", |admin| {
    admin.use_middleware(|req| {
        if req.header("x-admin-token")
            .and_then(|value| value.to_str().ok())
            == Some("token-de-exemplo")
        {
            None
        } else {
            Some(
                Response::new()
                    .status(401)
                    .send("Acesso não autorizado")
            )
        }
    });

    admin.get("/painel", |_req, res| {
        Ok(res.html("<h1>Painel administrativo</h1>"))
    })?;

    Ok(())
})?;
```

O middleware simples devolve:

- `None`: permite continuar o processamento;
- `Some(Response)`: interrompe o processamento e devolve a resposta.

Para controlo adicional, utiliza `use_middleware_advanced()`, que permite devolver:

- `MiddlewareResult::Next`: continua o processamento;
- `MiddlewareResult::Respond(response)`: interrompe o processamento e devolve uma resposta;
- `MiddlewareResult::Error(error)`: encaminha um erro para o mecanismo global de tratamento de erros.

**Nota:** o token fixo do exemplo serve apenas para demonstrar o funcionamento do middleware. Numa aplicação real, utiliza mecanismos de autenticação e autorização adequados.

### Ordem de execução

Os middlewares são executados pela seguinte ordem:

1. Middlewares globais da aplicação.
2. Middlewares do grupo exterior.
3. Middlewares dos grupos interiores.
4. Handler da rota.

Os middlewares de um grupo são aplicados a todas as rotas desse grupo, independentemente de terem sido declarados antes ou depois das rotas na configuração do grupo.

## Validação dos caminhos

O RustPress valida os caminhos das rotas antes do registo.

As seguintes situações são rejeitadas:

- Caminhos vazios.
- Segmentos vazios causados por `//`.
- Parâmetros dinâmicos sem nome.
- Nomes de parâmetros repetidos na mesma rota.

Exemplo de caminho válido:

```rust
"/utilizadores/:id/publicacoes/:post_id"
```

Exemplos inválidos:

```text
""
"/utilizadores//publicacoes"
"/utilizadores/:"
"/utilizadores/:id/:id"
```

Os métodos de registo devolvem `Result<(), String>`, permitindo tratar erros com `?` ou através de `match`.

O registo de um grupo também valida os seus caminhos antes de adicionar as rotas à aplicação. Se a configuração ou a validação falhar, as rotas desse grupo não são adicionadas.

## Tratamento de rotas não encontradas

Quando o caminho solicitado não corresponde a nenhuma rota registada, o RustPress Web devolve uma resposta HTTP `404 Not Found`.

Quando o caminho existe, mas não existe uma rota para o método HTTP solicitado, devolve `405 Method Not Allowed`.

O router também permite utilizar uma rota GET para responder a pedidos HEAD quando não existe uma rota HEAD explícita. Se existir uma rota HEAD específica, esta tem prioridade. Em ambos os casos, o corpo da resposta HEAD é removido.

As respostas de erro utilizam o mecanismo de tratamento de erros do framework, podendo recorrer às páginas HTML de erro disponíveis na aplicação.

## Iniciar o servidor

Depois de registar as rotas, inicia a aplicação com `listen()`:

```rust
use rustpress_web::{App, Request, Response};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    let mut app = App::new();

    app.get("/", |_req: Request, res: Response| {
        Ok(res.html("<h1>RustPress Web</h1>"))
    })?;

    app.get("/sobre", |_req: Request, res: Response| {
        Ok(res.html("<h1>Sobre</h1>"))
    })?;

    println!("Servidor disponível em http://127.0.0.1:3000");

    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

Também podes utilizar `serve_listener()` quando já tens um `tokio::net::TcpListener` configurado.

```rust
let listener = tokio::net::TcpListener::bind("127.0.0.1:3000").await?;

app.serve_listener(listener).await?;
```

Esta alternativa permite configurar o listener antes de entregar o controlo do servidor ao RustPress Web.

## Boas práticas

- Agrupa rotas relacionadas através de `App::group()`.
- Utiliza nomes claros e únicos para os parâmetros dinâmicos.
- Escolhe o método HTTP adequado para cada operação.
- Mantém a lógica de negócio organizada nos handlers ou nos módulos correspondentes.
- Utiliza middlewares para tarefas transversais, como autenticação, autorização e validação de pedidos.
- Evita colocar lógica de negócio complexa diretamente nos handlers.
- Devolve códigos de estado HTTP adequados ao resultado de cada operação.
- Utiliza `HandlerError` para encaminhar erros para o mecanismo centralizado de tratamento de erros.
- Não coloques tokens, palavras-passe ou outros segredos diretamente no código-fonte.