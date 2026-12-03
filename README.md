<a name="english"></a>
<p align="center"><img src="docs/capa-skill-readme-en.jpg" alt="AI-generated cover: on a black and red background, the words GITHUB README and the line PAGES THAT MAKE PEOPLE INSTALL, next to a glowing repository page with a cursor clicking a button" width="100%"></p>

<h1 align="center">GitHub README — Skill for Claude Code</h1>

<p align="center">
  <a href="https://code.claude.com/docs/en/skills"><img src="https://img.shields.io/badge/Claude%20Code-skill-C00000" alt="Claude Code skill"></a>
  <a href="references/estudo-readmes-virais-2026-12.md"><img src="https://img.shields.io/badge/built%20from-30%20viral%20READMEs-111111" alt="Built from a study of 30 viral READMEs"></a>
  <a href="#pt-br"><img src="https://img.shields.io/badge/lang-EN%20%7C%20PT--BR-111111" alt="English and Brazilian Portuguese"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT license"></a>
</p>

<p align="center"><a href="#pt-br">Leia em português (Brasil)</a></p>

**Ask Claude for your README. Get the page that makes people install: real proof on top, a copyable install line in the first third, persuasive comparisons, and the whole page in English and Brazilian Portuguese, images included.**

**For** people who publish skills, agents, plugins, libraries and apps on GitHub and want visitors to become users.

Asking a chatbot to "write me a README" gets you a generic manual. This skill works from evidence: it reads your project before promising anything, writes each block as *reader's question → claim → proof → action*, and follows rules taken from the repositories that actually went viral.

**Built from a study of the 30 GitHub repositories that grew the most in 12 months:** screenshots on desktop and mobile, automatic counts of every element (badges, images, emojis, install steps, words) and one analysis per repository. Every rule in the skill comes with the number behind it ([read the study](references/estudo-readmes-virais-2026-12.md)).

**Quick install** (Mac or Linux): open Terminal, paste this line and press Enter.

```bash
git clone https://github.com/Hackerdomarketing/skill-readme-de-github.git ~/.claude/skills/readme-de-github
```

Windows or no Terminal? See [Install](#install).

## Plain request vs this skill

✅ built in · ❌ not built in

| | "Write me a README" | This skill |
|---|---|---|
| Reads the code and the manual before promising anything | ❌ | ✅ |
| Asks you for author and license before writing | ❌ | ✅ |
| Real proof on top (real screenshot or measured result) | ❌ | ✅ |
| Copyable install line in the first third | ❌ | ✅ |
| Comparisons and test results written to persuade | ❌ | ✅ |
| Whole page in English, then Brazilian Portuguese, with every image in both languages | ❌ | ✅ |
| Text for the About box and topics, the first thing visitors see | ❌ | ✅ |
| Checks links, rendering and the first install from a clean copy | ❌ | ✅ |
| Viral repositories studied to write the rules | 0 | 30 |

## See it work

![Real top of a README written with this skill, rendered the way GitHub shows it: a red and black cover, the title ELON — Decision Agent for Claude Code, four badges, the opening, the blind-test result of 11 of 16 against 7 of 16, and a copyable install line](docs/exemplo-readme-feito-pela-skill-en.jpg)

*Real page written with this skill: the first screen of the README of an Elon Musk decision agent for Claude Code. The proof, the result and the install line all fit before the first scroll.*

![Real comparison section of a README written with this skill, rendered on GitHub: a before-and-after image with the same request on both sides, Claude Code alone says “done”, Claude Code + Delta-11 is sealed before it ships, followed by a table of what only the project does](docs/exemplo-comparacao-delta-11-en.jpg)

*Second real page: the comparison section of the [Formação Δ-11](https://github.com/Hackerdomarketing/Formacao-delta-11) README. Same request on both sides, the competitor named, and a ✅/❌ table right below the image.*

## What you need

- **Claude Code** installed and working ([official setup guide](https://code.claude.com/docs/en/setup)).
- **git**, to install with one line (on a Mac, if it is missing: `xcode-select --install`).
- **python3**, for the link checker that comes with the skill.
- Optional: an image generator your Claude can use, for covers and comparison images. Without one, the skill uses real screenshots and text demos.

## Install

**Option 1 — one line in Terminal (Mac or Linux)**

Open Terminal (on a Mac: press Command + Space, type Terminal, press Enter — a window with a text line opens), paste this line and press Enter:

```bash
git clone https://github.com/Hackerdomarketing/skill-readme-de-github.git ~/.claude/skills/readme-de-github
```

**Option 2 — paste one sentence into Claude Code (any computer, Windows included)**

Open Claude Code and send:

```text
Install the skill from https://github.com/Hackerdomarketing/skill-readme-de-github into my skills folder, in a folder named readme-de-github.
```

**Option 3 — without git (Mac or Linux)**

On this page, click the green **Code** button, then **Download ZIP**. Then, in Terminal:

```bash
cd ~/Downloads && unzip -oq skill-readme-de-github-main.zip; mkdir -p ~/.claude/skills && mv ~/Downloads/skill-readme-de-github-main ~/.claude/skills/readme-de-github
```

**How to know it worked:** close and reopen Claude Code and type:

```text
/readme-de-github
```

The skill appears in the list. You can also just ask for a README, as in the table below.

**Update to the latest version** (if you installed with Option 1):

```bash
git -C ~/.claude/skills/readme-de-github pull
```

## First use

Open Claude Code inside the folder of your project and ask:

| You type | What happens |
|---|---|
| `Make the README for this repository` | It asks who to credit as author and whether to show a license, reads the project, and delivers the README plus the About text and topics |
| `Rewrite the README of ~/projects/my-skill` | Same as above, keeping the old version so nothing approved is lost |
| `Audit my README` | A report against the rules, block by block |
| `Fix only the install section of the README` | Changes only that part, in both languages |

Expected output: a `README.md` that starts in English and continues in Brazilian Portuguese, with a cover or real screenshot on top, 3 to 6 badges that prove something, a copyable install line, a first-use table and a comparison. Next to it, the About text and 6 to 12 topics for you to paste on GitHub.

## How it works

1. **Asks two questions first:** who gets the credit and whether the page shows a license.
2. **Reads the project:** the manual, the code paths behind each promise, the real outputs. Nothing goes on the page without a source.
3. **Finds the advantage that deserves the opening:** what people do today, what frustrates them, and the proof that your project does better.
4. **Builds each block** as reader's question → claim → proof → action, in the order the viral repositories use, with the install line in the first third.
5. **Writes comparisons to persuade:** the same question on both sides, the competitor named concretely, and the winning result with its number.
6. **Makes every image in English and in Portuguese**, with the same design and translated text.
7. **Checks before delivering:** local links, rendering on GitHub, and the first install from a clean copy.

## What is in the project

| Path | What it is |
|---|---|
| `SKILL.md` | The skill: the full process, from the first questions to the final checks |
| `references/estudo-readmes-virais-2026-12.md` | The study of the 30 repositories that grew the most in 12 months, with counts |
| `references/` (other files) | Methods for the opening, the proof, the editorial order, discovery by search and AI, and acceptance tests |
| `scripts/conferir_readme.py` | Checks that every local link and image in a README points to a file that exists |
| `evals/evals.json` | Test cases used to check the skill after each change |
| `README.md`, `docs/` | This page and its images |
| `LICENSE` | The MIT license |

## What using it creates

- The `README.md` of your repository (or its full text in the chat, if you prefer to paste it yourself).
- The About text and topics, delivered apart from the file.
- When you allow it, images in your `docs/` folder, always in pairs: `-en` and `-pt`.

It does not publish anything on GitHub unless you ask.

## Questions

**Does it write in other languages?** The page always comes in English first and Brazilian Portuguese second, so it reaches both audiences from one file.

**Does it make up numbers or reviews?** No. Every number, badge and claim needs a source in your project. It chooses what to show to persuade, but it does not invent.

**Does it work for projects that are not skills?** Yes: agents, plugins, libraries, apps and collections.

**Can it fix just one part?** Yes. Ask for the part and it changes only that, keeping both languages aligned.

## Credits and license

Created by **Hackers do Marketing**.

Released under the [MIT license](LICENSE): you can use, change and share it, including in commercial work, as long as the license notice stays with it.

---

<a name="pt-br"></a>
<p align="center"><img src="docs/capa-skill-readme-pt.jpg" alt="Capa gerada por IA: num fundo preto e vermelho, as palavras GITHUB README e a frase PÁGINAS QUE FAZEM INSTALAR, ao lado de uma página de repositório brilhando, com um cursor clicando num botão" width="100%"></p>

<h1 align="center">GitHub README — Skill para o Claude Code</h1>

<p align="center">
  <a href="https://code.claude.com/docs/en/skills"><img src="https://img.shields.io/badge/Claude%20Code-skill-C00000" alt="Skill para o Claude Code"></a>
  <a href="references/estudo-readmes-virais-2026-12.md"><img src="https://img.shields.io/badge/feita%20a%20partir%20de-30%20READMEs%20virais-111111" alt="Feita a partir de um estudo de 30 READMEs virais"></a>
  <a href="#english"><img src="https://img.shields.io/badge/idiomas-EN%20%7C%20PT--BR-111111" alt="Inglês e português do Brasil"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-111111" alt="Licença MIT"></a>
</p>

<p align="center"><a href="#english">Read in English</a></p>

**Peça o seu README ao Claude. Receba a página que faz as pessoas instalarem: prova real no topo, linha de instalação para copiar no primeiro terço, comparações que convencem e a página inteira em inglês e em português do Brasil, imagens incluídas.**

**Para** quem publica skills, agentes, plugins, bibliotecas e apps no GitHub e quer que o visitante vire usuário.

Pedir a um chat que "escreva um README" dá um manual genérico. Esta skill trabalha a partir de prova: lê o seu projeto antes de prometer qualquer coisa, monta cada bloco como *pergunta do leitor → afirmação → prova → ação* e segue regras tiradas dos repositórios que viralizaram de verdade.

**Feita a partir de um estudo dos 30 repositórios do GitHub que mais cresceram em 12 meses:** fotos no computador e no celular, contagem automática de cada elemento (selos, imagens, emojis, passos de instalação, palavras) e uma análise por repositório. Cada regra da skill vem com o número que a sustenta ([leia o estudo](references/estudo-readmes-virais-2026-12.md)).

**Instalação rápida** (Mac ou Linux): abra o Terminal, cole esta linha e aperte Enter.

```bash
git clone https://github.com/Hackerdomarketing/skill-readme-de-github.git ~/.claude/skills/readme-de-github
```

Windows ou sem Terminal? Veja a [Instalação](#instalação).

## Pedido comum × esta skill

✅ vem pronto · ❌ não vem pronto

| | "Escreva um README" | Esta skill |
|---|---|---|
| Lê o código e o manual antes de prometer qualquer coisa | ❌ | ✅ |
| Pergunta autoria e licença antes de escrever | ❌ | ✅ |
| Prova real no topo (captura real ou resultado medido) | ❌ | ✅ |
| Linha de instalação para copiar no primeiro terço | ❌ | ✅ |
| Comparações e resultados de teste escritos para convencer | ❌ | ✅ |
| Página inteira em inglês e depois em português do Brasil, com toda imagem nas duas línguas | ❌ | ✅ |
| Texto da caixa About e tópicos, a primeira coisa que o visitante vê | ❌ | ✅ |
| Confere links, a página desenhada e a primeira instalação numa cópia limpa | ❌ | ✅ |
| Repositórios virais estudados para escrever as regras | 0 | 30 |

## Veja funcionando

![Topo real de um README escrito com esta skill, do jeito que o GitHub mostra: capa vermelha e preta, o título ELON — Decision Agent para o Claude Code, quatro selos, a abertura, o resultado do teste cego de 11 de 16 contra 7 de 16 e a linha de instalação para copiar](docs/exemplo-readme-feito-pela-skill-pt.jpg)

*Página real escrita com esta skill: a primeira tela do README de um agente de decisão do Elon Musk para o Claude Code. A prova, o resultado e a linha de instalação cabem antes da primeira rolagem.*

![Seção real de comparação de um README escrito com esta skill, do jeito que o GitHub mostra: uma imagem de antes e depois com o mesmo pedido dos dois lados, Claude Code sozinho diz “pronto”, Claude Code + Delta-11 sai selado, seguida de uma tabela com o que só o projeto faz](docs/exemplo-comparacao-delta-11-pt.jpg)

*Segunda página real: a seção de comparação do README da [Formação Δ-11](https://github.com/Hackerdomarketing/Formacao-delta-11). O mesmo pedido dos dois lados, o concorrente com nome e uma tabela de ✅/❌ logo abaixo da imagem.*

## O que você precisa

- **Claude Code** instalado e funcionando ([guia oficial de instalação](https://code.claude.com/docs/en/setup)).
- **git**, para instalar com uma linha (no Mac, se faltar: `xcode-select --install`).
- **python3**, para o conferidor de links que vem com a skill.
- Opcional: um gerador de imagens que o seu Claude consiga usar, para capas e imagens de comparação. Sem ele, a skill usa capturas reais e demonstrações em texto.

## Instalação

**Jeito 1 — uma linha no Terminal (Mac ou Linux)**

Abra o Terminal (no Mac: aperte Command + Espaço, digite Terminal e aperte Enter — abre uma janela com uma linha para digitar), cole esta linha e aperte Enter:

```bash
git clone https://github.com/Hackerdomarketing/skill-readme-de-github.git ~/.claude/skills/readme-de-github
```

**Jeito 2 — colar uma frase no Claude Code (qualquer computador, inclusive Windows)**

Abra o Claude Code e mande:

```text
Instale a skill de https://github.com/Hackerdomarketing/skill-readme-de-github na minha pasta de skills, numa pasta chamada readme-de-github.
```

**Jeito 3 — sem git (Mac ou Linux)**

Nesta página, clique no botão verde **Code** e depois em **Download ZIP**. Em seguida, no Terminal:

```bash
cd ~/Downloads && unzip -oq skill-readme-de-github-main.zip; mkdir -p ~/.claude/skills && mv ~/Downloads/skill-readme-de-github-main ~/.claude/skills/readme-de-github
```

**Como saber que funcionou:** feche e abra o Claude Code e digite:

```text
/readme-de-github
```

A skill aparece na lista. Você também pode só pedir um README, como na tabela abaixo.

**Atualizar para a versão mais nova** (se instalou pelo Jeito 1):

```bash
git -C ~/.claude/skills/readme-de-github pull
```

## Primeiro uso

Abra o Claude Code dentro da pasta do seu projeto e peça:

| Você digita | O que acontece |
|---|---|
| `Faça o README deste repositório` | Pergunta quem leva o crédito de autor e se mostra licença, lê o projeto e entrega o README, mais o texto do About e os tópicos |
| `Reescreva o README de ~/projetos/minha-skill` | O mesmo, guardando a versão antiga para nada aprovado se perder |
| `Audite o meu README` | Um relatório contra as regras, bloco por bloco |
| `Arrume só a parte de instalação do README` | Muda só aquela parte, nas duas línguas |

Resultado esperado: um `README.md` que começa em inglês e continua em português do Brasil, com capa ou captura real no topo, de 3 a 6 selos que provam algo, a linha de instalação para copiar, a tabela de primeiro uso e uma comparação. Ao lado, o texto do About e de 6 a 12 tópicos para você colar no GitHub.

## Como funciona

1. **Faz duas perguntas primeiro:** quem leva o crédito e se a página mostra licença.
2. **Lê o projeto:** o manual, os trechos do código por trás de cada promessa, as saídas reais. Nada entra na página sem fonte.
3. **Acha a vantagem que merece a abertura:** como as pessoas fazem hoje, o que as frustra e a prova de que o seu projeto faz melhor.
4. **Monta cada bloco** como pergunta do leitor → afirmação → prova → ação, na ordem que os repositórios virais usam, com a instalação no primeiro terço.
5. **Escreve comparações para convencer:** a mesma pergunta dos dois lados, o concorrente com nome concreto e o resultado vencedor com o número.
6. **Faz toda imagem em inglês e em português**, com o mesmo desenho e o texto traduzido.
7. **Confere antes de entregar:** links locais, a página desenhada no GitHub e a primeira instalação numa cópia limpa.

## O que vem no projeto

| Caminho | O que é |
|---|---|
| `SKILL.md` | A skill: o processo inteiro, das primeiras perguntas às conferências finais |
| `references/estudo-readmes-virais-2026-12.md` | O estudo dos 30 repositórios que mais cresceram em 12 meses, com as contagens |
| `references/` (demais arquivos) | Métodos para a abertura, a prova, a ordem editorial, a descoberta por busca e por IA e os testes de aceitação |
| `scripts/conferir_readme.py` | Confere se cada link e imagem local de um README aponta para um arquivo que existe |
| `evals/evals.json` | Casos de teste usados para conferir a skill a cada mudança |
| `README.md`, `docs/` | Esta página e as imagens dela |
| `LICENSE` | A licença MIT |

## O que o uso gera

- O `README.md` do seu repositório (ou o texto inteiro no chat, se preferir colar você mesmo).
- O texto do About e os tópicos, entregues à parte.
- Quando você autoriza, imagens na sua pasta `docs/`, sempre em par: `-en` e `-pt`.

Ela não publica nada no GitHub, a menos que você peça.

## Perguntas frequentes

**Escreve em outras línguas?** A página sempre vem em inglês primeiro e em português do Brasil depois, para alcançar os dois públicos com um arquivo só.

**Inventa números ou depoimentos?** Não. Todo número, selo e afirmação precisa de fonte no seu projeto. Ela escolhe o que mostrar para convencer, mas não inventa.

**Serve para projetos que não são skills?** Sim: agentes, plugins, bibliotecas, apps e coleções.

**Consegue arrumar só uma parte?** Sim. Peça a parte e ela muda só aquilo, mantendo as duas línguas iguais.

## Créditos e licença

Criada por **Hackers do Marketing**.

Publicada sob a [licença MIT](LICENSE): você pode usar, alterar e compartilhar, inclusive em trabalho comercial, desde que o aviso da licença vá junto.
