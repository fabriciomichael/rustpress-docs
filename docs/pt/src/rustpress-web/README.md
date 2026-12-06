# RustPress Web

O **RustPress Web** é um framework web assíncrono para Rust, desenvolvido sobre **Hyper 1** e **Tokio**.

O seu objetivo é simplificar a criação de aplicações web, oferecendo uma API organizada para gerir pedidos HTTP, respostas, rotas, middleware e funcionalidades comuns de aplicações modernas.

## Principais funcionalidades

- **Routing:** definição de rotas HTTP, parâmetros dinâmicos, query strings e grupos de rotas.
- **Handlers e Responses:** tratamento de pedidos HTTP e criação de respostas.
- **Middleware:** execução de lógica durante o processamento dos pedidos, permitindo continuar o fluxo, devolver respostas ou encaminhar erros.
- **Templates:** renderização de páginas HTML através do motor interno de templates, com suporte para layouts e partials. Também é possível integrar o **Tera** para funcionalidades de templates mais avançadas.
- **Autenticação e autorização:** autenticação de utilizadores e controlo de acesso baseado em funções e permissões.
- **Sessões:** criação, leitura, atualização e destruição de sessões, com armazenamento em memória ou através de backends personalizados.
- **CSRF Protection:** proteção contra ataques Cross-Site Request Forgery.
- **Uploads:** receção e processamento de ficheiros enviados através de formulários multipart.
- **WebSockets:** comunicação bidirecional em tempo real.
- **Ficheiros estáticos:** disponibilização de recursos como CSS, JavaScript, imagens e outros ficheiros.
- **Tratamento de erros:** gestão centralizada de erros e respostas HTTP.

## Tecnologias principais

| Tecnologia | Utilização |
|---|---|
| Rust | Linguagem de programação |
| Hyper 1 | Implementação HTTP |
| Tokio | Runtime assíncrono |

## Instalação

Para utilizar o RustPress Web num projeto Rust, adiciona a dependência ao ficheiro `Cargo.toml`:

```toml
[dependencies]
rustpress-web = "0.3.1"
```

Consulta a página de [instalação](installation.md) para obter mais informações.