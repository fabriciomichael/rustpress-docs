# Installation

This page explains how to install **RustPress Web** and prepare a Rust project to use the framework.

## Prerequisites

Before getting started, make sure you have installed:

- **Rust 1.85.0 or later:** the programming language and development toolchain. RustPress Web uses Rust Edition 2024.
- **Cargo:** Rust's package manager and build tool. It is installed together with the Rust toolchain.

You can verify your installations with:

```bash
rustc --version
cargo --version
```

If Rust is not installed yet, visit the [official Rust website](https://www.rust-lang.org/tools/install).

## Create a Project

Create a new Rust project using Cargo:

```bash
cargo new my-app
cd my-app
```

## Add RustPress Web

Open the `Cargo.toml` file and add the dependency:

```toml
[dependencies]
rustpress-web = "0.3.1"
```

You can also add the dependency directly using Cargo:

```bash
cargo add rustpress-web
```

## Verify the Installation

Run:

```bash
cargo check
```

If the check completes without errors, Cargo has successfully resolved the dependencies and checked the project's compilation.

## Create an Application

After installation, you can start configuring your application, defining routes, and implementing handlers.

See [Getting Started](getting-started.md) to continue.

## Alternative: RustPress CLI

You can also use **RustPress CLI** to automatically generate the initial structure of a RustPress Web application.

See the [RustPress CLI documentation](../rustpress-cli/README.md).