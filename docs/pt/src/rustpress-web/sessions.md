# Sessões

O RustPress Web disponibiliza um sistema integrado de gestão de sessões HTTP.

As sessões permitem manter dados associados a um utilizador entre diferentes pedidos HTTP, tornando possível implementar funcionalidades como autenticação, preferências e estado temporário da aplicação.

O sistema disponibiliza:

- Gestão automática do ciclo de vida das sessões.
- Identificadores de sessão aleatórios.
- Armazenamento em memória.
- Armazenamento persistente em ficheiro.
- Regeneração e destruição de sessões.
- Configuração dos cookies de sessão.
- Suporte para armazenamento personalizado através de `SessionStore`.

## 1. Ativar sessões

Para utilizar sessões, é necessário ativar a funcionalidade na aplicação através de `App::use_sessions()`.

```rust
use rustpress_web::{
    App,
    session::SessionConfig,
};

let mut app = App::new();

app.use_sessions(SessionConfig::default())?;
```

Por padrão, o RustPress Web utiliza armazenamento em memória.

O sistema gere automaticamente a criação, leitura e persistência dos dados das sessões durante o processamento dos pedidos.

## 2. Aceder aos dados da sessão

O objeto `Request` disponibiliza o método `session()`, que permite obter a sessão associada ao pedido.

O método devolve `Option<Arc<Mutex<Session>>>`:

- `Some(session)`: existe uma sessão disponível.
- `None`: a gestão de sessões não está ativada.

### Guardar dados

Para inserir dados, utiliza `Session::insert()`:

```rust
app.post("/login", |req, res| {
    if let Some(session) = req.session() {
        let mut session = session
            .lock()
            .map_err(|_| {
                rustpress_web::HandlerError::new(
                    "Não foi possível aceder à sessão."
                )
            })?;

        session.insert("user_id", 42_u64)?;
        session.insert("username", "admin")?;
    }

    Ok(res.send("Autenticação concluída."))
})?;
```

Os valores são serializados através de `serde`, pelo que podem ser utilizados tipos compatíveis com `serde::Serialize`.

### Ler dados

Para recuperar um valor, utiliza `Session::get()`:

```rust
app.get("/profile", |req, res| {
    let Some(session) = req.session() else {
        return Ok(res.status(401).send("Sessão indisponível."));
    };

    let session = session
        .lock()
        .map_err(|_| {
            rustpress_web::HandlerError::new(
                "Não foi possível aceder à sessão."
            )
        })?;

    let username = session
        .get::<String>("username")
        .unwrap_or_else(|| "Visitante".to_string());

    Ok(res.send(format!("Bem-vindo, {username}!")))
})?;
```

O método `get<T>()` tenta converter o valor armazenado para o tipo solicitado.

Se a chave não existir ou a conversão falhar, devolve `None`.

### Verificar e remover dados

A sessão também disponibiliza métodos para verificar a existência de uma chave e remover valores:

```rust
session.contains("user_id");

session.remove("user_id");
```

Para remover todos os dados armazenados:

```rust
session.clear();
```

Estas operações atualizam o estado interno da sessão quando necessário.

## 3. Destruir uma sessão

Para terminar uma sessão e remover os respetivos dados, utiliza `Session::destroy()`:

```rust
app.post("/logout", |req, res| {
    if let Some(session) = req.session() {
        let mut session = session
            .lock()
            .map_err(|_| {
                rustpress_web::HandlerError::new(
                    "Não foi possível aceder à sessão."
                )
            })?;

        session.destroy();
    }

    Ok(res.send("Sessão terminada."))
})?;
```

A destruição é processada pelo sistema de gestão de sessões durante o ciclo de vida do pedido.

O identificador destruído é revogado, impedindo que continue a ser utilizado para guardar dados.

## 4. Regenerar o identificador da sessão

Depois de uma autenticação bem-sucedida, é recomendável regenerar o identificador da sessão.

O método `Request::regenerate_session()` permite executar esta operação:

```rust
app.post("/login", |req, res| {
    // Validar as credenciais do utilizador.

    if !req.regenerate_session()? {
        return Ok(
            res.status(500).send("Gestão de sessões indisponível.")
        );
    }

    if let Some(session) = req.session() {
        let mut session = session
            .lock()
            .map_err(|_| {
                rustpress_web::HandlerError::new(
                    "Não foi possível aceder à sessão."
                )
            })?;

        session.insert("user_id", 42_u64)?;
        session.insert("role", "admin")?;
    }

    Ok(res.send("Autenticação concluída."))
})?;
```

A regeneração:

- Cria um novo identificador aleatório.
- Preserva os dados existentes.
- Revoga o identificador anterior.
- Marca a nova sessão para persistência.

O método devolve `false` quando a gestão de sessões não está ativada ou não existe uma sessão disponível.

## 5. Configurar cookies de sessão

O `SessionConfig` permite personalizar o cookie utilizado para identificar as sessões.

As principais propriedades são:

| Propriedade | Descrição |
|---|---|
| `cookie_name` | Nome do cookie. |
| `path` | Caminho em que o cookie é válido. |
| `domain` | Domínio associado ao cookie. |
| `max_age` | Tempo de vida do cookie, em segundos. |
| `http_only` | Impede o acesso ao cookie através de JavaScript. |
| `secure` | Exige uma ligação HTTPS para enviar o cookie. |
| `same_site` | Define a política de envio entre sites. |

### Configuração personalizada

```rust
use rustpress_web::{
    App,
    session::{SameSite, SessionConfig},
};

let mut app = App::new();

let config = SessionConfig {
    cookie_name: "my_app_session".to_string(),
    path: "/".to_string(),
    domain: None,
    max_age: 7200,
    http_only: true,
    secure: true,
    same_site: SameSite::Lax,
};

app.use_sessions(config)?;
```

O exemplo configura um cookie com duração de duas horas e com os atributos `HttpOnly` e `Secure`.

O atributo `Secure` deve ser utilizado em ambientes com HTTPS.

### Política SameSite

O enum `SameSite` disponibiliza três opções:

| Valor | Comportamento |
|---|---|
| `SameSite::Strict` | Restringe o envio do cookie a pedidos do mesmo site. |
| `SameSite::Lax` | Permite determinados tipos de navegação entre sites. |
| `SameSite::None` | Permite o envio entre sites e exige `Secure`. |

A configuração é validada antes de ser aplicada à aplicação.

## 6. Armazenamento de sessões

O RustPress Web disponibiliza diferentes opções para armazenar os dados das sessões.

### MemoryStore

`MemoryStore` mantém os dados das sessões na memória do processo.

É a opção utilizada por padrão através de `App::use_sessions()`.

Também pode ser configurada explicitamente:

```rust
use rustpress_web::session::{
    MemoryStore,
    SessionConfig,
};

let mut app = App::new();

let store = MemoryStore::new();

app.use_session_store(
    SessionConfig::default(),
    store,
)?;
```

Este armazenamento é adequado para desenvolvimento e aplicações em que a persistência após reiniciar o processo não é necessária.

### FileStore

`FileStore` permite guardar os dados das sessões num ficheiro JSON.

```rust
use rustpress_web::session::{
    FileStore,
    SessionConfig,
};

let mut app = App::new();

let store = FileStore::new("storage/sessions.json")?;

app.use_session_store(
    SessionConfig::default(),
    store,
)?;
```

O armazenamento em ficheiro permite manter os dados das sessões entre reinícios da aplicação.

O `FileStore` também implementa mecanismos de proteção e recuperação durante a persistência dos dados.

### SessionStore

O trait `SessionStore` define a interface utilizada pelo sistema para guardar e recuperar sessões.

Disponibiliza operações para:

- `get`: recuperar os dados de uma sessão.
- `set`: guardar ou atualizar os dados.
- `set_with_ttl`: guardar dados com um tempo de vida limitado.
- `remove`: remover uma sessão.
- `revoke`: revogar um identificador.
- `revoke_with_ttl`: revogar um identificador com duração configurável.

É possível implementar este trait para integrar outros sistemas de armazenamento, como bases de dados ou serviços externos.

## 7. Tempo de vida das sessões

O `SessionConfig::max_age` define a duração do cookie de sessão em segundos.

Para armazenamento personalizado, o `SessionManager::with_ttl()` também permite configurar o tempo de vida dos dados armazenados:

```rust
use std::time::Duration;

use rustpress_web::session::{
    MemoryStore,
    SessionManager,
};

let manager = SessionManager::with_ttl(
    MemoryStore::new(),
    Duration::from_secs(7200),
);
```

O tempo de vida do armazenamento e a duração do cookie são configurações distintas. Quando necessário, devem ser ajustadas para corresponder à política de expiração da aplicação.

## 8. Boas práticas de segurança

Ao trabalhar com sessões, considera as seguintes recomendações:

- Utiliza HTTPS em produção.
- Mantém `http_only` ativado para impedir o acesso ao cookie através de JavaScript.
- Configura `secure` quando a aplicação utiliza HTTPS.
- Escolhe uma política `SameSite` adequada.
- Regenera o identificador após uma autenticação bem-sucedida.
- Destrói a sessão quando o utilizador termina a sessão.
- Evita guardar palavras-passe ou outros dados sensíveis diretamente na sessão.
- Define tempos de vida adequados para os cookies e para o armazenamento.
- Protege os pedidos que alteram dados contra ataques CSRF.

## 9. Exemplo completo de configuração de sessões

O exemplo seguinte reúne a configuração de sessões, autenticação, acesso ao perfil, encerramento da sessão e consulta de informações dos pedidos.

Também demonstra vários métodos disponibilizados por `Request`, incluindo `method()`, `path()`, `param()`, `query()`, `header()`, `cookie()` e `text()`.

```rust
use rustpress_web::{
    App,
    HandlerError,
    session::SessionConfig,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let mut app = App::new();

    // Ativar a gestão de sessões.
    app.use_sessions(SessionConfig::default())?;

    // Rota inicial.
    app.get("/", |req, res| {
        Ok(res.send(format!(
            "Método: {}, Caminho: {}",
            req.method(),
            req.path()
        )))
    })?;

    // Rota de autenticação.
    app.post("/login", |req, res| {
        // Ler os dados do formulário enviado.
        let form = req.form();

        let username = form
            .iter()
            .find(|(key, _)| key == "username")
            .map(|(_, value)| value.as_str())
            .unwrap_or("guest");

        // Validar as credenciais aqui.

        if !req.regenerate_session()
            .map_err(HandlerError::from_error)?
        {
            return Ok(
                res.status(500).send("Gestão de sessões indisponível.")
            );
        }

        if let Some(session) = req.session() {
            let mut session = session
                .lock()
                .map_err(|_| {
                    HandlerError::new("Não foi possível aceder à sessão.")
                })?;

            session
                .insert("username", username)
                .map_err(HandlerError::from_error)?;

            session
                .insert("user_id", 42_u64)
                .map_err(HandlerError::from_error)?;
        }

        Ok(res.send("Autenticação concluída."))
    })?;

    // Rota de perfil.
    app.get("/profile", |req, res| {
        let Some(session) = req.session() else {
            return Ok(res.status(401).send("Sessão indisponível."));
        };

        let session = session
            .lock()
            .map_err(|_| {
                HandlerError::new("Não foi possível aceder à sessão.")
            })?;

        let username = session
            .get::<String>("username")
            .unwrap_or_else(|| "Visitante".to_string());

        Ok(res.send(format!("Bem-vindo, {username}!")))
    })?;

    // Rota de encerramento da sessão.
    app.post("/logout", |req, res| {
        if let Some(session) = req.session() {
            let mut session = session
                .lock()
                .map_err(|_| {
                    HandlerError::new("Não foi possível aceder à sessão.")
                })?;

            session.destroy();
        }

        Ok(res.send("Sessão terminada."))
    })?;

    // Consultar informações do pedido.
    app.get("/request-info/:id", |req, res| {
        let method = req.method().to_string();
        let path = req.path();

        let id = req.param("id").unwrap_or("desconhecido");
        let page = req.query("page").unwrap_or("não especificada");

        let user_agent = req
            .header("user-agent")
            .and_then(|value| value.to_str().ok())
            .unwrap_or("desconhecido");

        let theme = req
            .cookie("theme")
            .map_err(HandlerError::from_error)?
            .unwrap_or_else(|| "default".to_string());

        Ok(res.send(format!(
            "Método: {method}\n\
             Caminho: {path}\n\
             ID da rota: {id}\n\
             Página da query: {page}\n\
             User-Agent: {user_agent}\n\
             Cookie de tema: {theme}"
        )))
    })?;

    // Ler o corpo de um pedido em texto simples.
    app.post("/echo", |req, res| {
        let body = req
            .text()
            .map_err(HandlerError::from_error)?;

        Ok(res.send(format!("Recebido: {body}")))
    })?;

    // Iniciar o servidor.
    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

### Métodos de Request demonstrados

A rota `/request-info/:id` demonstra como aceder às informações de um pedido:

| Método | Finalidade |
|---|---|
| `req.method()` | Obtém o método HTTP, como `GET` ou `POST`. |
| `req.path()` | Obtém o caminho do pedido sem a query string. |
| `req.param("id")` | Obtém um parâmetro da rota. |
| `req.query("page")` | Obtém um parâmetro da query string. |
| `req.header("user-agent")` | Obtém um cabeçalho HTTP. |
| `req.cookie("theme")` | Obtém um cookie pelo nome. |
| `req.form()` | Lê os campos de um formulário enviado. |
| `req.text()` | Lê o corpo do pedido como texto UTF-8. |

Por exemplo, um pedido a `/request-info/42?page=2` disponibiliza o parâmetro de rota `id` com o valor `42` e o parâmetro de query `page` com o valor `2`.

A rota `/echo` demonstra a leitura do corpo de um pedido em texto simples. Para conteúdos JSON, podes utilizar `req.json::<T>()` com um tipo que implemente `serde::de::DeserializeOwned`.

O exemplo destina-se a demonstrar a API. A validação das credenciais, a proteção CSRF e as configurações de cookies específicas para produção devem ser implementadas de acordo com os requisitos de segurança da aplicação.

## Conclusão

O sistema de sessões do RustPress Web oferece uma API simples para gerir dados associados aos utilizadores.

Com `Session`, `SessionConfig`, `MemoryStore`, `FileStore` e `SessionStore`, é possível implementar desde mecanismos básicos de autenticação até soluções com armazenamento personalizado e persistente.