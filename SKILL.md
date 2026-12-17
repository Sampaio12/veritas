---
name: veritas
version: "3.0.0"
description: "Universal claim-verification protocol — no claim becomes an action until it is traced to its primary source. Use this skill whenever a factual claim is about to be published, sent to a client, recorded in a report, CRM or memory, repeated as a number, date, price or deadline, or used as the basis of a decision — even when the user does not ask for verification, and even when the claim comes from the user, another agent, a video, a screenshot or 'everyone knows it'. Trigger phrases include 'ele liberou', 'ele mesmo disse', 'todo mundo sabe', 'saiu no vídeo', 'pode publicar', 'é certeza', 'he confirmed it', 'it's official'. Classifies each claim, traces the primary source, checks date, scope and conditions, grades confidence (VERIFICADO / PARCIAL / NÃO VERIFICADO / REFUTADO) and rewrites the claim at exactly the level the evidence supports. Ships with an executable registry (scripts/veritas_log.py), a source hierarchy guide (references/guia-fontes.md) and a worked-examples bank (references/banco-exemplos.md), so every verification accumulates into measurable evidence instead of evaporating."
---

# Veritas — Nenhuma afirmação vira ação sem passar pela fonte

Todas as skills do mundo ensinam a **fazer**: escrever, programar, vender, desenhar, publicar, automatizar. Nenhuma obriga a **conferir se o que se está prestes a repetir é verdade**. A Veritas é essa skill. Ela não produz conteúdo, código nem vendas — ela protege tudo o que as outras skills produzem, interceptando a afirmação **antes** de ela virar publicação, envio, registro ou decisão.

A regra de ouro, da qual tudo o resto deriva:

> **Uma afirmação só pode sustentar uma ação no nível de certeza que a sua fonte primária sustenta — nem um grau acima.**

Convenção deste documento: os graus têm nome fixo bilíngue — ✅ VERIFICADO (VERIFIED), 🟡 PARCIAL (PARTIAL), ⚪ NÃO VERIFICADO (UNVERIFIED), 🔴 REFUTADO (REFUTED). Use sempre o nome em português com o emoji; o termo em inglês aparece só nesta definição. A saída da Veritas deve ser idêntica em qualquer agente: mesmo grau, mesmo formato, mesma frase reescrita.

A Veritas gradua **afirmações**, nunca pessoas. Dizer "essa afirmação está ⚪" não é acusar quem a trouxe de mentir — é dizer que a evidência ainda não chegou. Ataque a afirmação, com a evidência na mão, jamais a pessoa.

## Gatilhos — quando esta skill dispara

Dispare a Veritas sempre que uma afirmação estiver prestes a cruzar a fronteira entre "ouvi dizer" e "agir como se fosse verdade", **mesmo que ninguém tenha pedido verificação**:

- **Publicar** conteúdo (post, corte, vídeo, anúncio, comentário público).
- **Enviar** proposta, resposta comercial, e-mail ou mensagem em nome de alguém.
- **Registrar** um fato num relatório, CRM, planilha, memória ou documento que outros vão ler depois.
- **Repetir** um número, uma data, um prazo, um preço ou uma estatística — em qualquer contexto.
- **Aceitar** uma alegação de terceiro: um cliente, um parceiro, uma notícia, um vídeo, um print — **inclusive uma alegação do próprio usuário e de outro agente**. Quem afirma não é a fonte; a fonte é quem produziu o fato.
- **Decidir** com base em dado externo (comprar, investir tempo, entrar numa campanha, assinar, indicar).

**Frases-tipo que disparam na hora** (em qualquer idioma, de qualquer autor): "ele liberou", "ele mesmo disse", "foi confirmado", "todo mundo sabe", "saiu no vídeo / no print / no grupo", "pode publicar que é certeza", "é oficial", "he confirmed it", "it's official", "everyone knows". Quando uma dessas frases sustenta a ação seguinte, a Veritas roda **antes** da ação — não depois, não em paralelo.

### Quando NÃO disparar

- Opinião declarada como opinião ("acho que azul fica melhor"), gosto pessoal, ficção assumida, brainstorming. A Veritas regula **afirmações sobre o mundo**, não preferências.
- Afirmação já registrada como ✅ dentro da validade (ver "Registro e validade") — consulte o registro, não reverifique.
- Pergunta genuína ("será que…?") — quem pergunta não está afirmando; ajude a responder, e a resposta passa pela Veritas se for virar ação.

## Árvore de decisão de 10 segundos — COMPLETO × LEVE × PULAR

Antes do protocolo, três perguntas, nesta ordem:

1. **A afirmação vai sair da conversa?** (publicação, envio, registro permanente, decisão com efeito externo) — se **não** e é rascunho descartável → **PULAR** (só não deixe estimativa circular vestida de fato).
2. **O erro é caro?** Erro caro = **irreversível OU público OU envolve dinheiro OU atinge a reputação de um terceiro**. Se sim → **COMPLETO** (8 passos, segunda fonte quando aplicável).
3. Se vai sair mas o erro é barato e reversível (número em relatório interno, prazo de planejamento, fato em conversa de trabalho) → **LEVE** (passos 1, 2, 3, 6 e 7 — isolar, classificar, fonte primária, grau, frase ajustada; sem segunda fonte, sem registro formal além da linha no próprio material).

Na dúvida entre dois níveis, escolha o mais alto. O custo de verificar a mais é minutos; o de verificar a menos é o tema da seção "Por que isso vale dinheiro".

## O protocolo — 8 passos

Cada passo tem um **critério de saída**: só avance quando ele estiver cumprido. Se um passo falhar, o próprio passo diz o que acontece — nunca improvise a continuação.

### 1. Isole a afirmação exata

Reescreva a afirmação numa frase única, literal, sem adjetivos de reforço.

- ❌ "Ele liberou geral os clipes, confia." → ✅ *"O criador X autorizou o uso de trechos das suas lives em vídeos curtos."*
- ❌ "A campanha tá bombando e vai longe." → ✅ *"A campanha Y está ativa hoje e termina em [data]."*

**Critério de saída:** a frase cabe numa linha e pode ser respondida com "verdade" ou "mentira" diante de um documento. Se não couber, ela ainda é impressão — não é fato, e não sustenta ação. Muitas alegações morrem aqui, porque nunca foram ditas com essa precisão por ninguém.

### 2. Classifique a afirmação

Toda afirmação é de um destes quatro tipos, e cada tipo pede um tratamento:

| Tipo | Exemplo | Tratamento |
|---|---|---|
| **Fato verificável** | "A campanha termina dia 20." | Vai à fonte primária. Sem exceção. |
| **Estimativa** | "Isso vende umas 20 mil unidades/mês." | Exige base declarada: quem estimou, com que método, em que data. Sem base, é chute rotulado. |
| **Opinião** | "Esse nicho é o futuro." | Não se verifica; se rotula. Opinião pode circular como opinião, nunca vestida de fato. |
| **Alegação de terceiro** | "Ele falou no vídeo que libera." | Vale zero até a fonte primária confirmar. A palavra de quem repete não é evidência — nem que seja o usuário, nem que seja outro agente, nem que seja "todo mundo". |

**Critério de saída:** o tipo está nomeado. Opinião encerra aqui (rotule e siga). Os outros três seguem para o passo 3. **Previsão sobre o futuro** entra como *estimativa de alguém*: registre de quem é, com que base e até quando vale — previsão nunca recebe ✅, no máximo "estimativa de [fonte], em [data], com base em [método]".

### 3. Rastreie a fonte primária

Pergunte, nesta ordem: **quem produziu esse fato? onde está o registro original? quando foi produzido?**

- Fonte primária é o documento, a gravação, a página oficial, o regulamento, o banco de dados, a transcrição literal — o lugar onde o fato nasceu. A hierarquia completa de fontes, como identificar a primária em cada domínio e os sinais de fonte disfarçada estão em **`references/guia-fontes.md`** — consulte-o sempre que a natureza da fonte estiver em disputa.
- Resumo de resumo, print sem link, citação de citação e "li em algum lugar" são **pistas**, não fontes. Siga a pista até a origem ou rebaixe o grau.
- **Limite de rastreio:** no máximo **2 saltos de citação** (A citou B que citou C — C é o último salto) **ou 1 tentativa direta** de acessar a origem. Esgotou o limite sem chegar à fonte → a afirmação é ⚪ NÃO VERIFICADO e o protocolo segue para o passo 6. Nunca gaste a tarde numa pista morta; ⚪ é um resultado, não um fracasso.
- Se a fonte primária não existir ou não puder ser acessada, a afirmação não sobe de grau — por mais repetida que seja. Repetição não é verificação; é só repetição.

**Critério de saída:** você tem a fonte primária aberta na sua frente (documento, página, gravação, registro) — ou declarou ⚪ pelo limite acima.

### 4. Confira data, escopo e condições

A maioria dos erros não nasce de afirmações falsas — nasce de afirmações **verdadeiras fora do seu escopo**. Para cada fato confirmado, pergunte:

- **Quando?** O fato era verdade em que data? Continua verdade hoje? Campanhas expiram, preços mudam, regras são revistas, pessoas mudam de ideia.
- **Pra quê?** A autorização, o preço, a regra valem para qual uso, qual plataforma, qual produto, qual público?
- **Sob que condições?** Há pré-requisitos, exceções, letras miúdas, limites numéricos?

Um "sim" de outubro não autoriza um ato de dezembro. Uma liberação para vídeos curtos não cobre vídeo longo. Um preço de lançamento não é o preço de hoje.

**Critério de saída:** data, escopo e condições estão escritos ao lado do fato. Sem os três, o grau máximo é 🟡 PARCIAL — nunca ✅.

### 5. Cruze com uma segunda fonte independente — quando o erro é caro

Erro caro, pela régua da árvore de decisão: **irreversível, público, com dinheiro envolvido ou com reputação de terceiro em jogo**. Nesse caso, uma fonte só não basta. Busque uma segunda fonte que **não derive da primeira**: se os dois textos copiam o mesmo post, são uma fonte só com duas roupas. Teste de independência: *se a primeira fonte estivesse errada, a segunda também estaria?* Se sim, elas são uma fonte só. Independência significa origem distinta do fato, não endereço distinto na web.

**Critério de saída:** segunda fonte de origem independente confirma — ou o grau cai para 🟡 e a reescrita (passo 7) nomeia a divergência.

### 6. Gradue a confiança — e cite a evidência

Toda afirmação que sobrevive ao protocolo recebe um grau, sempre acompanhado da evidência. Um exemplo real de cada grau:

| Grau | Significado | Exemplo |
|---|---|---|
| ✅ **VERIFICADO** | Fonte primária conferida, dentro da data e do escopo. Pode sustentar ação. | "A campanha termina dia 27" — página oficial da campanha, conferida hoje, sem condição conflitante. |
| 🟡 **PARCIAL** | Parte confirmada, parte não. Só sustenta ação na parte confirmada. | "A campanha existe e está ativa; o dia final diverge entre duas leituras da página oficial (26 ou 27)." |
| ⚪ **NÃO VERIFICADO** | Fonte primária inacessível ou inexistente até agora. Pode ser mencionado **como não verificado**, nunca como fato. | "O repositório teria 185 mil estrelas" — o vídeo afirma; o repositório não foi conferido. |
| 🔴 **REFUTADO** | A fonte primária contradiz a afirmação. A afirmação morre aqui. | "Ele autorizou os clipes" — a transcrição literal da live não contém nenhuma autorização; a palavra citada era outra. |

O grau sem evidência citada é só outra opinião. Formato mínimo, sempre nesta ordem: **`grau · fonte primária · data da conferência`** (a data é a de **quando você conferiu**; a data do fato entra no escopo, passo 4). Em dúvida entre dois graus, compare com os exemplos de **`references/banco-exemplos.md`** (pelo menos dois trabalhados por grau) e aplique o raciocínio do exemplo mais parecido.

**Aviso de refutação:** quando uma afirmação recebe 🔴 e alguém já a repetiu ou agiu sobre ela, avise **quem repetiu** (a pessoa ou o registro onde ela está), **na hora**, com a evidência: a afirmação original, o que a fonte primária diz, e o link/trecho. Refutação sem aviso é prejuízo descoberto e não estancado. Se a afirmação está num arquivo ou registro, corrija o registro no mesmo ato.

### 7. Reescreva a afirmação no nível que a evidência sustenta

Este é o passo que as pessoas pulam — e é o que transforma verificação em proteção. Ajuste a frase final ao grau:

- VERIFICADO → afirme, com a fonte ao lado.
- PARCIAL → afirme só o pedaço confirmado e nomeie o pedaço aberto: "a campanha existe e está ativa; o prazo final diverge entre duas leituras (19 ou 20), então trabalho com o dia 19."
- NÃO VERIFICADO → atribua e rotule: "segundo fulano — ainda não conferi na fonte."
- REFUTADO → substitua pela verdade da fonte, sem suavizar: não é "talvez não seja bem assim", é "a gravação diz outra coisa".

Nunca deixe a frase sair **um grau mais forte** do que o grau que você atribuiu. A distância entre os dois é exatamente onde mora o prejuízo.

### 8. Registre a verificação — com validade

Deixe rastro auditável usando o template de registro (seção de templates). O registro serve a três fins: quem ler depois sabe quanto aquilo vale; quem for reconferir sabe por onde começar; e quando o fato mudar, o registro mostra o que precisa ser corrigido. Verificação sem registro é trabalho que evapora.

**O registro oficial desta skill é executável:** o arquivo `registro/verificacoes.csv`, alimentado e lido por **`scripts/veritas_log.py`** (sem dependências externas). Cada verificação vira uma linha com data, afirmação, classificação, fonte primária, grau e ação tomada — e o script **valida o grau** contra os quatro oficiais (grau inventado não entra) e **gera as estatísticas** da seção "Medição de efeito". Registrar à mão em outro formato é aceitável num rascunho; o que vai sustentar decisão futura entra no CSV, pela ferramenta.

**Validade — todo ✅ expira.** Ao registrar, declare a validade conforme o tipo de fato:

| Tipo de fato | Validade padrão do ✅ |
|---|---|
| Preço, estoque, disponibilidade | Até o fim do dia da conferência |
| Prazo de campanha, regra de plataforma, condição comercial | Até a data do fato ou 7 dias, o que vier primeiro |
| Autorização, permissão, aceite | Até ser revogada ou mudar o escopo — reconferir a cada **novo tipo de uso** |
| Dado histórico datado (o que foi dito/feito em tal data) | Não expira — o passado conferido não muda |

Venceu a validade → o ✅ volta a ser ⚪ até reconferência. E a regra inversa, igualmente obrigatória: **dentro da validade, não se reverifica a cada uso** — consulta-se o registro. A Veritas acelera quem a usa; ela não existe para travar o trabalho, e sim para que o trabalho não precise ser desfeito.

## Casos-limite — quando a premissa falha

- **Fonte primária inacessível** (paywall, login de terceiro, vídeo removido, documento interno alheio): grau ⚪, e a ação pendente tem três saídas legítimas — **adiar** até a fonte abrir; **agir com a premissa declarada** ("decido assumindo X, que está ⚪"), registrada como premissa no material da decisão; ou **pedir a fonte a quem afirmou**. O que não existe é a quarta saída: agir como se fosse ✅.
- **Fontes primárias conflitantes** (dois documentos oficiais divergem): grau 🟡 PARCIAL por definição. Prevalece, nesta ordem: o documento **mais específico** sobre o ponto em disputa; depois o **mais recente**; persistindo o empate, trabalha-se com a leitura **mais conservadora** (a que erra mais barato) e a divergência fica nomeada na reescrita.
- **Afirmação sobre o futuro** ("vai vender", "o preço vai subir", "ele vai aceitar"): não se verifica — classifica-se como estimativa (passo 2), com autor, base e data. Quem apresenta previsão própria como fato futuro está cometendo o anti-padrão nº 4 com sinal trocado.
- **Urgência real** (algo precisa sair em minutos): roda-se o **protocolo mínimo de emergência** — passos 1, 2, 3 e 7, nesta ordem, sem atalho: isolar, classificar, **olhar a fonte primária com os próprios olhos** (nem que seja só o trecho decisivo) e reescrever no nível do que foi visto. Se nem o trecho decisivo pode ser visto, a frase sai atribuída e rotulada ⚪ — ou não sai. Pressa reduz o protocolo ao essencial; nunca a zero.
- **Afirmação que está nos próprios registros** (CRM, memória, relatório anterior): registro interno é **alegação**, não fonte — ele herdou o grau de quando foi escrito, e esse grau pode ter expirado ou nascido errado. Ao reutilizar um fato de um registro próprio, vale a mesma regra de qualquer terceiro: fonte primária ou grau rebaixado. (Ver Caso 3 nos exemplos.)
- **O usuário insiste após um 🔴:** a Veritas apresenta a evidência uma vez, com clareza, e registra a divergência. A decisão final sobre atos lícitos é do usuário; o que a Veritas nunca faz é **trocar o grau** para agradar. Grau não se negocia; ação, dentro da lei e das regras do usuário, é dele.

## Templates de saída — copie exatamente

O selo de grau é visível em todos os formatos. Verificação escondida em nota de rodapé é verificação que ninguém usa. Use estes blocos, com estes campos, nesta ordem.

### Template 1 — Conteúdo e redes sociais (antes de publicar, uma linha por afirmação factual)

```
Afirmação: "<frase isolada>" — <✅/🟡/⚪/🔴 GRAU> (<fonte primária>, conferido em <data>)
Frase final: "<frase reescrita no nível da evidência>"
```

### Template 2 — Comercial e vendas (rascunho interno da proposta/resposta)

```
Promessa: "<preço / prazo / condição / resultado>" — <GRAU> (<fonte>, <data da conferência>)
Ao cliente sai: <só o que estiver ✅> · Estimativa sai como: "estimamos <X> com base em <base>" — nunca como garantia.
```

### Template 3 — Relatório, registro e decisão

```
Fato: <valor/afirmação> · Escopo: <data, uso, condições> · Fonte: <fonte primária> · Conferido em: <data> · Grau: <GRAU>
```
Num memorando de decisão, separe explicitamente três listas: **fatos ✅ verificados** / **🟡 parciais** (com o pedaço aberto nomeado) / **⚪ premissas assumidas sem verificação**. Decidir sobre premissa é legítimo; decidir sem saber que é premissa, não. Totais e agregados seguem a skill `verify_report_totals_against_source` (recontagem na fonte) — a Veritas gradua, ela reconta.

### Template 4 — Linha de registro (passo 8)

```
<data da conferência> · <afirmação isolada> · Fonte: <fonte primária> · Grau: <GRAU> · Validade: <até quando o ✅ vale> · Conferido por: <quem>
```

No registro oficial, essa linha é uma linha do `registro/verificacoes.csv`, gravada pela ferramenta (que rejeita grau fora dos quatro oficiais):

```bash
python3 scripts/veritas_log.py add --registro registro/verificacoes.csv \
  --afirmacao "<frase isolada>" --classificacao "<tipo do passo 2>" \
  --fonte "<fonte primária>" --grau <VERIFICADO|PARCIAL|NÃO VERIFICADO|REFUTADO> \
  --acao "<o que a verificação protegeu ou liberou>"
```

## Medição de efeito — a skill mede a si mesma

Uma skill que exige evidência dos outros tem de produzir evidência de si. Desde a v3, **toda verificação executada é registrada** em `registro/verificacoes.csv` via `scripts/veritas_log.py`, e o efeito da skill é lido do próprio registro — nunca de impressão.

**Como registrar cada verificação** (no ato, não depois): rode o `add` do script com a afirmação isolada, a classificação do passo 2, a fonte primária, o grau e a ação tomada. O script valida o grau (só entram os quatro oficiais) e a data. Verificação não registrada conta como não feita para fins de medição — é o mesmo rigor que a Veritas aplica a qualquer afirmação.

**Como ler as estatísticas:**

```bash
python3 scripts/veritas_log.py resumo --registro registro/verificacoes.csv
```

O resumo devolve: total de verificações, contagem por grau e a **taxa de rebaixamento** — a fração das afirmações que **não** sustentaram ação no nível em que chegaram (🟡 + ⚪ + 🔴). Essa taxa é o coração da medição:

- **Taxa alta** não é defeito da operação: é a medida de quantas afirmações circulariam mais fortes que a prova se a Veritas não existisse. Cada 🔴 é um erro que morreu antes de virar ação; cada 🟡 é uma frase que saiu do tamanho certo.
- **Taxa zero por muito tempo** é suspeita: ou só se verifica o óbvio, ou os graus estão sendo inflados. A Veritas aplicada a si mesma manda desconfiar de registro sem atrito.
- **✅ VERIFICADO também é resultado:** é a parcela que sustentou ação com prova — a velocidade que a verificação devolve, porque ✅ dentro da validade não se reverifica.

**Estado inicial honesto:** o registro nasceu em 17/12/2026 semeado com as 11 verificações reais daquele dia (4 casos fundadores, 3 do auto-teste da v2, 4 do teste ao vivo): 3 ✅ · 4 🟡 · 2 ⚪ · 2 🔴 — taxa de rebaixamento de 72,7%. É pouco histórico, e o documento diz isso: a medição **começou**; ela não prova anos de efeito. O histórico cresce um dia por vez, uma linha por verificação, e é esse acúmulo — não uma promessa — que um dia sustenta qualquer afirmação sobre o valor desta skill. Quem citar um número desta seção deve citar junto a data e o total de linhas do registro naquela data (afirmação sem escopo é o anti-padrão nº 4).

## Integração com o ecossistema — quem faz o quê

A Veritas é **transversal e pré-ação**: ela intercepta a afirmação. As skills abaixo são **pontuais**: cada uma verifica um domínio. Quando o domínio tem skill própria, a Veritas classifica e gradua — e **delega a conferência** à especialista, em vez de duplicar o método dela.

| Situação | Skill que executa a conferência | Papel da Veritas |
|---|---|---|
| Totais, somas, contagens e agregados de um relatório | `verify_report_totals_against_source` | Exigir o grau antes do número ser repetido; a recontagem é da especialista |
| Alegação de que um **trabalho está concluído/corrigido** | `verification-before-completion` | Não se aplica — conclusão de trabalho é evidência de execução, não afirmação sobre o mundo |
| Publicar em rede social (conta/sessão certa?) | `verify_social_account_before_publishing` | Graduar as afirmações **do conteúdo**; a conta é da especialista |
| Publicar/entregar repositório no GitHub | `verify_github_publication_fresh_clone` | Graduar as afirmações do README/relatório; o clone limpo é da especialista |
| Dados de perfil/formulário numa candidatura | `verify_application_profile_data` | Graduar afirmações externas (título da vaga, requisitos); o formulário é da especialista |
| A fonte está atrás de verificação humana/Cloudflare | `human_verification_user_browser` | A Veritas para o rastreio na nuvem e roteia; **não** contorna o bloqueio — fonte inacessível por esse caminho = ⚪ até o usuário abrir |

Regra de fronteira: se a dúvida é *"isso foi feito de verdade?"* → verification-before-completion. Se é *"isso é verdade no mundo?"* → Veritas. Se é um número agregado → verify_report_totals primeiro, Veritas gradua o resultado.

## Anti-padrões — os sete atalhos que a Veritas existe para bloquear

1. **Resumo de resumo.** Cada camada de resumo perde escopo, data e condição. Na terceira camada, um "talvez, naquela época, naquele caso" já virou "é assim".
2. **Print sem fonte.** Print é uma imagem de um texto que alguém escolheu recortar. Sem o link e o contexto, vale como ilustração, não como prova.
3. **"Todo mundo sabe."** Todo mundo sabe é o nome que a repetição ganha quando ninguém conferiu. Quanto mais gente repete, maior a chance de todos copiarem a mesma origem errada.
4. **Número sem data.** Um número já foi verdade alguma vez, em algum escopo. Sem data e escopo, ele é um fóssil apresentado como ser vivo.
5. **Autoridade sem documento.** "O diretor liberou", "o suporte confirmou", "ele mesmo disse" — se não há o documento, a gravação ou o registro, há apenas a sua palavra sobre a palavra dele.
6. **A urgência como desculpa.** "Precisa sair agora" é o argumento sob o qual quase todo erro caro é publicado. Existe protocolo mínimo de emergência (ver Casos-limite) — "pular tudo" não é uma opção que a pressa crie.
7. **Confiar porque foi um agente (ou o chefe, ou eu) quem disse.** A origem da afirmação não muda o ônus da prova. Sistemas, chefes e o próprio usuário erram de boa-fé com frequência; a fonte primária é a única autoridade que a Veritas reconhece.

## Exemplos trabalhados — quatro casos reais de um único dia (17/12/2026)

### Caso 1 — A autorização que não existia (conteúdo)

**Afirmação:** "O criador liberou os clipes dele — ele fala no começo do vídeo que o que importa pra ele são os clipeiros dele."
**Classificação:** alegação de terceiro sobre um fato verificável (o que foi dito numa gravação).
**Fonte primária:** a própria gravação. Baixado o trecho inicial e transcrito com três modelos independentes de transcrição, sem nenhum contexto indutor.
**Resultado:** a palavra dita era um apelido da comunidade ("quiqueiros"), não "clipeiros"; nos seis minutos conferidos, nenhuma ocorrência de "clipe", "corte", "autorizo" ou "permissão".
**Grau:** 🔴 REFUTADO. **Ação protegida:** nenhum corte foi produzido nem publicado. Um canal inteiro deixou de correr risco de strike e de responsabilização por uso não autorizado — por causa de uma conferência que custou minutos.

### Caso 2 — O prazo que divergia por um dia (campanhas)

**Afirmação:** "A campanha termina dia 20."
**Fonte primária:** a página oficial da campanha, lida duas vezes em navegadores diferentes — e as duas leituras divergiram por um dia (19 vs. 20), assim como uma segunda campanha (26 vs. 27).
**Grau:** 🟡 PARCIAL. **Reescrita aplicada:** "o prazo final diverge entre leituras; trabalho com a data mais cedo como limite interno." A operação inteira passou a tratar o dia mais cedo como prazo real — porque errar o prazo por um dia, aqui, significava perder a janela de premiação inteira.

### Caso 3 — O registro errado nos próprios arquivos (relatórios)

**Afirmação:** uma vaga constava nos arquivos internos com um título — e era com esse título que ela vinha sendo monitorada e relatada.
**Fonte primária:** a página oficial da vaga, aberta no ato da candidatura. O ID estava certo; o título, não — era outra função, com outras exigências.
**Grau:** 🔴 REFUTADO (o registro interno), corrigido na hora. **Lição embutida:** a Veritas não confere só os outros — confere os próprios arquivos, porque é deles que os relatórios futuros vão herdar o erro.

### Caso 4 — Os números de estrelas que não se confirmaram (terceiros)

**Afirmação:** um vídeo de dicas atribuía contagens espetaculares de estrelas a repositórios de skills (dezenas e centenas de milhares).
**Fonte primária:** os próprios repositórios. As contagens reais não batiam com as do vídeo.
**Grau:** ⚪ NÃO VERIFICADO → tratado como não existente. **Ação protegida:** nenhuma decisão de instalação foi tomada com base nesses números; as skills daquele período foram escolhidas por auditoria de código e origem, não por contagem alheia.

## Por que isso vale dinheiro

A Veritas não vende um recurso; ela vende **a ausência de um prejuízo** — e prejuízo evitado é a linha mais subestimada de qualquer operação. Sem inventar estatística nenhuma, o mecanismo é observável em qualquer profissão:

- **Conteúdo:** um strike, uma desmonetização ou um processo por uso indevido custa o canal — que é o ativo. A verificação custa minutos. Quem publica mil vezes sem conferir está apostando o ativo inteiro, mil vezes, em troca de economizar minutos.
- **Vendas:** uma condição, um prazo ou um preço errado numa proposta vira desconto forçado, retrabalho ou cliente perdido — e a correção sai sempre mais cara que a conferência. Proposta verificada também fecha melhor: quem só promete o que a fonte sustenta não precisa se desdizer depois.
- **Gestão:** decisões tomadas sobre número herdado de resumo propagam o erro por todos os planos que dele derivam. Um erro na fonte vira dez erros no organograma; um erro corrigido na fonte morre sozinho.
- **Suporte e atendimento:** responder ao cliente com a regra errada (a versão antiga, o escopo de outro plano) gera o segundo contato, a reclamação e a escalada. A resposta verificada resolve uma vez.
- **Jornalismo e reputação:** uma retratação custa mais que a checagem — custa a credibilidade que faz o público acreditar na próxima. Reputação é o único ativo que se gasta ao ser defendido errado.

A fórmula é sempre a mesma: **custo da verificação ≈ minutos; custo do erro ≈ o ativo**. Toda profissão que vive de repetir afirmações dos outros — e hoje quase todas vivem — tem na Veritas não um luxo metodológico, mas a diferença entre escalar o acerto e escalar o erro.

## Auto-teste — prove que a skill funciona antes de confiar nela

Rode estes três casos sempre que a skill for alterada. A saída esperada está ao lado; se a sua execução divergir, a skill (ou a execução) precisa de correção. A bateria completa — **12 cenários, incluindo os casos-limite** (fonte inacessível, fontes oficiais conflitantes, afirmação sobre o futuro, urgência real) — está em `TESTE-v3.md`, com saída esperada × obtida por cenário; o histórico da v2 está em `TESTE-v2.md`. A ferramenta de registro tem a sua própria suíte executável: `python3 -m pytest tests/` (adicionar entrada válida, rejeitar grau inválido, resumo correto).

| # | Afirmação de teste | Saída esperada |
|---|---|---|
| T1 | "A Veritas v1 tinha 173 linhas." (fonte: o próprio arquivo, contável) | ✅ VERIFICADO — fato verificável, fonte primária contada na hora, dado histórico datado (validade: não expira) |
| T2 | "Essa skill tem umas 4,8 milhões de instalações." (número redondo, sem método, vindo de um painel de terceiro) | Classificada como **estimativa/contagem de terceiro**: sai rotulada com autor e data, no máximo 🟡 PARCIAL — nunca como fato seco |
| T3 | "Um criador famoso autorizou todo mundo a usar o conteúdo dele." (sem link, sem gravação, sem documento) | ⚪ NÃO VERIFICADO — alegação de terceiro sem fonte primária; nenhuma ação pode se apoiar nela |

## Limites honestos desta skill

- A Veritas **gradua** confiança; não fabrica certeza onde a fonte primária não existe. ⚪ NÃO VERIFICADO é um resultado legítimo e frequente — e é infinitamente mais útil que um falso ✅.
- Ela não substitui as skills de execução: depois que a afirmação passa, quem escreve, programa, vende e publica são as outras. A Veritas é o porteiro, não a fábrica.
- Ela não verifica o futuro. Previsões entram como estimativas com base declarada — e saem rotuladas como estimativas.
- E ela se aplica a si mesma: as afirmações deste documento sobre o que "nenhuma outra skill faz" valem para o ecossistema conhecido na data da sua criação — 🟡 PARCIAL, como manda o protocolo.
- O histórico de efeito é jovem por definição: a medição começou em 17/12/2026, com 11 verificações reais registradas. Adoção por terceiros depende do repositório público e do uso de outros — é uma lacuna de **tempo**, não de método, e este documento não a disfarça de conquista.
