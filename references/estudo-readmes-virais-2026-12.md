# Estudo: os 30 READMEs que mais cresceram no GitHub (dezembro de 2026)

**Como usar este arquivo:** é a base quantitativa da anatomia, do visual e da copy de um README. Abra a seção do bloco que está decidindo (primeira tela, ordem, imagens, selos, emojis, instalação, prova, README para agentes, antipadrões) e use o "N de 30" para calibrar a escolha. Os exemplos citados servem para estudar a decisão, nunca para copiar frases, identidade visual ou selos de terceiros. A seção 10 diz o que este estudo NÃO prova: só vencedores, todos do nicho de IA, nada aqui prova que o README causou o crescimento.

**Material bruto do estudo** (fora da skill, guardado pelo mantenedor): seleção com método, fotos da primeira tela no computador e no celular e do README inteiro, contagens automáticas, 30 análises individuais. Para refazer o estudo em outra data, os programas estão em `ferramentas/` dessa pasta (fotografar-readmes.js e contar-elementos-dos-readmes.py).

---

Consulta feita em 2026-12-02. Janela de crescimento: 2025-12-02 a 2026-12-02.
Fontes desta síntese: `selecao-30-repositorios.md`, as 30 análises em `analises/` (texto e ficha) e as contagens automáticas em `metricas/_todas.json`.
Regras usadas: medianas, nunca médias; toda contagem aparece como "N de 30"; quando a análise (que olhou a página renderizada) contradiz o contador automático, vale a análise.

Composição da amostra por categoria: 14 skills ou plugins de IA, 8 agentes de IA, 4 apps, 3 bibliotecas, 1 ferramenta de desenvolvedor.

---

## 1. Resumo em 10 achados

1. **O visitante não vê o README ao chegar.** Em 28 de 30, nenhuma linha do README aparece na primeira tela do computador; no celular, 30 de 30. A primeira impressão é a caixa About (frase, site, etiquetas, estrelas) e a lista de pastas. Exemplo: obra/superpowers, em que a tela inteira é lista de pastas de plugins e o About.
2. **Instalação em um único comando é regra.** 24 de 30 instalam com um comando ou um download; o primeiro resultado chega em mediana de 2,5 passos (15 de 30 em até 2 passos). Exemplo: firecrawl, que oferece um comando de teste sem cadastro nem chave.
3. **Topo centralizado com selos.** 25 de 30 têm selos no topo (mediana de 5 por README) e 19 de 30 centralizam o topo com HTML. Selos de ranking de terceiros (repositório do dia, da semana, posição global) aparecem em 10 de 30. Exemplo: farion1231/cc-switch, com selos de primeiro do dia, da semana e do mês.
4. **Só metade mostra o produto.** 15 de 30 têm alguma imagem do produto ou do resultado (captura, animação, vídeo ou antes e depois). As análises apontam a falta de demonstração como fraqueza em 17 de 30. Exemplo: pbakaus/impeccable, com o par de imagens "sem a ferramenta / com a ferramenta" logo no alto.
5. **Emoji é exceção.** 18 de 30 não usam nenhum; só 3 usam emojis como identidade visual. Entre os 10 que mais cresceram, só 3 usam algum. Exemplo da exceção: msitarzewski/agency-agents, com cerca de 400 emojis.
6. **Ninguém usa depoimento.** 0 de 30 trazem depoimento escrito de usuário. A prova social vem de números: gráfico ou selo de estrelas (14 de 30), downloads ou instalações (11 de 30), selos de ranking (10 de 30), marca ou autor conhecido (9 de 30). Exemplo: garrytan/gstack, que se apoia no cargo do autor e em números medidos.
7. **Tamanho típico: cerca de 2.900 palavras e 7.600 px de altura.** Os 10 que mais cresceram são mais curtos (mediana de 2.330 palavras, contra 3.300 nos outros 20) e menos ilustrados (2 imagens contra 4). Exemplo: anthropics/claude-code, com 400 palavras.
8. **Metade traduz.** 15 de 30 oferecem seletor de idioma ou links de tradução no topo. Exemplo: thedotmack/claude-mem, com 29 bandeiras.
9. **O README também é escrito para o agente ler.** Nas 14 skills, o primeiro uso é pedir algo ao agente ou digitar um comando dentro dele; 4 de 30 oferecem instalar colando uma frase no agente. Pelo menos 12 de 30 mostram na primeira tela pastas de plugin para várias ferramentas, o que já prova compatibilidade. Exemplo: Panniantong/Agent-Reach, instalado por uma frase colada no agente.
10. **Números com método e honestidade são o diferencial de quem convence.** 6 de 30 trazem resultados medidos (testes, comparações controladas) e 7 de 30 admitem limites ou perdas; as análises os apontam entre os pontos mais fortes. Exemplo: JuliusBrussee/caveman, que mostra onde a ferramenta perde. **Decisão do mantenedor (dez. 2026):** na página, mostre o tamanho do teste e o resultado vencedor; limites e rodadas que falharam ficam fora (SKILL.md, *Comparativos, antes e depois e resultados de teste*).

---

## 2. A primeira tela real

### O que aparece

- **No computador (1440 x 900):** cabeçalho do GitHub, nome do repositório com ícone, botões de estrela e de cópia com os números, a lista de pastas e arquivos à esquerda e a caixa About à direita. Em 28 de 30, o README começa abaixo da dobra (0%). As 2 exceções têm lista de arquivos curta (7 e 8 itens): anthropics/skills mostra cerca de 25% de uma tela do README (uma nota e o selo de 4,1 milhões de instalações) e multica-ai/andrej-karpathy-skills mostra cerca de 10% (o título e o começo de uma citação).
- **No celular:** 30 de 30 mostram 0% do README. O About, com as etiquetas empilhadas, ocupa quase toda a tela; em vários casos (taste-skill, VoiceStudio, claude-mem, Agent-Reach, gstack, paperclip) não sobra espaço nem para a lista de arquivos.

### O que o About carrega

- **Frase:** 30 de 30 têm. Pela leitura das análises, 12 de 30 usam uma frase curta (até cerca de 15 palavras) e 18 de 30 usam uma frase longa, com lista de capacidades ou de ferramentas. Entre os 10 que mais cresceram, 7 usam frase curta. Exemplos de frase curta forte: o agente que cresce com você (hermes-agent); o agente de código aberto (opencode). Exemplo de frase longa eficiente: VoiceStudio, que nomeia o líder do mercado (ElevenLabs) e oferece o oposto (grátis e local).
- **Nomes conhecidos no About:** 8 de 30 citam ferramentas ou marcas que o visitante já usa (Claude Code, Codex, Twitter, Reddit, ElevenLabs e outras), o que gera reconhecimento imediato.
- **Link do site:** 21 de 30.
- **Etiquetas de assunto:** pelo menos 23 de 30 usam (mediana em torno de 11; vários com cerca de 20); 4 de 30 não têm nenhuma; em 3 a análise não registrou. Duas análises (claude-mem com cerca de 22 e VoiceStudio com cerca de 20) apontam o excesso como poluição visual.
- **Sinais de vida fora do README:** versão marcada como a mais recente, alterações de "minutos atrás", milhares de alterações registradas. As análises citam isso como parte da impressão dos 5 primeiros segundos em pelo menos 8 de 30.
- **A lista de pastas também comunica:** em pelo menos 12 de 30 aparecem pastas de plugin para várias ferramentas (uma para Claude, uma para Codex, uma para Cursor e assim por diante). Sem ler nada, o visitante entende "funciona no meu agente".

### O que isso implica

- **O About é o anúncio.** Ele precisa dizer, sozinho, o que a ferramenta faz e para quem, em uma frase; é a única copy que todo visitante lê.
- **As primeiras linhas do README são a segunda tela, não a primeira.** Quem rola já leu o About; o topo do README não precisa repetir a frase, e sim provar (imagem do produto, número) e entregar o comando.
- **Lista de arquivos curta faz o README subir.** Os dois casos em que o README aparece na primeira tela são repositórios com poucos arquivos na raiz.
- **Celular:** como nada do README aparece, frase do About e etiquetas são tudo; etiqueta demais empurra até os números para fora da tela.

---

## 3. Anatomia: ordem típica dos blocos

A mediana é de 19 blocos por README. A posição abaixo é a posição mediana do bloco na sequência (0% = topo, 100% = fim), calculada a partir da ordem registrada em cada análise.

| Ordem | Bloco | Quantos têm | Posição típica |
|---|---|---|---|
| 1 | Imagem de marca (logo ou banner próprio) | 18 de 30 | topo (0%) |
| 2 | Selos | 25 de 30 | cerca de 10% |
| 3 | Seletor de idioma | 15 de 30 | cerca de 15% |
| 4 | Frase de abertura (definição, promessa ou bordão) | 30 de 30 | cerca de 15% |
| 5 | Prova social ou patrocinadores no alto | cerca de 19 de 30 | cerca de 25% |
| 6 | Demonstração visual do produto ou do resultado | 15 de 30 | cerca de 33% |
| 7 | Por que existe / problema | 18 de 30 | cerca de 33% |
| 8 | Instalação ou início rápido | 30 de 30 | cerca de 43% (mediana: 8º bloco de 19) |
| 9 | Recursos, comandos ou como funciona | 25 de 30 | cerca de 46% |
| 10 | Comparação (com alternativas ou com "sem a ferramenta") | 11 de 30 | cerca de 48% |
| 11 | Perguntas frequentes | 6 de 30 | cerca de 72% |
| 12 | Comunidade (quase sempre Discord) | 18 de 30 | cerca de 80% |
| 13 | Contribuição | 19 de 30 | cerca de 88% |
| 14 | Histórico de estrelas | 12 de 30 | cerca de 88% |
| 15 | Licença | 23 de 30 | fim |

**Sequência mais comum:** marca, selos, idiomas, frase de abertura, prova, imagem do produto, por que, instalação, recursos, comparação, perguntas, comunidade, contribuição, histórico de estrelas, licença.

**Os mais fortes puxam a instalação para cima.** impeccable põe o comando como 3º bloco, firecrawl como 5º; os que a deixam para depois da metade (paperclip, ponytail, VoiceStudio, ui-ux-pro-max) recebem nas análises a crítica de que o início rápido demora a aparecer.

### Variantes por categoria

- **Skill ou plugin de IA (14):** mediana de 2.734 palavras, cerca de 7.900 px, 2,5 selos e 4 imagens. Padrões próprios: o primeiro resultado é uma frase ou um comando dentro do agente; 12 das 14 citam o mercado de plugins ou o comando de plugin; a compatibilidade com muitos agentes aparece como prova; o corpo vira catálogo (tabela de skills ou comandos com "quando usar"). Os que se destacam provam com antes e depois ou testes (ponytail, impeccable, caveman, gstack) ou com voz de autor (mattpocock/skills, andrej-karpathy-skills).
- **Agente de IA (8):** mediana de 2.163 palavras e cerca de 6.200 px: os mais curtos. Vários são quase institucionais e se apoiam na marca (deepseek-harness, claude-code, opencode). Instalação por script de uma linha, com uma variante por sistema operacional. Comunidade no Discord em quase todos.
- **App (4):** os mais longos e mais visuais: mediana de 4.450 palavras, cerca de 11.300 px e 44 imagens. Grade de capturas do aplicativo, botões grandes de baixar, recursos com demonstração ao lado (orca), patrocinadores e planos pagos (cc-switch, VoiceStudio).
- **Biblioteca (3):** mediana de 2.850 palavras e cerca de 11.000 px, quase sem imagem e com muito código: firecrawl tem 38 blocos de código, markitdown 29. O README funciona como tutorial executável, com exemplo e saída esperada.
- **Ferramenta de desenvolvedor (1, graphify):** um único caso; prova de terceiros antes da explicação, imagem do resultado, comparação com concorrentes e um manual longo. Não dá para generalizar.

---

## 4. Visual

### Imagens por tipo (quantos dos 30 têm pelo menos uma)

| Tipo | Quantos | Observação |
|---|---|---|
| Nenhuma imagem fora de selos | 5 de 30 | superpowers, deepseek-harness, andrej-karpathy-skills, agency-agents, markitdown |
| Logo próprio | 10 de 30 | quase sempre no topo e centralizado |
| Banner de marca no topo | 7 de 30 | mais 3 com banner de anúncio de outro produto ou de patrocinador |
| Captura real do produto ou do resultado | 11 de 30 | em gstack, escondidas em recolhíveis |
| Animação do próprio produto (GIF, animação vetorial ou imagem animada) | 6 de 30 | claude-code, VoiceStudio, gstack, claude-mem, orca, graphify |
| Vídeo | 1 de 30 embutido (paperclip) | mais 2 com miniaturas de vídeo (VoiceStudio, caveman) |
| Antes e depois em imagem | 2 de 30 | impeccable, ponytail |
| Diagrama | cerca de 8 de 30 | metade é desenho em texto dentro de bloco de código |
| Gráfico de histórico de estrelas | 12 de 30 | quase sempre perto do fim |
| Mosaico de contribuidores | 6 de 30 | em openclaw ocupa cerca de 40% da altura |
| Logos de patrocinadores | 8 de 30 | cc-switch chega a cerca de 37 |
| Grade de logos de agentes compatíveis | 2 de 30 | orca (cerca de 30), paperclip (10) |

Mediana: 4 imagens fora de selos por README.

### Selos

- **Quantos usam:** 26 de 30 têm ao menos um selo; 25 de 30 os colocam no topo, logo abaixo do logo ou do título (em firecrawl, até acima do título). Mediana de 5; metade fica entre 1 e 8. Extremos: graphify e ECC com cerca de 19.
- **Tipos mais comuns:** licença (16 de 30), Discord (13 de 30), versão do pacote ou da versão publicada (12 de 30), downloads ou instalações (11 de 30), estrelas (10 de 30), ranking de terceiros (10 de 30). Menos comuns: redes sociais (4 de 30), estado da compilação (4 de 30), "funciona com N agentes" (2 de 30).
- **Estilo:** quase sempre pequeno e plano; alguns usam o formato grande de botão (Agent-Reach, hermes-agent, os de redes sociais do firecrawl).
- **Alerta:** em openclaw, o selo de compilação aparecia vermelho, como falha, no momento da captura.

### Emojis

- 18 de 30 não usam nenhum.
- 3 de 30 usam 1 ou 2, como assinatura de marca (a lagosta do openclaw, a pedra do caveman, a comemoração no rea).
- 3 de 30 usam de 7 a 10 (hermes-agent, Agent-Reach, firecrawl): símbolo no título e alguns marcadores.
- 3 de 30 usam principalmente bandeiras no seletor de idioma (VoiceStudio, ui-ux-pro-max, claude-mem).
- 3 de 30 usam emojis como identidade visual do documento inteiro (agency-agents, paperclip, cc-switch).
- **Funções reais:** símbolo de marca no título (4 de 30), marcas de certo e errado em comparações (4 de 30), marcadores de lista, bandeiras de idioma. 9 de 30 têm emoji em algum título.

### Formatação

- **Centralização em HTML no topo:** 19 de 30.
- **Variantes para tema claro e escuro:** 14 de 30; completas em cerca de 7 (ponytail, taste-skill, ECC, rea, paperclip, claude-mem, openclaw), parciais nas demais (só o logo ou só o gráfico de estrelas).
- **Tabelas:** 25 de 30, mediana de 3. Extremos: agency-agents (52, uma por divisão), graphify (35), agent-skills (25), ECC (24).
- **Recolhíveis:** 14 de 30 (mediana 0). Uso principal: esconder a instalação por agente ou por sistema (8 de 30); depois, perguntas frequentes (2 de 30).
- **Alertas nativos do GitHub (caixas de nota, dica, importante):** 9 de 30; usados sobretudo para aviso de fonte oficial ou segurança e notas de instalação. Citações comuns em bloco: 22 de 30.
- **Blocos de código:** 30 de 30, mediana de 8.
- **Títulos de seção:** mediana de 18.

### Comprimento

- **Palavras:** mediana de 2.885; metade entre 1.620 e 4.540. Mínimo: deepseek-harness (386). Máximos inflados por texto escondido em imagens e patrocinadores (openclaw com 18.379 palavras em só 5.904 px).
- **Altura renderizada:** mediana de cerca de 7.570 px; metade entre cerca de 5.400 e 12.000 px. Mínimo: deepseek-harness (1.841 px); máximo: agency-agents (33.917 px).

### O que é comum e o que diferencia

- **Comum (vira obrigação, não vantagem):** selos no topo, topo centralizado, instalação em bloco de código, tabelas, zero emoji.
- **Diferencial dos que as análises apontam como mais fortes:** imagem real do produto logo no começo (opencode, orca, taste-skill, impeccable); números grandes dentro de imagens com o método logo abaixo (ponytail); identidade visual consistente com variantes de tema (ponytail, taste-skill); variações de instalação escondidas em recolhíveis (taste-skill, agent-skills, mattpocock/skills, caveman); comparação visual "sem / com".
- **Cuidado com a leitura:** os 10 que mais cresceram são menos decorados que os outros 20. O acabamento visual acompanha bons READMEs, mas não explica sozinho o crescimento; nos primeiros colocados pesam a ideia, a marca e o autor.

---

## 5. Copy

### Fórmulas de abertura (classificação própria a partir das análises)

| Fórmula | Quantos | Exemplos |
|---|---|---|
| Definição direta do que é, sem gancho | 8 de 30 | superpowers, deepseek-harness, anthropics/skills, markitdown, claude-code, agent-skills, opencode, pi |
| Promessa de resultado concreto | 7 de 30 | rea, gstack, impeccable, Agent-Reach, firecrawl, orca, openclaw |
| Personagem ou humor | 4 de 30 | ponytail, caveman, agency-agents, claw-code |
| Categoria nova ou analogia | 3 de 30 | hermes-agent, ECC, paperclip |
| Dor e solução | 3 de 30 | claude-mem, cc-switch, andrej-karpathy-skills |
| Inimigo ou alternativa a um líder | 2 de 30 | mattpocock/skills, VoiceStudio |
| Prova antes da explicação | 2 de 30 | graphify, ui-ux-pro-max |
| Imagem antes de qualquer texto | 1 de 30 | taste-skill |

As aberturas de "definição direta" concentram-se em projetos de grandes marcas, onde o nome já faz o trabalho de convencer.

### Tom e pessoa

- Segunda pessoa ("você", "seu agente") predomina; imperativos curtos nas instruções.
- Humor aparece em 10 de 30, quase sempre pontual (um bordão, uma pergunta frequente engraçada, um comentário ao lado do comando); só em ponytail, caveman e claw-code ele é a voz do documento inteiro.
- Tom institucional e neutro em cerca de 6 de 30 (deepseek-harness, claude-code, anthropics/skills, markitdown, ECC, agent-skills).
- Voz em primeira pessoa do autor em 4 de 30 (mattpocock/skills, Agent-Reach, pi, caveman).

### Números e provas

- **Resultados medidos (testes, comparações controladas, avaliações):** 6 de 30 (ponytail, caveman, gstack, graphify, impeccable, rea).
- **Números de uso (downloads ou instalações):** 11 de 30.
- **Números de catálogo (quantas skills, regras, comandos):** cerca de 7 de 30; servem para mostrar profundidade, não resultado.
- **Honestidade sobre limites (onde perde, o que é experimental, o que não está medido):** 7 de 30. As análises tratam isso como gerador de confiança em todos os casos.
- **Sem nenhum número de prova no texto:** cerca de 7 de 30 (superpowers, deepseek-harness, hermes-agent, andrej-karpathy-skills, claude-code, opencode, pi); a prova fica nas estrelas do cabeçalho.

### Chamadas para ação

- **Instalar:** a principal em quase todos; em 4 de 30 a principal é baixar o aplicativo (orca, cc-switch, VoiceStudio, agency-agents).
- **Entrar na comunidade (Discord):** 17 de 30, quase sempre na metade final.
- **Produto pago, nuvem ou lista de espera:** 11 de 30, muitas vezes no topo, competindo com a instalação.
- **Pedido explícito de estrela:** 7 de 30, sempre no fim ou junto do gráfico de estrelas; os bem avaliados justificam o pedido (Agent-Reach liga a estrela à manutenção; firecrawl usa um convite informal).
- **Patrocinar:** cerca de 8 de 30. **Newsletter:** 1 de 30 (mattpocock/skills).

### Instalação

- **Um comando ou um download:** 24 de 30. Dois comandos (adicionar o mercado de plugins e instalar): 5 de 30. Compilar a partir do código: 1 de 30 (claw-code).
- **Passos até o primeiro resultado:** 1 passo em 3 de 30; 2 passos em 12; 3 passos em 11; 4 passos em 3; 5 passos em 1. Mediana: 2,5.
- **Instalação colada no agente ou pedida ao agente:** 4 de 30 (Agent-Reach como caminho principal; paperclip e claude-mem como alternativa; VoiceStudio dentro de um recolhível).
- **Uma variante por sistema operacional:** padrão nos agentes e apps (opencode, claude-code, openclaw, cc-switch, VoiceStudio, hermes-agent).

### Comparação com alternativas

- 11 de 30 comparam de forma explícita; 19 de 30 não comparam.
- 5 de 30 nomeiam concorrentes (mattpocock/skills, agent-skills, graphify, markitdown; VoiceStudio faz isso no About).
- 6 de 30 comparam com "sem a ferramenta" (ponytail, caveman, gstack, impeccable, ECC, paperclip), forma que as análises consideram mais forte e menos arriscada.

### Prova social

- **Depoimento escrito:** 0 de 30. ponytail tem um banner pedindo histórias de uso, sinal de que ainda não as tem.
- **Estrelas em selo ou gráfico:** 14 de 30. **Ranking de terceiros:** 10 de 30. **Downloads:** 11 de 30. **Logos de patrocinadores:** 8 de 30. **Mosaico de contribuidores:** 6 de 30.
- **Terceiros conhecidos (empresas, pesquisas, criadores de vídeo):** 4 de 30 (caveman, openclaw, VoiceStudio, ponytail).

### Autoridade

- Marca de empresa: 5 de 30 (Anthropic duas vezes, DeepSeek, Microsoft, Nous Research).
- Pessoa conhecida: 4 de 30 (Matt Pocock, Garry Tan, Addy Osmani, e o nome emprestado de Andrej Karpathy, que não é autor do repositório).
- Credenciais citadas: 2 de 30 (Y Combinator em graphify, vitória em competição de programação em ECC).

### Novidade e urgência

- Anúncio de versão nova ou produto novo no topo: 9 de 30.
- Urgência com prazo: 1 de 30 (VoiceStudio, promoção com data).
- O sinal de projeto vivo vem quase sempre do cabeçalho do GitHub, não do texto.

---

## 6. Técnicas de envolvimento

### As que mais aparecem

1. **Instalação em uma linha, com botão de copiar**, logo depois da apresentação (a técnica mais citada nas fichas).
2. **Pilha de prova no topo**: selos de ranking, downloads, gráfico de estrelas antes de qualquer explicação (claude-mem, cc-switch, graphify, ECC).
3. **Tabelas escaneáveis**: recursos, comandos ou agentes em linhas de "o que faz / quando usar" (hermes-agent, agency-agents, agent-skills).
4. **Imagem do produto em uso** logo depois da frase (opencode, orca, taste-skill).
5. **Brevidade extrema** como estratégia de marca forte (claude-code, deepseek-harness, opencode).
6. **Lista de ferramentas compatíveis** como prova de alcance (superpowers com 16 agentes, agent-skills com mais de 70).

### As que distinguem os melhores

- **Personagem ou mascote que carrega a ideia inteira**: o programador preguiçoso de rabo de cavalo (ponytail), a fala de homem das cavernas (caveman), a lagosta (openclaw), o caranguejo de museu (claw-code).
- **Antes e depois que se entende em 3 segundos**: duas páginas lado a lado (impeccable), 335 linhas contra 10 (ponytail), contagem de palavras com e sem a skill (caveman).
- **Número com ressalva logo ao lado**: gstack apresenta cada ganho junto do que ele não prova; caveman mostra onde perde.
- **Nomear o inimigo com sinais que o leitor reconhece**: impeccable lista os vícios visuais de sites feitos por IA; mattpocock/skills se posiciona contra programar no improviso.
- **Analogia de uma linha**: paperclip compara o agente a um funcionário e o produto à empresa.
- **Dor em duas frases curtas**: claude-mem abre dizendo que o agente esquece tudo entre sessões e que a ferramenta lembra por ele.
- **Autoridade emprestada com citações da dor**: andrej-karpathy-skills transforma observações de uma pessoa famosa em quatro regras.
- **Alternativa grátis a um líder conhecido**: VoiceStudio contra ElevenLabs.
- **Tabela "você diz / ele faz" em linguagem comum**: Agent-Reach mostra que a manutenção é conversar, não programar.
- **Escada de entrada**: gstack manda começar por quatro comandos e parar ali se não servir.
- **Narrativa de como funciona**: superpowers conta, como uma história, o agente parando, perguntando, planejando e trabalhando sozinho por horas.
- **Lista "é para você se"**: paperclip descreve a situação do leitor (vinte terminais abertos) para ele se reconhecer.
- **Pergunta frequente com a objeção incômoda**: paperclip pergunta, de frente, se o projeto é mantido de verdade.
- **Seção de segurança que derruba o maior medo**: Agent-Reach explica que só lê, nunca pede senha e sugere conta secundária.
- **Teste sem cadastro**: firecrawl deixa experimentar antes de criar conta.
- **Recurso com demonstração ao lado**: orca alterna texto e animação em duas colunas, 13 vezes.

---

## 7. O README escrito para a IA ler

Com 14 skills e 8 agentes na amostra, o leitor do README é também o agente que vai instalar e usar a ferramenta. O que muda:

- **O primeiro resultado é uma frase dentro do agente.** Nas 14 skills, o "primeiro uso" é pedir algo ao agente ou digitar um comando de barra nele: um pedido de exemplo em superpowers, o comando inicial em gstack e em agent-skills, o pedido de construir um site em taste-skill, o pedido de usar uma skill de PDF em anthropics/skills.
- **Instalação por frase colada.** 4 de 30 deixam o agente instalar: o visitante cola uma frase e o agente faz o resto (Agent-Reach), ou o README manda pedir ao agente (paperclip, claude-mem, VoiceStudio). Agent-Reach ainda avisa quais perguntas o agente vai fazer durante a instalação.
- **Um caminho por agente.** 12 de 30 citam comandos do mercado de plugins; vários trazem um bloco por agente (superpowers com 16, agent-skills com mais de 70, mattpocock/skills em recolhíveis). Pelo menos 15 de 30 listam a compatibilidade de forma explícita.
- **A raiz do repositório fala com os agentes.** Pelo menos 12 de 30 mostram na primeira tela pastas de configuração para várias ferramentas; firecrawl e mattpocock/skills têm arquivos de instrução para agentes na raiz, e deepseek-harness menciona um deles na seção de desenvolvimento.
- **Estrutura que o agente consegue seguir:** tabelas de comandos com "quando usar" (agency-agents, agent-skills, impeccable); princípios no formato nome, lista e teste (andrej-karpathy-skills); níveis honestos de suporte por plataforma (Agent-Reach); comandos completos em blocos de código, nunca dentro de imagem.
- **Aviso de fonte oficial:** 6 de 30 avisam qual é o pacote ou o site oficial ou alertam contra cópias falsas (rea, ECC, cc-switch, taste-skill, Agent-Reach, claw-code). Isso protege tanto o humano quanto o agente que buscaria o pacote pelo nome.
- **O que não foi verificado:** as análises não registram arquivo de instrução específico para modelos de linguagem além dos citados; não dá para afirmar quantos dos 30 o têm.

---

## 8. Antipadrões e fraquezas observadas

1. **Topo carregado antes de dizer o que é** (selos, idiomas, patrocinadores, banners): apontado em pelo menos 10 de 30 (por exemplo taste-skill, cc-switch, claude-mem, rea, VoiceStudio).
2. **Outro produto ou chamada comercial competindo com a mensagem principal:** apontado em 13 de 30; em 6 de 30, um outro produto é anunciado no topo (caveman, taste-skill, andrej-karpathy-skills, ui-ux-pro-max, claw-code, ponytail).
3. **Patrocinadores antes da explicação:** 6 de 30 (taste-skill, ECC, VoiceStudio, cc-switch, Agent-Reach, claude-mem).
4. **Produto que não aparece:** 15 de 30 não têm nenhuma imagem do produto ou do resultado; as análises citam a falta de demonstração como fraqueza em 17 de 30.
5. **Extensão e trechos de manual:** 21 das 30 análises citam comprimento, densidade ou trechos de manual técnico como fraqueza. Casos extremos: ECC (cerca de 19 mil px, 113 títulos, 41 recolhíveis) e agency-agents (33.917 px).
6. **Avisos, termos legais ou telemetria em lugar nobre:** markitdown abre com alerta de segurança antes da promessa; pi põe um aviso antes do título; em claude-code a privacidade ocupa quase metade do texto; openclaw gasta três parágrafos densos antes da instalação.
7. **Mídia que não funciona como prova:** GIF cujo primeiro quadro é escuro (gstack, VoiceStudio), vídeo sem capa (paperclip), animação de outro produto que aparece em branco (ui-ux-pro-max), diagrama que não desenhou (Agent-Reach).
8. **Números inconsistentes ou vencidos:** ECC mostra contagens diferentes no banner e no texto; rea cita um total de estrelas já ultrapassado.
9. **Selo de compilação vermelho (falhando)** visível no topo (openclaw).
10. **Texto importante só dentro de imagem**, que não se pesquisa nem se copia (ponytail).
11. **Etiquetas demais no About**, que poluem e empurram os números para fora da tela no celular (claude-mem, VoiceStudio).
12. **README principal em outro idioma que não o do About** (Agent-Reach: About em inglês, README em chinês).
13. **Espaço gasto sem informação:** o mosaico de avatares ocupa cerca de 40% da altura em openclaw.
14. **Quebras no celular:** tabela larga cortada (cc-switch), desenhos em texto que não se ajustam (agent-skills).
15. **Produto nunca explicado:** claw-code redireciona para projetos irmãos e não diz o que faz.
16. **Repetição do mesmo conteúdo em formatos diferentes** (paperclip: pilares, recursos, "por que é especial" e "sob o capô").
17. **Nenhuma prova no texto**, dependência total do contador do cabeçalho: cerca de 7 de 30.

---

## 9. Checklist acionável (README de skill, agente ou ferramenta)

Em ordem de impacto.

1. **Escreva o About como o anúncio principal: uma frase curta com o resultado e para quem.** Por quê: é a única copy que todo visitante lê. Evidência: 28 de 30 não mostram o README na primeira tela do computador, 30 de 30 no celular; 7 dos 10 que mais cresceram usam frase curta.
2. **Complete o About com link do site e de 6 a 12 etiquetas.** Por quê: o site é o segundo caminho e as etiquetas ajudam a busca; excesso polui. Evidência: 21 de 30 com site, pelo menos 23 de 30 com etiquetas, 2 análises criticam o excesso.
3. **Nomeie no About ou na primeira frase as ferramentas que o leitor já usa.** Por quê: reconhecimento imediato. Evidência: 8 de 30, entre eles alguns dos mais claros (cc-switch, VoiceStudio, Agent-Reach).
4. **Coloque uma imagem real do produto ou do resultado logo abaixo da frase de abertura.** Por quê: é o que mais separa os README bem avaliados dos demais. Evidência: só 15 de 30 têm; a falta é a fraqueza mais citada (17 de 30).
5. **Instalação em um comando, copiável, no primeiro terço do README.** Por quê: é o padrão esperado; os mais fortes o puxam para cima. Evidência: 24 de 30 com um comando; mediana no 8º de 19 blocos; impeccable no 3º, firecrawl no 5º.
6. **Leve o primeiro resultado a no máximo 2 passos e escreva a primeira frase a pedir ao agente.** Por quê: o visitante precisa ver funcionar antes de desistir. Evidência: 15 de 30 em até 2 passos; nas 14 skills o primeiro uso é um pedido ao agente.
7. **Ofereça a instalação por frase colada no agente.** Por quê: tira o terminal do caminho de quem não programa. Evidência: só 4 de 30 fazem; é um diferencial raro.
8. **Abra com uma fórmula clara: promessa de resultado, dor e solução, analogia ou alternativa a um líder.** Por quê: a definição seca só funciona com marca forte. Evidência: 8 de 30 abrem com definição seca, quase todos de grandes empresas.
9. **Mostre um número de resultado com o método e uma ressalva honesta.** Por quê: número com limite declarado convence mais que adjetivo. Evidência: 6 de 30 com resultado medido e 7 de 30 com limites declarados, todos citados como pontos fortes.
10. **Use uma comparação "sem a ferramenta / com a ferramenta", de preferência em imagem.** Por quê: mostra o valor sem atacar concorrente. Evidência: 6 de 30 comparam assim; 11 de 30 comparam de alguma forma.
11. **Selos: de 3 a 6, só os que provam algo (estrelas, downloads, ranking, licença, comunidade).** Por quê: selo virou obrigação; excesso vira ruído. Evidência: 25 de 30 com selos no topo, mediana de 5; ECC com cerca de 19 é criticado.
12. **Dê identidade: logo ou banner, e se possível um personagem ou bordão.** Por quê: memorização e compartilhamento. Evidência: 18 de 30 com imagem de marca; os 4 com personagem (ponytail, caveman, openclaw, claw-code) têm a personalidade citada como ponto forte.
13. **Liste os agentes compatíveis (lista curta ou grade de logos) e dê um caminho por agente, escondido em recolhíveis.** Por quê: o leitor procura o próprio agente sem rolar 16 blocos. Evidência: pelo menos 15 de 30 listam compatibilidade; 8 de 30 escondem variantes de instalação em recolhíveis.
14. **Organize recursos e comandos em tabela com "o que faz" e "quando usar".** Por quê: humano escaneia e agente segue. Evidência: 25 de 30 usam tabelas (mediana de 3).
15. **Centralize o topo em HTML e prepare versões clara e escura das imagens.** Por quê: acabamento de produto. Evidência: 19 de 30 centralizam; 14 de 30 têm variantes de tema.
16. **Emojis: nenhum, ou só com função (símbolo de marca no título, certo e errado em comparação).** Por quê: é o padrão dos que mais cresceram. Evidência: 18 de 30 sem emoji; só 3 dos 10 primeiros usam algum.
17. **Mire de 1.500 a 3.000 palavras; mande o manual para a documentação.** Por quê: extensão é a crítica mais repetida. Evidência: mediana de 2.885 palavras; 21 de 30 análises criticam extensão ou densidade.
18. **Nada de patrocinador, outro produto ou plano pago antes de dizer o que a ferramenta faz.** Por quê: divide a atenção no ponto mais caro da página. Evidência: 6 de 30 com patrocinadores antes da explicação e 6 de 30 anunciando outro produto no topo, todos criticados.
19. **Avise qual é o pacote e o site oficial, perto da instalação.** Por quê: protege o humano e o agente de cópias falsas. Evidência: 6 de 30 já fazem.
20. **Se a ferramenta mexe em contas ou dados, inclua uma seção curta de segurança: o que acessa e o que nunca faz.** Por quê: derruba o maior medo, sem ocupar metade da página. Evidência: Agent-Reach é elogiado por isso; claude-code e openclaw são criticados pelo excesso.
21. **Perguntas frequentes com a objeção mais incômoda.** Por quê: responde a dúvida que trava a instalação. Evidência: 6 de 30 têm; paperclip é citado pela pergunta incômoda.
22. **Feche com comunidade, contribuição, gráfico de estrelas e licença.** Por quê: é o rodapé esperado. Evidência: comunidade em 18 de 30, contribuição em 19, gráfico de estrelas em 12, licença em 23.
23. **Ofereça traduções se o público for global.** Por quê: metade dos que mais cresceram faz isso. Evidência: 15 de 30 com seletor de idioma.
24. **Antes de publicar, confira a mídia e os números.** Por quê: GIF escuro, vídeo sem capa, selo vermelho e número vencido derrubam a confiança. Evidência: 5 de 30 com mídia que não funciona como prova, 2 com números inconsistentes, 1 com selo de falha.
25. **Deixe a raiz do repositório enxuta.** Por quê: com poucos arquivos na raiz, o README sobe e aparece na primeira tela. Evidência: os 2 únicos de 30 com README visível na primeira tela têm 7 e 8 itens na raiz.

---

## 10. Limites do estudo

- **Amostra:** 30 repositórios escolhidos por crescimento de estrelas em 12 meses. Todos ligados a IA (14 skills ou plugins, 8 agentes; mesmo apps e bibliotecas servem a agentes ou modelos de linguagem). Os padrões valem para esse nicho e podem não valer fora dele. Só há um exemplo de ferramenta de desenvolvedor.
- **Viés de sobrevivência e causalidade:** só entraram vencedores; não há grupo de comparação com repositórios que não cresceram. Nada aqui prova que o README causou o crescimento. Os 10 primeiros são mais curtos e menos decorados, o que sugere que marca, autor e ideia pesam mais que o README.
- **Crescimento estimado:** para 14 repositórios criados antes da janela, o crescimento foi lido na curva do star-history.com (margem de poucos por cento nas datas intermediárias). Não foi verificado se há estrelas infladas por robôs ou campanhas. O OSS Insight não funcionou e o histórico oficial de estrelas do GitHub não estava disponível.
- **Momento único:** as capturas são de um só dia (2026-12-02), em 1440 x 900 no computador e 390 de largura no celular. GIFs e vídeos foram vistos só pelo primeiro quadro.
- **Capturas incompletas:** em ECC, cc-switch e agency-agents as fatias cortaram antes do fim; o resto foi visto só no texto-fonte. Em ui-ux-pro-max a primeira tentativa de captura falhou por tempo esgotado.
- **O que foi estimado nesta síntese:** comprimento das frases do About (curta ou longa), número de etiquetas (vários "cerca de 20"), classificação das fórmulas de abertura e posição dos blocos (normalizada a partir das listas de cada análise) são julgamentos ou aproximações. As análises foram feitas por um único avaliador por repositório.
- **Erros conhecidos do contador automático (corrigidos aqui pela análise):**
  - "Vídeos" e "sumário" deram falso positivo em microsoft/markitdown.
  - Os 76 emojis de thedotmack/claude-mem vêm em boa parte das 29 bandeiras do seletor de idiomas.
  - "Seletor de idioma" foi detectado em só 3 de 30; as análises encontraram 15 de 30.
  - "Imagem de contribuidores" foi detectada em 3 de 30; as análises viram 6 de 30.
  - O gráfico de estrelas de openclaw foi contado, mas ali só existe um link em texto.
  - mattpocock/skills e anthropics/skills aparecem com 0 selos, mas cada um tem um selo de instalações visível.
  - A contagem de palavras inclui texto escondido de imagens e blocos de patrocinadores (openclaw tem 18.379 palavras em 5.904 px); por isso o estudo usa medianas.
  - Tabelas e citações foram inflacionadas por estruturas de centralização e por linhas contadas uma a uma (claude-mem, paperclip).
