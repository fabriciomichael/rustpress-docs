# Instalação

O RustPress CLI pode ser instalado através do Cargo, o gestor de pacotes e ferramenta de compilação do ecossistema Rust.

## 1. Pré-requisitos

Antes de instalar o RustPress CLI, é necessário ter:

- **Rust:** linguagem de programação e toolchain instalados.
- **Cargo:** gestor de pacotes do Rust, normalmente instalado juntamente com o Rust.

Se ainda não tiveres o Rust instalado, segue as instruções disponíveis em [rustup.rs](https://rustup.rs/).

Para confirmar se as ferramentas estão disponíveis, executa:

```bash
rustc --version
cargo --version
```

## 2. Instalação através do Cargo

A forma recomendada de instalar o RustPress CLI é através do comando:

```bash
cargo install rustpress-cli
```

Para instalar uma versão específica, utiliza a opção `--version`:

```bash
cargo install rustpress-cli --version 0.3.2
```

O Cargo irá descarregar o código-fonte, compilar o projeto e instalar o executável `rustpress`.

## 3. Verificar a instalação

Depois da instalação, confirma se o executável está disponível:

```bash
rustpress --version
```

Para consultar os comandos e as opções disponíveis:

```bash
rustpress --help
```

Se o terminal não reconhecer o comando `rustpress`, verifica se o diretório de executáveis do Cargo está incluído na variável de ambiente `PATH`.

No Windows, o diretório habitual é:

```text
%USERPROFILE%\.cargo\bin
```

## 4. Actualizar o RustPress CLI

Para instalar a versão mais recente publicada no crates.io, executa novamente:

```bash
cargo install rustpress-cli
```

Se já existir uma instalação anterior, o Cargo irá substituí-la pela versão seleccionada.

## 5. Próximo passo

Com o RustPress CLI instalado, podes criar a tua primeira aplicação:

```bash
rustpress new my_app
cd my_app
rustpress dev
```

Por predefinição, o servidor de desenvolvimento fica disponível em:

```text
http://127.0.0.1:3000
```

Consulta o capítulo [Primeiros passos](getting-started.md) para conhecer o processo de criação e execução de uma aplicação RustPress.
