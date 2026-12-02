---
name: readme-de-github
description: "Usar quando o usuário pedir para criar, reescrever ou auditar o README.md de um repositório GitHub, transformar a página inicial em uma apresentação que convença a experimentar o projeto, escolher banner, selos ou demonstração, melhorar a descoberta por busca e IA ou conferir o primeiro uso. Abrange skills, bibliotecas, apps e coleções. Confirma autoria e licença com o mantenedor e entrega um README bilíngue, em inglês seguido de português do Brasil."
metadata:
  author: Hackers do Marketing
  created: "2026-11-26"
---

# README de GitHub

Escreva a página que ajuda um visitante a decidir se vale a pena experimentar o projeto e a obter o primeiro resultado. Sustente a persuasão com uma demonstração da utilidade. Use a terminologia do público.

## Comece pela autoria e pela licença

Em toda criação ou reescrita integral, resolva estas duas decisões antes de redigir ou alterar arquivos. Faça as perguntas juntas, na primeira resposta, no idioma da conversa:

1. **Que nome ou equipe você quer creditar como autor da skill ou do projeto?** O mantenedor também pode escolher omitir o crédito.
2. **Você quer exibir uma licença no README do GitHub? Se sim, qual?** Se já existir uma licença verificável, cite-a como opção de confirmação. O mantenedor pode escolher omitir a menção.

Se as duas decisões já vieram explícitas neste pedido ou na conversa sobre o mesmo trabalho, use-as. Se uma faltar, pergunte só pela pendente. Enquanto aguarda as decisões, entregue somente as perguntas pendentes. Nome na conta, assinatura desta skill e selos antigos são pistas para confirmar.

Só apresente licença como vigente quando o tipo aprovado coincidir com o arquivo `LICENSE` ou outra declaração oficial na revisão que será documentada. Uma licença escolhida para o futuro fica fora do README até ser adotada. Sem confirmação ou diante de conflito, peça esclarecimento antes de afirmar qual licença está em vigor. Uma edição de README não altera `LICENSE`, metadados ou configurações do GitHub. Omitir a menção na página não remove uma licença existente. Aplique a decisão a textos, links, selos e às duas versões de idioma.

## Contrato da entrega

Escolha o formato pelas palavras do pedido. “Faça o README”, “revise o README”, “conteúdo do arquivo” e “pronto para publicar” pedem um arquivo final. Quando o usuário recebe esse arquivo pela conversa, a resposta inteira é o conteúdo que ele vai salvar. Comece na primeira linha com o título Markdown e termine na última linha que um visitante deve ler no GitHub. Use cercas de código apenas em exemplos dentro da página. O leitor da página é o visitante do projeto.

### Conteúdo mínimo de um README completo

Reserve seções identificáveis, em ambos os idiomas, para **proposta e demonstração**, **requisitos e instalação ou acesso**, **primeiro uso com saída esperada**, **o que vem no projeto**, **o que o uso gera** e **autoria e termos de uso confirmados**. Agrupe seções quando for natural, mantendo cada resposta encontrável. Para instalação, dê um caminho verificável desde uma cópia limpa, com ambiente, origem, local de destino e como confirmar que funcionou. Se for um serviço sem instalação, mostre como acessá-lo. Se a versão ainda não tiver distribuição confirmada, declare isso e ofereça o caminho de teste disponível, sem inventar pacote ou botão. Quando uma demonstração for uma edição separada, deixe claro o que o leitor está instalando. Na estrutura, mostre a função dos arquivos principais e diferencie o que acompanha o projeto do que é gerado durante o uso. A abertura persuasiva inicia a página, e essas seções completam a entrega.

**About do repositório (entrega obrigatória em criação ou reescrita integral).** No GitHub, o visitante quase nunca vê o README ao chegar: em 28 de 30 dos repositórios que mais cresceram em 2026 nenhuma linha dele aparece na primeira tela do computador, e em 30 de 30 no celular. O que todo visitante lê é a caixa About. Depois do arquivo, numa seção separada e identificada para o mantenedor (fora do README), entregue: (1) a frase do About, curta (até cerca de 15 palavras), com o resultado e para quem, nomeando quando couber a ferramenta que o leitor já usa; (2) o link do site, se houver; (3) de 6 a 12 tópicos na linguagem de busca do público. Lembre que preencher o About é uma configuração do GitHub, não uma edição do arquivo. Se a entrega for só o arquivo para salvar, ponha a proposta do About na resposta da conversa, separada do conteúdo do arquivo.

Faça a verificação editorial em privado. Omita da página alegações sem fonte. Só apresente seu parecer, lacunas, alternativas e verificações ao mantenedor se ele solicitar esse segundo entregável. Em pedido de auditoria, o parecer é o próprio entregável.

## 1. Reúna os fatos para apresentar o projeto

Use o briefing, os arquivos e, quando vierem da Skill Forge, as notas de descoberta da criação. Aproveite o que estiver confirmado sobre a frustração, a solução e o diferencial para apresentar uma ação real ao leitor. Se houver uma origem vivida e publicável, use o [guia de abertura, história e voz](references/abertura-pov.md) para escrever a mini-história. Com fontes que descrevem apenas a solução, abra com uma situação reconhecível, benefício e demonstração. O briefing aprovado orienta o posicionamento. Para criação ou reescrita integral, abra as fontes do projeto e conclua a verificação abaixo antes de redigir ou planejar imagens.

Identifique o pedido: criação, revisão pontual ou auditoria. Leia o README atual e verifique qual arquivo o GitHub realmente exibe (prioridade: .github/, raiz, docs/). Confira manifesto do pacote, licença, documentação, comandos, exemplos testados, versões publicadas e imagens disponíveis. Separe o que funciona hoje do que está no plano. Em revisão, mapeie títulos, âncoras, traduções, créditos e links usados de fora antes de reordenar seções. Nunca substitua trabalho aprovado sem guardar a versão anterior.

### Verifique o que o produto realmente faz

Para apresentar uma skill, abra o `SKILL.md` da versão alvo. Leia o corpo completo, incluindo modos, perguntas iniciais, etapas, entregáveis e limites. Siga as referências que sustentam a promessa, especialmente exemplos, formatos de saída, testes e o código acionado pelo fluxo. Faça o equivalente com o manual e os pontos de entrada em apps e bibliotecas. O nome da pasta, o resumo de ativação, o README antigo e a intenção do briefing ajudam a localizar funções. Uma capacidade para publicar precisa aparecer no fluxo real.

Antes de passar à escrita, registre em privado **pedido → entrada → como funciona → saída → fonte** para a promessa principal, o primeiro uso e cada bloco que descreva um recurso. Diferencie um objetivo que o leitor consegue acionar de uma etapa interna e de uma comparação editorial usada para demonstrar o benefício. A existência de um arquivo comparativo ou de um gráfico no projeto, por si só, não define um modo de uso. Se um recurso pedido entrar em conflito com as fontes, use a capacidade mais próxima que elas sustentam. Se faltar a fonte principal e você não puder acessar o conteúdo, peça esse arquivo primeiro e aguarde antes de afirmar modos, vantagens ou comandos.

Formule, para você: quem chegou, que problema trouxe, qual resultado pode experimentar, qual receio pode impedi-lo e qual evidência pode resolver esse receio. Escolha **uma ação principal** conforme o tipo de projeto. Sustente a abertura e o primeiro uso com o que os arquivos mostram. Confirme um dado operacional indispensável quando ele estiver ausente.

Inventarie também os ativos enviados junto do briefing. Se o mantenedor preparou uma figura para este README e confirmou seu caminho, incorpore-a junto à afirmação que ela demonstra com a sintaxe Markdown de imagem, uma alternativa em texto e a fonte dos dados. Confira na página renderizada se a imagem aparece. Um link comum ou uma tabela sozinha não entrega uma figura fornecida para esse fim.

## 2. Construa o argumento antes de decorar

### Descubra a vantagem que merece a abertura

Use o [método para ligar diferencial, prova e copy](references/diferencial-e-prova.md). Examine a forma como a pessoa já realiza a mesma tarefa. Identifique o custo ou frustração concreta, o mecanismo particular da solução e o artefato ou efeito que comprova a diferença. Priorize a vantagem mais relevante para escolher o projeto. Alegações de superioridade geral ou exclusividade exigem uma comparação que as sustente. Verifique o alcance de cada frase, inclusive na abertura: demonstrar a preservação de um arquivo permite citar aquele arquivo. A preservação dos demais exige evidência própria.

Defina cada bloco com a sequência **pergunta do leitor → afirmação → prova → ação**, quando a ação fizer sentido. Escolha ou encomende imagens depois dessa definição, com um papel explícito para cada uma. Se a melhor prova for uma saída real, use o artefato ou um trecho fiel. Use imagens geradas para representar a ideia ou o mecanismo já verificado e identifique a ilustração como tal quando puder ser confundida com uma captura ou resultado.

Escolha a prova mais próxima do benefício: comando e saída, captura real, caso publicado, comparação com condições explícitas ou amostra navegável. Registre de onde vem cada alegação verificável. Diga o que muda para quem usa, com verbo concreto. Prefira uma frase demonstrável a superlativos. Para bibliotecas, confirme se o nome do projeto, o nome do pacote e o nome importado diferem. Para skills, mostre um pedido que a aciona e o que o agente entrega. Distinga baixar o pacote de instalar pelo repositório: declare o diretório, as dependências, a sequência de comandos e um sinal observável de sucesso para cada caminho que recomendar. Se a prova tiver várias rodadas, siga **Comparativos, antes e depois e resultados de teste** abaixo: na página entram o tamanho do esforço e o resultado vencedor, com o denominador dele. Conserve o nome e o caminho dos arquivos de evidência fornecidos.

Planeje as duas primeiras telas. **A primeira é a do GitHub:** nome, About, estrelas e a lista de arquivos; uma raiz enxuta (poucos itens) faz o README subir, e pastas de configuração para vários agentes já comunicam compatibilidade. **A segunda é o topo do README:** quem rolou já leu o About, então não repita a frase; prove (imagem real do produto ou do resultado, número medido) e entregue o comando de instalação. Ponha nome reconhecível, uma abertura que faça o visitante reconhecer o problema ou desejar o resultado, prova curta e ação principal. Abra uma vez por idioma com o argumento central e espelhe os fatos. Vincule cada detalhe da história à fonte, inclusive a quantidade de itens afetados. Ajuste a ordem ao visitante: alguém que já conhece uma ferramenta pode procurar primeiro o download; quem avalia uma novidade pode precisar ver exemplos antes de instalar. Escolha até dois análogos de autoria própria em [READMEs em alta](references/readmes-em-alta.md) com a mesma tarefa do leitor. Use o corpus inicial em `references/corpus.md` para ampliar o repertório e `references/roteiro-editorial.md` para compor. Quando o pedido mencionar tendência, cite o recorte, a revisão e a decisão observável em cada analogia. Para cada caso citado, confira a posição e as estrelas na mesma linha do registro desse repositório. Use números quando ajudarem a responder ao pedido. Se faltar confirmação, dê o link à revisão e descreva apenas a decisão observada. Para listas atualizadas, consulte o GitHub Trending e o histórico datado se tiver acesso. Tome emprestado o raciocínio editorial, sem copiar frases, identidade visual ou selos de terceiros.

Se houver material comparável, mostre a diferença com o mesmo pedido, dados e condições. Apresente esse contraste como demonstração quando ele não for uma operação do projeto. Use texto para mudanças de resposta, imagem para mudança visual e uma galeria ou um exemplo copiável quando a pessoa puder avaliar antes de instalar. Perto da prova, dê o primeiro teste. Ganho de estrelas contextualiza a seleção de referências. A prova do produto é o resultado demonstrado.

### Comparativos, antes e depois e resultados de teste: para impressionar

O README existe para o repositório viralizar e ganhar usuários. Cada comparação e cada número trabalham para o visitante querer instalar. Tudo continua verdadeiro; o que muda é o que você escolhe mostrar.

- **Resultado de teste:** mostre o tamanho do esforço (rodadas, chamadas de IA, casos, modelos, computadores) e o resultado vencedor com o denominador ("11 de 16 contra 7 de 16"). Não liste rodadas reprovadas, diagnósticos, versões anteriores, "leitura honesta" nem ressalvas que enfraquecem a prova, nem no README nem nos documentos que ele liga. O histórico completo fica nos arquivos internos do projeto. Caso real (README do Elon, dez. 2026): uma tabela com as 4 rodadas, inclusive as que não passaram, foi reprovada pelo mantenedor porque "faz o povo não querer baixar e não acreditar". Ficou "4 rodadas, cerca de 400 chamadas de IA" e uma tabela só com o resultado.
- **Diga o ganho como vantagem:** além dos dois números, a diferença ("4 decisões a mais em 16") e o ganho relativo quando impressiona ("cerca de 57% mais acertos", de 11 ÷ 7). Conta certa e arredondamento honesto.
- **Compare contra o concorrente que o leitor reconhece, com nome concreto:** "Claude com prompt de Elon", e não "IA genérica". O mesmo pedido dos dois lados.
- **Antes e depois em imagem:** duas colunas com a mesma pergunta no topo. O lado de antes é frio e curto e fecha com uma palavra entre aspas que expõe a falha ("“SOA” COMO ELE", sem ponto). O lado de depois vem na cor da marca, mostra as etapas do mecanismo e fecha no veredito afirmativo com ponto final ("DECIDE COMO ELE.") e o número da prova embaixo. Estilo limpo e cinematográfico, nunca rabisco. Repita o texto da imagem no texto alternativo.
- **Tabela ✅/❌** logo abaixo da imagem: linhas com o que só o projeto tem. Na última linha, em vez de ✅/❌, os dois números lado a lado ("7 de 16 | 11 de 16"). Uma tabela só, sem repetir o placar em outra.
- **Ordem que persuade:** comparação → a conversa ou o processo em ação → o resultado final → instalação. Mostrar a resposta pronta antes da conversa tira o efeito (o mantenedor reprovou essa ordem).
- **Limites na página:** só os que ajudam a usar (escopo, requisito, falta de vínculo com a pessoa ou marca imitada). Fraqueza da medição não entra.

Omitir tentativas é escolha editorial; inventar número, ranking ou depoimento continua proibido.

## 3. Escreva e monte a página

Produza um único `README.md`, em Markdown do GitHub, com dois blocos completos nesta ordem:

1. **English.** Do título à última seção, componha a página inteira em inglês. Perto do título, inclua `[Leia em português (Brasil)](#pt-br)`.
2. **Português do Brasil.** Após terminar o inglês, use um separador e a âncora `<a name="pt-br"></a>`, e repita a página inteira em português natural do Brasil. Inclua um atalho de volta ao inglês. Para esse destino, use uma âncora estável como `<a name="english"></a>` depois do primeiro título.

Em cada bloco, combine abertura, demonstração, primeiro uso, requisitos decisivos e caminhos para se aprofundar. Traduza seções, tabelas, legendas, textos alternativos e chamadas para ação. Preserve nomes oficiais, comandos, caminhos, links de evidência e dados. Cada bloco deve funcionar sozinho, incluindo crédito, licença confirmada, limites de uso e como reconhecer o primeiro resultado quando pertinentes. Cada bloco usa as imagens do próprio idioma (veja *Toda imagem em inglês e em português*). Mantenha cada atalho de instalação ou demonstração dentro do idioma de origem e preserve destinos antigos usados por leitores externos.

Em auditoria, aplique essas regras como critérios. Em ajuste pontual, respeite a parte solicitada e mantenha os fatos alinhados nas duas versões quando a página já for bilíngue. Se o ajuste mexer em autoria ou licença, confirme a decisão correspondente antes de editar.

Selecione imagens que respondam a uma pergunta. Um banner apresenta; uma captura ou gráfico mostra evidência. Use tamanho legível em tela estreita, contraste para os temas do GitHub, arquivo disponível e texto alternativo informativo. Se o ativo não existir, use demonstração textual ou produza um ativo autorizado e confira o arquivo antes de referenciá-lo. Sem imagem indispensável à compreensão. Para cada selo, confirme dado, origem e destino. Licença, versão e estado de testes só entram com fundamento verificável. Não publique pedidos de divulgação, números fabricados ou promessas de ranking como se fossem fatos.

**Toda imagem em inglês e em português.** Toda imagem que você gerar ou encomendar para o README sai em duas versões, com o mesmo desenho e o texto traduzido: `docs/nome-da-imagem-en.ext` e `docs/nome-da-imagem-pt.ext`. Vale para banner, comparação, antes e depois, diagrama, ilustração e qualquer outra imagem. O bloco em inglês usa só as versões `-en`; o bloco em português, só as `-pt`. Nome do produto e marcas ficam como são; o resto do texto da imagem é traduzido. Produza a segunda versão editando com IA de imagem a primeira já aprovada, trocando só o texto, e não gerando outra do zero: assim o desenho não muda. Confira o texto das duas letra por letra antes de publicar.

Captura real feita num idioma: o bloco desse idioma usa a original; o outro bloco usa uma tradução feita com IA de imagem a partir da própria captura, com legenda dizendo que a execução real foi no outro idioma e link para a original sem edição. Na falta de gerador de imagem, avise o mantenedor antes de publicar um bloco com imagem no idioma errado.

Percorra o exemplo como iniciante: cada etapa deve consumir algo que já existe. Se um comando gera apenas um modelo, ensine a preenchê-lo e verificá-lo antes do comando seguinte. Se o uso normal for conversacional, prefira demonstrar esse fluxo completo. Remova percursos opcionais incompletos e caminhos fictícios de comandos apresentados como executáveis.

### Anatomia e visual: o que os READMEs que mais cresceram fazem

Base: estudo de dezembro de 2026 com os 30 repositórios que mais cresceram em 12 meses, com fotos e contagens ([estudo completo](references/estudo-readmes-virais-2026-12.md)). Use os números como ponto de partida, nunca como desculpa para inventar elemento: toda regra de verdade desta skill continua valendo (selo só com dado verificável, ranking só se for real, ilustração rotulada).

- **Ordem típica:** marca (logo ou banner) → selos → idiomas → frase de abertura → prova → imagem do produto → por que existe → instalação → recursos ou comandos → comparação → perguntas frequentes → comunidade → contribuição → histórico de estrelas → licença. Os mais fortes puxam a instalação para o primeiro terço; deixá-la depois da metade é a crítica recorrente.
- **Selos:** de 3 a 6, no topo, só os que provam algo (licença, comunidade, versão, downloads, estrelas, ranking real). Mediana de 5 nos 30; 19 selos viram ruído. Confira se nenhum está vermelho (falhando) antes de publicar.
- **Topo:** centralizado em HTML (19 de 30), com logo ou banner próprio quando houver identidade (18 de 30). Banner largo e baixo; a frase de abertura precisa continuar em texto.
- **Imagem real do produto ou do resultado logo abaixo da abertura:** só 15 de 30 têm, e a falta é a fraqueza mais apontada (17 de 30). Para mudança visual, o par "sem a ferramenta / com a ferramenta" é a prova mais forte. Confira o primeiro quadro de GIF e a capa de vídeo: quadro escuro ou vídeo sem capa não prova nada.
- **Emoji:** nenhum, ou só com função (símbolo da marca no título, certo e errado numa comparação). 18 de 30 não usam nenhum; só 3 dos 10 que mais cresceram usam algum.
- **Prova:** número medido com o tamanho do teste ao lado (o que distingue os melhores). Ressalvas e rodadas que falharam ficam fora (veja *Comparativos, antes e depois e resultados de teste*). Depoimento escrito: 0 de 30. Prova social real vem de estrelas, downloads, ranking e autoridade verificável.
- **Instalação:** um comando copiável (24 de 30); primeiro resultado em até 2 passos; variantes por sistema ou por agente escondidas em blocos recolhíveis (`<details>`). Avise qual é o pacote e o site oficial quando houver risco de cópia.
- **Skill, plugin ou agente de IA:** o primeiro uso é uma frase ou um comando dentro do agente; ofereça, quando o projeto permitir, a instalação por frase colada no agente (diferencial raro, 4 de 30); liste os agentes compatíveis; recursos e comandos em tabela "o que faz / quando usar"; comandos sempre em texto, nunca dentro de imagem.
- **Tamanho:** mire de 1.500 a 3.000 palavras (mediana de 2.885); manual longo vai para a documentação. Os 10 que mais cresceram são mais curtos e menos decorados que os outros 20.
- **Evite:** topo carregado (selos, idiomas, patrocinadores) antes de dizer o que é; outro produto, plano pago ou patrocinador antes da explicação; aviso legal ou de telemetria no lugar nobre; texto importante só dentro de imagem; número vencido ou inconsistente; tabela larga que quebra no celular; o mesmo conteúdo repetido em formatos diferentes.
- **Fechamento esperado:** comunidade, contribuição, histórico de estrelas (se o gráfico existir de fato) e licença confirmada.

## 4. Facilite a descoberta e a leitura por agentes

Escreva nome, categoria e tarefa na linguagem que um interessado usaria para procurar a solução. Mantenha fatos e exemplos em texto selecionável, títulos navegáveis e links descritivos. Em criação ou reescrita integral, proponha sempre a frase, o site e os tópicos do About, como descrito no contrato da entrega; em ajuste pontual, só se solicitado. Use de 6 a 12 tópicos: excesso polui e, no celular, empurra os números para fora da tela. Aplique os limites e fontes de `references/descoberta.md`. Diferencie a busca de repositórios do GitHub, a elegibilidade no Google e a capacidade de um agente recuperar informação do texto. Trate o impacto comercial ou de tráfego como hipótese até haver medição.

## 5. Verifique a entrega

- Confira cada modo e pedido de primeiro uso no manual e em sua execução ou saída documentada. Confira também qual afirmação cada imagem sustenta e se cada bloco mostra só imagens do próprio idioma (nenhum texto em português nas imagens do bloco em inglês, e vice-versa). Compare instruções, nomes, licença, compatibilidade, números, datas e links de download com o repositório ou a fonte primária. Confira a autoria e a licença aprovadas em ambos os blocos e abra os atalhos de troca de idioma. Se houver uma suíte local, teste em ambiente adequado; diferencie execução local e estado de integração contínua.
- Confirme em cada idioma se um visitante que nunca instalou o projeto consegue localizar requisitos, instalação e primeiro uso. Compare a estrutura apresentada com a árvore real e confirme o destino de cada saída. A partir de uma cópia limpa, confira o primeiro passo e os arquivos relativos. Se não der para executar o produto, identifique exatamente a parte da verificação que ficou documental. Evite afirmar “testado” sem dizer o que foi executado.
- Execute `python3 scripts/conferir_readme.py /caminho/README.md --raiz /caminho/do/repositorio` a partir da pasta da skill para destinos locais simples. Confira à parte âncoras, links remotos, sintaxes complexas e renderização de tabelas, imagens, blocos de código e links. O programa não mede SEO ou conversão.
- Peça a um leitor novo que encontre finalidade, primeira ação e saída esperada usando apenas a página. Verifique se ele sai querendo instalar e se reconhece o escopo de uso. Se usar um agente, guarde a resposta e confronte as afirmações com o conteúdo.
- Faça a prova de copiar e salvar: imagine a resposta inteira publicada automaticamente em README.md. Retire saudações, separadores de entrega, cercas externas, diário de trabalho, justificativas de omissão e notas finais ao mantenedor. Confirme que o visitante pode ler literalmente a primeira e a última linha. Publicação externa depende do pedido do usuário.

Em mudanças pequenas, corrija o ponto pedido e verifique as dependências. Em reformulações, preserve o original, registre as decisões e faça um novo teste do primeiro uso.

Ao revisar uma página existente, consulte os [testes de aceitação](references/05-validation-tests.md). Para escolher uma estrutura por tipo de projeto, use os [modelos comentados](references/04-replicable-model.md).

Para planejar uma redação completa, siga o [fluxo do processo](references/01-process-map.md). Em decisões sobre promessa, demonstração ou autoridade, confira os [princípios editoriais](references/02-operational-principles.md) e as [fontes de prova por etapa](references/03-tools-and-resources.md).
