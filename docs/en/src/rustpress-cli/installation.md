# Installation

RustPress CLI can be installed directly from [crates.io](https://crates.io/) using Cargo, Rust's package manager.

## Prerequisites

Before installing RustPress CLI, make sure you have:

- [Rust](https://www.rust-lang.org/tools/install) installed.
- Cargo available in your terminal.

You can check the installed versions with:

```bash
rustc --version
cargo --version
```

## Installing RustPress CLI

Run the following command:

```bash
cargo install rustpress-cli
```

Cargo downloads the package from crates.io, compiles it, and installs the executable.

## Verifying the installation

After installation, run:

```bash
rustpress --version
```

If the installation was successful, the command displays the installed version.

You can also display the available commands and options with:

```bash
rustpress --help
```

## Updating RustPress CLI

To install the latest published version, run the installation command again with the `--force` option:

```bash
cargo install rustpress-cli --force
```

## Troubleshooting

If the `rustpress` command is not recognized, check whether Cargo's binary directory is included in your system's `PATH`.

The default Cargo binary directory on Windows is:

```text
%USERPROFILE%\.cargo\bin
```

On Linux and macOS, it is usually:

```text
$HOME/.cargo/bin
```

After updating the `PATH`, open a new terminal and try running:

```bash
rustpress --version
```
