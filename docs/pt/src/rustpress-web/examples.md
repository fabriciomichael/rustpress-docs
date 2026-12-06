

# Exemplos práticos

Este capítulo apresenta exemplos práticos para aprender a utilizar o RustPress Web em aplicações reais.

Os exemplos são baseados nos ficheiros disponíveis no repositório oficial e demonstram algumas das principais funcionalidades do framework.

## 1. Preparar o ambiente

Comece por clonar o repositório:

```bash
git clone https://github.com/fabriciomichael/rustpress-web.git
cd rustpress-web
```

Compile o projeto:

```bash
cargo build
```

Para executar os exemplos, utilize `cargo run --example`, seguido do nome do exemplo.

> **Importante:** execute os comandos a partir da raiz do repositório. Alguns exemplos dependem de ficheiros HTML, CSS ou outros recursos existentes no projeto.

## 2. Servidor básico

O exemplo `basic` demonstra como criar um servidor, registar rotas e disponibilizar ficheiros estáticos.

Execute:

```bash
cargo run --example basic
```

O servidor ficará disponível em:

```text
http://127.0.0.1:3000
```

Rotas disponíveis:

| Rota | Descrição |
|---|---|
| `/` | Apresenta uma página HTML carregada de um ficheiro. |
| `/sobre` | Apresenta uma resposta HTML. |
| `/assets/css/style.css` | Disponibiliza o ficheiro CSS. |

O exemplo utiliza:

- `App::new()` para criar a aplicação;
- `static_files()` para disponibilizar ficheiros estáticos;
- `get()` para registar rotas GET;
- `render_file()` para carregar uma página HTML;
- `listen()` para iniciar o servidor.

Os ficheiros necessários incluem:

```text
views/index.html
public/css/style.css
```

O diretório `public` é associado ao prefixo `/assets`, permitindo aceder aos seus ficheiros através desse caminho.

## 3. Tratamento global de erros

O RustPress Web permite definir um tratamento global para erros através de `set_error_handler()`.

Execute:

```bash
cargo run --example error_handler
```

O servidor ficará disponível em:

```text
http://127.0.0.1:3001
```

Aceda à seguinte rota para testar o tratamento de erros:

```text
http://127.0.0.1:3001/erro
```

O exemplo provoca intencionalmente um erro e demonstra como o framework pode:

- Registar os detalhes do erro no terminal;
- Consultar o código de estado HTTP através de `HandlerError::status()`;
- Aceder ao método e caminho do pedido através de `RequestContext`;
- Devolver uma resposta personalizada ao cliente.

A configuração utiliza `App::set_error_handler()` e `HandlerError`.

## 4. Sistema de logging

O RustPress Web disponibiliza um sistema de logging com diferentes níveis de mensagens.

Execute:

```bash
cargo run --example logger
```

O exemplo demonstra os seguintes níveis:

| Nível | Utilização |
|---|---|
| `Level::Debug` | Informações de diagnóstico. |
| `Level::Info` | Informações gerais. |
| `Level::Warn` | Avisos. |
| `Level::Error` | Erros. |

Também demonstra como alterar o nível mínimo de mensagens através de `Logger::set_level()`.

O nível de logging da aplicação pode ser configurado com `App::set_log_level()`.

Este exemplo não inicia um servidor HTTP. Cria uma instância de `App` para demonstrar a configuração do nível de logging da aplicação e utiliza uma instância independente de `Logger` para apresentar mensagens. Depois, termina a execução.

## 5. Middleware e respostas JSON

O exemplo `middleware_logging` demonstra como utilizar middleware avançado para acompanhar os pedidos recebidos pelo servidor.

Execute:

```bash
cargo run --example middleware_logging
```

O servidor ficará disponível em:

```text
http://127.0.0.1:3000
```

Rotas disponíveis:

| Rota | Descrição |
|---|---|
| `/` | Devolve uma página HTML. |
| `/produtos` | Devolve uma resposta JSON com uma lista de produtos. |

O middleware utiliza `MiddlewareResult::Next` para permitir que o processamento continue.

O exemplo também demonstra como construir respostas JSON utilizando `serde_json::json!()` e converter os dados para texto com `.to_string()` antes de os enviar através de `Response::json()`.

## 6. Sessões com armazenamento persistente

O exemplo `file_store` demonstra como utilizar `FileStore` para guardar os dados das sessões num ficheiro JSON.

Execute:

```bash
cargo run --example file_store
```

O servidor ficará disponível em:

```text
http://127.0.0.1:3001
```

Rotas disponíveis:

| Rota | Descrição |
|---|---|
| `/login` | Guarda o nome do utilizador na sessão. |
| `/perfil` | Consulta os dados guardados na sessão. |

O exemplo utiliza:

- `FileStore::new()` para criar o armazenamento;
- `App::use_session_store()` para activar as sessões com armazenamento personalizado;
- `Request::session()` para aceder à sessão;
- `Session::insert()` para guardar dados;
- `Session::get()` para recuperar dados;
- `render_template()` para apresentar páginas HTML com os dados da sessão.

Os dados são armazenados em:

```text
storage/sessions.json
```

Os templates utilizados pelo exemplo encontram-se em:

```text
examples/templates/
├── login.html
└── perfil.html
```

O `FileStore` permite preservar os dados das sessões entre reinícios da aplicação, utilizando armazenamento em ficheiro.

## 7. Comunicação WebSocket

O exemplo `websocket` demonstra como implementar um servidor WebSocket para comunicação bidireccional em tempo real.

Execute:

```bash
cargo run --example websocket
```

O servidor ficará disponível em:

```text
127.0.0.1:3000
```

O endpoint WebSocket é:

```text
ws://127.0.0.1:3000/ws
```

O exemplo implementa um servidor Echo: cada mensagem de texto recebida é enviada novamente ao cliente.

São utilizados:

- `App::ws()` para registar uma rota WebSocket;
- `WebSocket::recv()` para receber mensagens;
- `WebSocket::send()` para enviar mensagens;
- `Message::Text` para mensagens de texto;
- `Message::Close` para tratar o encerramento da ligação.

## 8. Lista dos exemplos disponíveis

Todos os exemplos podem ser executados individualmente:

| Exemplo | Comando |
|---|---|
| Servidor básico | `cargo run --example basic` |
| Tratamento de erros | `cargo run --example error_handler` |
| Logging | `cargo run --example logger` |
| Middleware | `cargo run --example middleware_logging` |
| Sessões persistentes | `cargo run --example file_store` |
| WebSocket | `cargo run --example websocket` |

**Nota:** alguns exemplos utilizam a mesma porta. Termine o servidor anterior antes de executar outro exemplo que utilize essa porta.

## 9. Verificar os exemplos

Para verificar se os exemplos compilam, execute:

```bash
cargo check --examples
```

Para executar os testes do projecto:

```bash
cargo test
```

Recomenda-se verificar os exemplos e os testes antes de integrar funcionalidades do RustPress Web numa aplicação própria.

## Conclusão

Os exemplos apresentados demonstram como utilizar as funcionalidades fundamentais do RustPress Web.

Recomenda-se começar pelo servidor básico e avançar gradualmente para middleware, tratamento de erros, sessões, logging e WebSockets.

Para conhecer todas as funcionalidades, consulte os capítulos anteriores desta documentação e a API pública do RustPress Web.

