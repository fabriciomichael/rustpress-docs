# Exemplos práticos

Este capítulo apresenta exemplos de utilização do RustPress CLI em situações comuns de desenvolvimento de aplicações web.

Os exemplos utilizam os comandos disponíveis na versão 0.3.x do CLI.

## 1. Criar um novo projecto

Para criar uma aplicação chamada `school_portal`, executa:

```powershell
rustpress new school_portal
```

O CLI cria uma pasta com o nome do projecto e gera a estrutura inicial da aplicação.

Também podes indicar o directório onde pretendes criar o projecto:

```powershell
rustpress new school_portal --path C:\rust\projects
```

Neste caso, o projecto será criado em:

```text
C:\rust\projects\school_portal
```

## 2. Preparar e executar o projecto

Entra no directório da aplicação:

```powershell
cd school_portal
```

Cria o ficheiro `.env` a partir do exemplo disponibilizado:

```powershell
Copy-Item .env.example .env
```

Verifica a compilação:

```powershell
cargo check
```

Executa a aplicação:

```powershell
cargo run
```

Por predefinição, o servidor estará disponível em:

```text
http://127.0.0.1:3000
```

Abre esse endereço no navegador para visualizar a página inicial gerada pelo CLI.

## 3. Executar em modo de desenvolvimento

Durante o desenvolvimento, podes utilizar:

```powershell
rustpress dev
```

Este comando compila e executa a aplicação em modo de desenvolvimento, monitorizando alterações nos ficheiros do projecto.

Quando são detectadas alterações relevantes, a aplicação é reiniciada automaticamente.

Para terminar o processo, utiliza `Ctrl+C`.

## 4. Gerar componentes da aplicação

O comando `make` permite criar novos componentes sem teres de preparar manualmente todos os ficheiros.

Executa os exemplos seguintes a partir da raiz do projecto.

### Criar um controlador

```powershell
rustpress make controller UserController
```

O CLI gera o controlador:

```text
src/controllers/user_controller.rs
```

e actualiza o módulo correspondente.

### Criar um modelo

```powershell
rustpress make model User
```

Ficheiro gerado:

```text
src/models/user.rs
```

### Criar um middleware

```powershell
rustpress make middleware AuthMiddleware
```

Ficheiro gerado:

```text
src/middleware/auth_middleware.rs
```

### Criar uma página

```powershell
rustpress make view UserProfile
```

Ficheiro gerado:

```text
views/pages/user_profile.html
```

### Criar um layout

```powershell
rustpress make layout dashboard
```

Ficheiro gerado:

```text
views/layouts/dashboard.html
```

### Criar um componente HTML

```powershell
rustpress make components button
```

Ficheiro gerado:

```text
views/components/button.html
```

O CLI também disponibiliza componentes predefinidos, como `input`, `card`, `alert` e `badge`.

### Criar uma página de erro

```powershell
rustpress make error 404
```

Ficheiro gerado:

```text
views/errors/404.html
```

O comando suporta os códigos HTTP 400, 401, 403, 404, 405 e 500.

## 5. Gerar vários componentes de uma só vez

Se precisares de criar um conjunto de componentes relacionados, podes utilizar o comando `make all`.

Por exemplo:

```powershell
rustpress make all User
```

O CLI gera:

```text
src/
├── controllers/
│   └── user_controller.rs
├── middleware/
│   └── user_middleware.rs
└── models/
    └── user.rs

views/
└── pages/
    └── user.html
```

Os módulos Rust correspondentes também são actualizados automaticamente.

Este comando é útil quando estás a iniciar o desenvolvimento de uma nova funcionalidade.

## 6. Criar um recurso completo

Para gerar a estrutura de um recurso, utiliza:

```powershell
rustpress make resource Product
```

O CLI prepara uma estrutura orientada para operações CRUD (*Create, Read, Update and Delete*).

Os ficheiros gerados incluem:

```text
src/
├── controllers/
│   └── product_controller.rs
├── models/
│   └── product.rs
└── routes/
    └── products.rs

views/
└── products/
    ├── index.html
    ├── show.html
    ├── create.html
    └── edit.html
```

O CLI também regista os módulos e adiciona o registo das rotas do recurso em `src/routes/web.rs`.

A estrutura contempla operações para listar, visualizar, criar, editar, actualizar e eliminar recursos.

**Nota:** os métodos `store`, `update` e `destroy` são gerados como implementações provisórias que devolvem HTTP 501. É necessário implementar a lógica de persistência e as operações de base de dados na aplicação.

## 7. Consultar as rotas registadas

Para listar as rotas identificadas no projecto, executa:

```powershell
rustpress routes
```

O comando analisa o projecto actual e apresenta as rotas registadas.

Deves executá-lo a partir da raiz da aplicação.

## 8. Verificar o ambiente de desenvolvimento

O comando `doctor` permite executar diagnósticos do ambiente Rust e do projecto:

```powershell
rustpress doctor
```

Entre outras verificações, o comando analisa:

- A disponibilidade do compilador Rust.
- A disponibilidade do Cargo.
- A existência do ficheiro `Cargo.toml`.
- A presença da dependência `rustpress-web`.
- A existência das pastas principais do projecto.

Este comando é útil para identificar problemas no ambiente ou na estrutura da aplicação.

## 9. Validar o projecto

Para verificar a estrutura e a configuração da aplicação, utiliza:

```powershell
rustpress check
```

O comando verifica a validade do manifesto Cargo, a existência dos ficheiros e directórios necessários e a presença da dependência RustPress Web.

Quando as verificações estruturais são concluídas com sucesso, o CLI executa `cargo check` para verificar a compilação do projecto.

## 10. Preparar a aplicação para distribuição

Quando a aplicação estiver pronta, podes utilizar o comando `build`:

```powershell
rustpress build
```

O CLI compila a aplicação em modo de produção e prepara os ficheiros necessários para distribuição.

Por predefinição, são incluídos os directórios de recursos disponíveis entre `views`, `public` e `storage`.

### Incluir directórios específicos

Podes indicar explicitamente os directórios que pretendes incluir:

```powershell
rustpress build --include views,public,storage
```

### Seleccionar o executável

Se o projecto possuir vários destinos binários, podes indicar qual deve ser compilado:

```powershell
rustpress build --bin admin
```

Os ficheiros preparados são colocados no directório:

```text
dist/
└── nome-do-projecto/
```

Este directório contém o executável compilado e os recursos seleccionados.

## 11. Consultar a ajuda

Para consultar os comandos disponíveis:

```powershell
rustpress --help
```

Para consultar a versão instalada:

```powershell
rustpress --version
```

Também podes consultar a ajuda de um comando específico:

```powershell
rustpress new --help
rustpress make --help
rustpress build --help
```

## Conclusão

O RustPress CLI simplifica tarefas comuns no desenvolvimento de aplicações web com RustPress Web.

Com os seus comandos, podes criar projectos, gerar componentes, acompanhar alterações durante o desenvolvimento, verificar a estrutura da aplicação e preparar uma distribuição.

Para conhecer melhor as funcionalidades utilizadas pelos projectos gerados, consulta também a documentação do RustPress Web.
