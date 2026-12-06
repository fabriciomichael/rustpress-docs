# Instalação

Esta página explica como instalar o **RustPress Web** e preparar um projeto Rust para utilizar o framework.

## Pré-requisitos

Antes de começar, certifica-te de que tens instalado:

- **Rust 1.85.0 ou posterior:** linguagem e toolchain de desenvolvimento. O RustPress Web utiliza a Rust Edition 2024.
- **Cargo:** gestor de pacotes e ferramenta de compilação do Rust. É instalado juntamente com o toolchain do Rust.

Podes verificar as instalações com:

```bash
rustc --version
cargo --version
```

Se ainda não tens Rust instalado, consulta o [site oficial do Rust](https://www.rust-lang.org/tools/install).

## Criar um projeto

Cria um novo projeto Rust com Cargo:

```bash
cargo new minha-app
cd minha-app
```

## Adicionar o RustPress Web

Abre o ficheiro `Cargo.toml` e adiciona a dependência:

```toml
[dependencies]
rustpress-web = "0.3.1"
```

Também podes adicionar a dependência diretamente através do Cargo:

```bash
cargo add rustpress-web
```

## Verificar a instalação

Executa:

```bash
cargo check
```

Se a verificação terminar sem erros, o Cargo conseguiu resolver as dependências e verificar a compilação do projeto.

## Criar uma aplicação

Depois da instalação, podes começar a configurar a aplicação, definir rotas e implementar handlers.

Consulta [Primeiros passos](getting-started.md) para continuar.

## Alternativa: RustPress CLI

Também podes utilizar o **RustPress CLI** para criar automaticamente a estrutura inicial de uma aplicação RustPress Web.

Consulta a documentação do [RustPress CLI](../rustpress-cli/README.md).