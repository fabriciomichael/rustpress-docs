# Contributing

Thank you for your interest in contributing to RustPress Docs!

The documentation is an open project that welcomes contributions from the community. All contributions are appreciated, including corrections, improvements to content clarity, technical updates, examples, and translations.

## How to Contribute

There are several ways to contribute to the project:

- Fix spelling and grammatical errors.
- Improve content clarity and organisation.
- Correct code examples and commands.
- Update technical information.
- Suggest new chapters or improvements.
- Help keep the Portuguese and English versions in sync.

## Setting Up the Environment

To work on the documentation locally, you need to have Git and mdBook installed.

First, clone the repository:

```bash
git clone https://github.com/fabriciomichael/rustpress-docs.git
```

Navigate to the project directory:

```bash
cd rustpress-docs
```

## Building the Documentation

The project maintains two documentation versions: Portuguese and English.

To build the Portuguese version:

```bash
mdbook build docs/pt
```

To build the English version:

```bash
mdbook build docs/en
```

The generated files are placed in their respective `book/` directories.

You can also serve the documentation locally.

For the English version:

```bash
mdbook serve docs/en
```

For the Portuguese version:

```bash
mdbook serve docs/pt
```

## Submitting a Contribution

1. Fork the repository.
2. Create a branch for your changes.
3. Make the necessary changes.
4. Build the documentation to check for errors.
5. Commit your changes with a clear and descriptive message.
6. Push your changes to your fork.
7. Open a Pull Request against the main repository.

Whenever possible, clearly describe the purpose of your changes and identify the affected chapters.

## Recommendations

When contributing, please follow these guidelines:

- Preserve the existing structure and organisation.
- Use clear, consistent, and technically accurate language.
- Keep the Portuguese and English versions in sync.
- Check file paths and internal links.
- Use examples that reflect the actual behaviour of RustPress projects.
- Avoid references to features or chapters that do not yet exist.

## Reporting Issues

If you find errors, outdated information, or problems in the documentation, you can open an [Issue](https://github.com/fabriciomichael/rustpress-docs/issues) on GitHub.

Describe the problem as clearly as possible, indicating the affected chapter and, where applicable, the steps required to reproduce it.

## License

By contributing to this repository, you agree that your contributions will be made available under the terms of the [MIT License](license.md), unless otherwise stated.
