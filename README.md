# RustPress Documentation

Official documentation for the RustPress ecosystem, covering **RustPress Web** and **RustPress CLI**.

The documentation is maintained in Portuguese and English and is built using [mdBook](https://rust-lang.github.io/mdBook/).

## Documentation

The documentation is available in the following languages:

- [Português](https://fabriciomichael.github.io/rustpress-docs/pt/)
- [English](https://fabriciomichael.github.io/rustpress-docs/en/)

Visit the [RustPress Documentation homepage](https://fabriciomichael.github.io/rustpress-docs/) to choose a language and explore the available projects.

## Projects Covered

### RustPress Web

Documentation for the Rust web framework, including installation, application setup, routing, middleware, authentication, templates, and other framework features.

### RustPress CLI

Documentation for the command-line tool used to create and manage RustPress projects.

## Building the Documentation Locally

### Requirements

- [Git](https://git-scm.com/)
- [Rust](https://www.rust-lang.org/) and Cargo
- [mdBook](https://rust-lang.github.io/mdBook/)

Install mdBook using Cargo:

```bash
cargo install mdbook
```

### Clone the Repository

```bash
git clone https://github.com/fabriciomichael/rustpress-docs.git
cd rustpress-docs
```

### Build

Build the Portuguese documentation:

```bash
mdbook build docs/pt
```

Build the English documentation:

```bash
mdbook build docs/en
```

### Run Locally

Serve the Portuguese documentation:

```bash
mdbook serve docs/pt
```

Serve the English documentation:

```bash
mdbook serve docs/en
```

By default, mdBook makes the documentation available at `http://localhost:3000`.

## Project Structure

```text
rustpress-docs/
├── .github/
│   └── workflows/
│       └── deploy.yml
├── assets/
├── docs/
│   ├── pt/
│   │   ├── src/
│   │   └── book.toml
│   └── en/
│       ├── src/
│       └── book.toml
├── index.html
├── LICENSE
└── README.md
```

## Deployment

The documentation is automatically built and deployed to GitHub Pages through GitHub Actions whenever changes are pushed to the `main` branch.

## Contributing

Contributions are welcome! If you want to improve the documentation, correct errors, or suggest changes, please read our [Contributing Guide](docs/en/src/contributing.md).

## License

This project is licensed under the [MIT License](LICENSE).

---

# Documentação RustPress

Documentação oficial do ecossistema RustPress, abrangendo o **RustPress Web** e o **RustPress CLI**.

A documentação é mantida em português e inglês e utiliza o [mdBook](https://rust-lang.github.io/mdBook/) para a geração dos livros digitais.

## Documentação

A documentação está disponível nos seguintes idiomas:

- [Português](https://fabriciomichael.github.io/rustpress-docs/pt/)
- [English](https://fabriciomichael.github.io/rustpress-docs/en/)

Visita a [página inicial da documentação RustPress](https://fabriciomichael.github.io/rustpress-docs/) para escolher um idioma e explorar os projectos disponíveis.

## Projectos documentados

### RustPress Web

Documentação do framework web para Rust, incluindo instalação, configuração de aplicações, encaminhamento, middleware, autenticação, templates e outras funcionalidades.

### RustPress CLI

Documentação da ferramenta de linha de comandos utilizada para criar e gerir projectos RustPress.

## Compilar a documentação localmente

### Requisitos

- [Git](https://git-scm.com/)
- [Rust](https://www.rust-lang.org/) e Cargo
- [mdBook](https://rust-lang.github.io/mdBook/)

Instala o mdBook através do Cargo:

```bash
cargo install mdbook
```

### Clonar o repositório

```bash
git clone https://github.com/fabriciomichael/rustpress-docs.git
cd rustpress-docs
```

### Compilar

Compilar a documentação em português:

```bash
mdbook build docs/pt
```

Compilar a documentação em inglês:

```bash
mdbook build docs/en
```

### Executar localmente

Disponibilizar a documentação em português:

```bash
mdbook serve docs/pt
```

Disponibilizar a documentação em inglês:

```bash
mdbook serve docs/en
```

Por predefinição, o mdBook disponibiliza a documentação em `http://localhost:3000`.

## Estrutura do projecto

```text
rustpress-docs/
├── .github/
│   └── workflows/
│       └── deploy.yml
├── assets/
├── docs/
│   ├── pt/
│   │   ├── src/
│   │   └── book.toml
│   └── en/
│       ├── src/
│       └── book.toml
├── index.html
├── LICENSE
└── README.md
```

## Publicação

A documentação é compilada e publicada automaticamente no GitHub Pages através do GitHub Actions sempre que são enviadas alterações para a branch `main`.

## Contribuir

As contribuições são bem-vindas! Para melhorar a documentação, corrigir erros ou sugerir alterações, consulta o nosso [Guia de Contribuição](docs/pt/src/contributing.md).

## Licença

Este projecto está disponibilizado sob a [Licença MIT](LICENSE).