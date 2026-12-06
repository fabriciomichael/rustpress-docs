# Contribuir

Agradecemos o interesse em contribuir para o RustPress Docs!

A documentação é um projecto aberto à comunidade. Todas as contribuições são bem-vindas, incluindo correcções, melhorias na clareza dos textos, actualizações técnicas, exemplos e traduções.

## Como contribuir

Existem várias formas de contribuir para o projecto:

- Corrigir erros ortográficos ou gramaticais.
- Melhorar a clareza e a organização dos conteúdos.
- Corrigir exemplos de código e comandos.
- Actualizar informações técnicas.
- Sugerir novos capítulos ou melhorias.
- Ajudar a manter as versões portuguesa e inglesa sincronizadas.

## Preparar o ambiente

Para trabalhar na documentação localmente, é necessário ter o Git e o mdBook instalados.

Depois, clona o repositório:

```bash
git clone https://github.com/fabriciomichael/rustpress-docs.git
```

Entra no directório do projecto:

```bash
cd rustpress-docs
```

## Compilar a documentação

O projecto mantém duas versões da documentação: português e inglês.

Para compilar a versão portuguesa:

```bash
mdbook build docs/pt
```

Para compilar a versão inglesa:

```bash
mdbook build docs/en
```

Os ficheiros gerados são colocados nos respectivos directórios `book/`.

Para consultar a documentação localmente, também podes utilizar:

```bash
mdbook serve docs/pt
```

Ou, para a versão inglesa:

```bash
mdbook serve docs/en
```

## Submeter uma contribuição

1. Cria um fork do repositório.
2. Cria uma branch para as tuas alterações.
3. Efectua as alterações necessárias.
4. Compila a documentação para verificar se não existem erros.
5. Faz commit das alterações com uma mensagem clara e descritiva.
6. Envia as alterações para o teu fork.
7. Abre um Pull Request para o repositório principal.

Sempre que possível, descreve claramente o objectivo das alterações e os capítulos afectados.

## Recomendações

Ao contribuir, procura respeitar as seguintes orientações:

- Mantém a estrutura e a organização existentes.
- Utiliza uma linguagem clara, consistente e tecnicamente correcta.
- Mantém as versões portuguesa e inglesa sincronizadas.
- Verifica os caminhos dos ficheiros e os links internos.
- Utiliza exemplos que correspondam ao funcionamento real dos projectos RustPress.
- Evita introduzir referências a funcionalidades ou capítulos que ainda não existem.

## Reportar problemas

Se encontrares erros, informações desactualizadas ou problemas na documentação, podes abrir uma [Issue](https://github.com/fabriciomichael/rustpress-docs/issues) no GitHub.

Descreve o problema com o máximo de clareza possível, indicando o capítulo afectado e, quando aplicável, os passos necessários para o reproduzir.

## Licença

Ao contribuir para este repositório, concordas que as tuas contribuições sejam disponibilizadas sob os termos da [licença MIT](license.md), salvo indicação em contrário.
