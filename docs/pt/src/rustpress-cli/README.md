# Visão geral

O **RustPress CLI** é a interface oficial de linha de comandos do framework [RustPress Web](https://github.com/fabriciomichael/rustpress-web), desenvolvida em Rust para facilitar a criação, configuração, execução, validação e preparação de aplicações web.

A ferramenta disponibiliza comandos para gerar projectos, criar componentes e recursos, executar aplicações em modo de desenvolvimento, diagnosticar o ambiente de trabalho, inspeccionar rotas e preparar distribuições para produção.

O RustPress CLI também integra o motor de templates [Tera](https://keats.github.io/tera/) nos projectos gerados, permitindo utilizar layouts, blocos, herança de templates e componentes HTML reutilizáveis.

## Principais funcionalidades

- **Criação de projectos:** gera aplicações RustPress com uma estrutura inicial organizada.
- **Geração de componentes:** cria controllers, middleware, models, views, layouts, partials e páginas de erro.
- **Geração de recursos:** cria estruturas orientadas para operações CRUD, incluindo controllers, models, rotas e templates HTML.
- **Modo de desenvolvimento:** executa a aplicação e reinicia automaticamente o processo quando detecta alterações relevantes nos ficheiros.
- **Diagnóstico:** verifica a disponibilidade do Rust, do Cargo e de componentes essenciais do projecto.
- **Inspecção de rotas:** apresenta as rotas registadas na aplicação.
- **Validação:** verifica a estrutura, a configuração e a compilação do projecto.
- **Distribuição:** compila a aplicação em modo release e prepara os ficheiros necessários para a sua distribuição.
- **Integração com Tera:** disponibiliza uma configuração centralizada do motor de templates nos projectos gerados.

## Requisitos

Para utilizar o RustPress CLI, é necessário ter:

- [Rust](https://www.rust-lang.org/tools/install) instalado.
- Cargo, incluído na instalação do Rust.
- Um projecto RustPress Web para executar os comandos que operam sobre uma aplicação existente.

A dependência `rustpress-web` é adicionada automaticamente aos projectos criados através do comando `rustpress new`.

## Instalação

O RustPress CLI pode ser instalado através do Cargo:

```bash
cargo install rustpress-cli
```

Para instalar uma versão específica:

```bash
cargo install rustpress-cli --version 0.3.2
```

Depois da instalação, confirma se o comando está disponível:

```bash
rustpress --version
rustpress --help
```

## Primeiros passos

Para criar uma nova aplicação, executa:

```bash
rustpress new minha_app
```

Entra no directório criado:

```bash
cd minha_app
```

Inicia a aplicação em modo de desenvolvimento:

```bash
rustpress dev
```

Por predefinição, a aplicação gerada fica disponível em:

```text
http://127.0.0.1:3000
```

## Comandos disponíveis

| Comando | Descrição |
|---|---|
| `rustpress new <nome>` | Cria um novo projecto RustPress. |
| `rustpress make <componente> <nome>` | Gera componentes ou recursos. |
| `rustpress dev` | Executa a aplicação em modo de desenvolvimento. |
| `rustpress doctor` | Diagnostica o ambiente Rust e o projecto actual. |
| `rustpress routes` | Lista as rotas registadas na aplicação. |
| `rustpress check` | Valida a estrutura, a configuração e a compilação. |
| `rustpress build` | Compila e prepara uma distribuição da aplicação. |
| `rustpress --help` | Apresenta a ajuda da ferramenta. |
| `rustpress --version` | Apresenta a versão instalada. |

## Motor de templates Tera

Os projectos criados com o RustPress CLI utilizam o [Tera](https://keats.github.io/tera/) como motor de templates HTML.

A configuração é centralizada no ficheiro:

```text
src/config/templates.rs
```

Os templates são carregados a partir do directório `views/`, permitindo organizar páginas, layouts e partials.

O Tera disponibiliza funcionalidades como:

- Herança de layouts.
- Blocos de conteúdo.
- Inclusão de partials.
- Filtros.
- Ciclos e condições.
- Macros.

Para mais informações, consulta a [documentação oficial do Tera](https://keats.github.io/tera/).

## Documentação complementar

A documentação do RustPress CLI está organizada em capítulos dedicados às funcionalidades da ferramenta:

- Instalação.
- Primeiros passos.
- Comandos.
- Estrutura dos projectos.
- Configuração.
- Integração com RustPress Web.
- Exemplos práticos.

## Repositórios oficiais

- [RustPress CLI — GitHub](https://github.com/fabriciomichael/rustpress-cli)
- [RustPress Web — GitHub](https://github.com/fabriciomichael/rustpress-web)
- [RustPress CLI — crates.io](https://crates.io/crates/rustpress-cli)
