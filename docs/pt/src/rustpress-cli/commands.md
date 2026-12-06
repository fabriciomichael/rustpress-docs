# Comandos

O RustPress CLI disponibiliza um conjunto de comandos para criar projectos, gerar componentes, executar aplicações, verificar configurações e preparar compilações de produção.

Para consultar a lista completa de comandos e opções, executa:

```bash
rustpress --help
```

## 1. `rustpress new`

Cria um novo projecto RustPress Web com a estrutura inicial necessária.

**Sintaxe:**

```bash
rustpress new <NOME> [OPTIONS]
```

**Argumentos:**

- `<NOME>`: nome do projecto a criar.

**Opções:**

- `--path <CAMINHO>`: define o directório onde o projecto será criado. Por predefinição, utiliza o directório actual.

**Exemplo:**

```bash
rustpress new blog
```

Para especificar o directório de destino:

```bash
rustpress new blog --path C:\projects
```

## 2. `rustpress make`

Gera componentes da aplicação, criando os ficheiros correspondentes e, quando aplicável, actualizando os registos dos módulos.

**Sintaxe:**

```bash
rustpress make <COMPONENTE> <NOME>
```

**Componentes disponíveis:**

| Componente | Descrição |
|---|---|
| `controller` | Cria um controlador. |
| `middleware` | Cria um middleware. |
| `model` | Cria um modelo. |
| `view` | Cria uma página HTML. |
| `layout` | Cria um layout. |
| `partial` | Cria um fragmento reutilizável. |
| `error` | Cria uma página de erro. |
| `components` | Cria um componente de interface. |
| `all` | Gera vários componentes relacionados. |
| `resource` | Gera um conjunto de ficheiros para gerir um recurso. |

**Exemplos:**

Criar um controlador:

```bash
rustpress make controller User
```

Criar um modelo:

```bash
rustpress make model User
```

Criar uma página:

```bash
rustpress make view user_profile
```

Criar uma página de erro:

```bash
rustpress make error 404
```

Criar um conjunto de componentes para um recurso:

```bash
rustpress make resource User
```

O comando `all` gera conjuntamente um controlador, middleware, modelo e vista, actualizando os registos dos módulos correspondentes.

O comando `resource` gera um controlador, um modelo, as rotas e os templates necessários para as operações de consulta, criação, edição e visualização de um recurso.

**Nota:** os métodos `store`, `update` e `destroy` gerados para recursos são implementações provisórias que devolvem HTTP 501. A lógica de persistência e as operações de negócio devem ser implementadas pelo programador.

O gerador evita sobrescrever ficheiros existentes e procura reverter alterações quando ocorre uma falha durante a geração.

## 3. `rustpress dev`

Inicia o servidor de desenvolvimento da aplicação.

**Sintaxe:**

```bash
rustpress dev
```

O comando compila e executa a aplicação, acompanhando as alterações nos ficheiros do projecto.

O monitor funciona recursivamente e ignora os directórios:

- `target/`
- `dist/`
- `.git/`

As alterações detectadas desencadeiam uma nova compilação. Se esta falhar, o processo permanece activo para permitir a correcção do código e uma nova tentativa.

## 4. `rustpress doctor`

Verifica o ambiente de desenvolvimento e a estrutura do projecto.

**Sintaxe:**

```bash
rustpress doctor
```

O diagnóstico verifica aspectos como:

- Disponibilidade e versões do `rustc` e do `cargo`.
- Existência e validade do `Cargo.toml`.
- Presença da dependência `rustpress-web`.
- Existência dos directórios `src`, `views`, `public` e `storage`.

Este comando ajuda a identificar problemas que possam afectar o desenvolvimento da aplicação.

## 5. `rustpress routes`

Apresenta as rotas registadas na aplicação.

**Sintaxe:**

```bash
rustpress routes
```

O comando permite consultar as rotas disponíveis sem precisar de procurar manualmente os respectivos registos no código-fonte.

## 6. `rustpress check`

Valida a estrutura e a configuração do projecto e executa uma verificação de compilação.

**Sintaxe:**

```bash
rustpress check
```

A verificação inclui:

- Validade sintáctica do ficheiro `Cargo.toml`.
- Existência da secção `[package]`.
- Presença dos directórios necessários, incluindo `src`, `views`, `public` e `storage`.
- Existência de `src/main.rs` e da estrutura de rotas.
- Presença da dependência `rustpress-web`.
- Execução de `cargo check` quando as verificações estruturais são bem-sucedidas.

O comando devolve um código de saída diferente de zero quando detecta falhas.

## 7. `rustpress build`

Compila a aplicação em modo de produção e prepara os ficheiros necessários para distribuição.

**Sintaxe:**

```bash
rustpress build [OPTIONS]
```

**Opções:**

- `--include <DIRECTÓRIOS>`: especifica os directórios de recursos que devem ser incluídos na distribuição. Aceita uma lista separada por vírgulas.
- `--bin <NOME>`: selecciona o binário a compilar quando o projecto disponibiliza vários executáveis.

**Exemplo:**

```bash
rustpress build
```

Para incluir directórios específicos:

```bash
rustpress build --include views,public,storage
```

Para seleccionar um binário:

```bash
rustpress build --bin admin
```

Por predefinição, o comando inclui os directórios `views`, `public` e `storage` que existirem no projecto.

É necessário que pelo menos um destes directórios de recursos esteja disponível.

Os caminhos são interpretados relativamente à raiz do projecto. O comando rejeita caminhos que tentem sair dessa raiz através de navegação para directórios superiores ou ligações simbólicas.

Quando existe apenas um binário, este é seleccionado automaticamente. Se existirem vários, o CLI utiliza a configuração `default-run`, quando disponível, ou exige a selecção através de `--bin`.

O resultado é colocado em:

```text
dist/<nome-do-projecto>/
```

**Nota:** este comando prepara uma distribuição da aplicação, mas não cria um instalador.

## 8. Resumo dos comandos

| Comando | Finalidade |
|---|---|
| `rustpress new` | Criar um projecto. |
| `rustpress make` | Gerar componentes. |
| `rustpress dev` | Executar a aplicação em desenvolvimento. |
| `rustpress doctor` | Diagnosticar o ambiente e o projecto. |
| `rustpress routes` | Inspeccionar as rotas registadas. |
| `rustpress check` | Validar a estrutura e verificar a compilação. |
| `rustpress build` | Preparar uma compilação de produção. |

## 9. Ajuda e versão

Para consultar a ajuda geral:

```bash
rustpress --help
```

Para consultar a versão instalada:

```bash
rustpress --version
```
