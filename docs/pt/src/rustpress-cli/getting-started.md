# Primeiros passos

Depois de instalar o RustPress CLI, podes utilizá-lo para criar e executar a tua primeira aplicação baseada no RustPress Web.

Neste capítulo, vamos percorrer as etapas essenciais para iniciar um projecto.

## 1. Criar um projecto

Para criar uma nova aplicação, utiliza o comando `rustpress new`, seguido do nome do projecto:

```bash
rustpress new my_app
```

Este comando cria um novo directório chamado `my_app` com a estrutura inicial da aplicação.

Também podes indicar outro directório de destino através da opção `--path`:

```bash
rustpress new my_app --path C:\projects
```

Neste caso, o projecto será criado dentro de `C:\projects\my_app`.

## 2. Entrar no directório do projecto

Depois de criar a aplicação, entra no respectivo directório:

```bash
cd my_app
```

A partir daqui, podes executar os comandos do RustPress CLI no contexto do projecto.

## 3. Conhecer a estrutura inicial

O comando `rustpress new` gera uma estrutura inicial que inclui os principais elementos de uma aplicação RustPress Web.

Entre os directórios e ficheiros gerados encontram-se:

- `Cargo.toml`: manifesto do projecto e respectivas dependências.
- `src/main.rs`: ponto de entrada da aplicação.
- `src/routes/`: organização das rotas.
- `src/controllers/`: organização dos controladores.
- `src/config/`: ficheiros de configuração, incluindo a integração com templates.
- `views/`: templates HTML.
- `views/layouts/`: layouts reutilizáveis.
- `views/partials/`: fragmentos de templates.
- `views/errors/`: páginas de erro.
- `views/components/`: componentes de apresentação.
- `public/`: recursos estáticos.
- `storage/`: directório destinado a ficheiros e dados da aplicação.

A estrutura pode ser expandida à medida que o projecto cresce.

## 4. Executar a aplicação

Para iniciar o servidor de desenvolvimento, executa:

```bash
rustpress dev
```

O RustPress CLI compila e inicia a aplicação, disponibilizando o servidor local em:

```text
http://127.0.0.1:3000
```

Abre esse endereço no navegador para aceder à aplicação.

## 5. Desenvolvimento com actualização automática

O comando `rustpress dev` também acompanha as alterações nos ficheiros do projecto.

Quando detecta modificações, o CLI executa novamente a compilação para actualizar a aplicação.

O monitor acompanha os ficheiros e directórios do projecto, ignorando directórios como `target`, `dist` e `.git`.

Se uma compilação falhar, o processo de desenvolvimento permanece activo, permitindo corrigir o código e tentar novamente sem reiniciar manualmente o comando.

## 6. Consultar os comandos disponíveis

Para conhecer todos os comandos e opções do RustPress CLI, utiliza:

```bash
rustpress --help
```

Para consultar a versão instalada:

```bash
rustpress --version
```

## 7. Próximos passos

Depois de criares e executares a tua primeira aplicação, podes explorar as funcionalidades do CLI:

- [Comandos](commands.md): conhecer os comandos disponíveis e as respectivas opções.
- [Estrutura dos projectos](project-structure.md): compreender a organização dos ficheiros e directórios.
- [Configuração](configuration.md): conhecer as opções de configuração da aplicação.
- [Integração com RustPress Web](rustpress-web.md): compreender a utilização conjunta das duas ferramentas.
