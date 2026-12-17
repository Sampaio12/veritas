# ANÁLISE DA VERITAS v1 — auditoria estrutural e plano de upgrade para a v2

**Data:** 17/12/2026 · **Objeto:** `~/workspace/custom-skills/veritas/SKILL.md` (173 linhas, YAML válido — conferido com `yaml.safe_load`)
**Referências de padrão:** `skill-creator/SKILL.md` (guia oficial de criação), `last30days/SKILL.md` (skill madura, v4.10.0), `verification-before-completion/SKILL.md` (Superpowers), `verify_report_totals_against_source/SKILL.md` (skill aprendida do ecossistema).

---

## Checklist estrutural extraído das referências

O que torna uma skill "completa e funcional" neste ecossistema:

1. **Frontmatter válido e completo** — `name` idêntico ao slug da pasta; `description` é o mecanismo de disparo: diz **o que faz + quando usar**, com contextos concretos e tom levemente "pushy" (skill-creator: o modelo tende a *subdisparar* skills; a descrição precisa compensar).
2. **Instruções executáveis, não só princípios** — passos numerados com verbos no imperativo, critérios objetivos de entrada/saída de cada passo (verification-before-completion: "IDENTIFY → RUN → READ → VERIFY → ONLY THEN").
3. **Critérios de parada e de escalada** — a skill diz quando parar, quando escalar e quando NÃO se aplicar.
4. **Templates de saída copiáveis** — formato fechado, declarado como obrigatório ("ALWAYS use this exact template", skill-creator), um por contexto de uso.
5. **Exemplos trabalhados entrada → saída** — casos reais com o antes/depois, não só narrativa.
6. **Tabela de erros comuns / anti-padrões com a correção** — pares "desculpa × realidade" (verification-before-completion) ou "atalho × por que falha".
7. **Casos-limite tratados** — o que fazer quando a premissa da skill falha (fonte some, fontes brigam, tempo acaba).
8. **Integração sem duplicação** — a skill nomeia as vizinhas, diz qual faz o quê e quando delegar (last30days roteia para `references/`; verify_report_totals aponta conectores e skills relacionadas).
9. **Arquivos de apoio quando o corpo cresce** — progressive disclosure: SKILL.md < 500 linhas; detalhe vai para `references/` com ponteiros claros (skill-creator).
10. **Auto-teste / evals** — casos de teste com resultado esperado, para provar que a skill muda o comportamento (skill-creator: draft → test → evaluate → iterate).

---

## O que está BOM na v1 (manter na v2)

- **Identidade e tese fortes.** A abertura ("Todas as skills do mundo ensinam a *fazer*… Nenhuma obriga a *conferir*") posiciona a skill em duas frases — melhor que a maioria das vizinhas.
- **Regra de ouro única e derivável:** *"Uma afirmação só pode sustentar uma ação no nível de certeza que a sua fonte primária sustenta — nem um grau acima."* É o equivalente ao "Iron Law" da verification-before-completion. Manter literal.
- **Taxonomia de 4 tipos** (fato / estimativa / opinião / alegação de terceiro) com tratamento distinto por tipo — é a peça que torna o protocolo aplicável, não decorativo.
- **Os 4 graus com emoji + semântica de ação** (✅ pode sustentar ação; 🟡 só na parte confirmada; ⚪ mencionar como não verificado; 🔴 morre e avisa quem repetia). Sistema fechado e memorável.
- **Passo 7 (reescrever no nível da evidência)** — o diferencial real da skill; nenhuma vizinha o faz. Os exemplos de reescrita por grau são bons.
- **Proporcionalidade ("dimmer, não interruptor") + regra inversa** (verificado uma vez, consulta-se o registro) — protege a skill da acusação de burocracia e é o que a torna usável no dia a dia.
- **Os 4 casos reais de 17/12** com afirmação → fonte → grau → ação protegida. São a prova viva da skill; manter todos.
- **Limites honestos com auto-aplicação** (a própria skill se gradua 🟡 PARCIAL) — coerência rara e argumento de autoridade.

## LACUNAS concretas (o que falta)

1. **Sem frases-gatilho.** A description lista contextos, mas o corpo não traz as frases-tipo que disparam a skill ("ele liberou", "todo mundo sabe", "saiu no vídeo", "pode publicar que é certeza"). O skill-creator é explícito: disparo é o ponto fraco nº 1 das skills. Sem gatilhos literais, dois agentes disparam em momentos diferentes — ou nenhum dispara.
2. **Sem árvore de decisão rápida.** A seção "Proporcionalidade" descreve 3 níveis em prosa, mas não dá o teste de 10 segundos que decide *completo × leve × pular* antes de começar. Na prática, o agente ou roda os 8 passos sempre (lento) ou nunca (inútil).
3. **Templates existem, mas não são "copiáveis".** A seção de formatos mistura prosa e exemplo. Falta **um bloco de template fechado por contexto** (conteúdo, comercial, relatório, decisão) com campos nomeados, no padrão "use exatamente este formato" do skill-creator. Falta também o **template da linha de registro** (passo 8) — hoje é uma frase em negrito no meio do texto, fácil de cada agente formatar de um jeito.
4. **Tabela de graus sem exemplos por grau.** Os graus são definidos, mas não há uma linha de exemplo real para cada um — o agente precisa inferir a fronteira entre 🟡 e ⚪, que é exatamente onde as divergências acontecem.
5. **Sem critérios de parada por passo.** O protocolo diz o que fazer, não **quando o passo está concluído** nem o que fazer se ele falhar (ex.: passo 3 — quantas tentativas de rastrear a fonte antes de declarar ⚪? A v1 diz "siga a pista até a origem ou rebaixe o grau", sem limite: um agente pode gastar 40 minutos numa pista morta, outro desiste em 1).
6. **Casos-limite ausentes:**
   - **Fonte primária inacessível** (paywall, login, vídeo removido, documento interno de terceiro) — a v1 só diz "não sobe de grau", sem dizer o que fazer com a ação pendente (adiar? agir com premissa declarada? pedir ao usuário?).
   - **Fontes primárias conflitantes** — o Caso 2 cobre divergência de *leitura*, mas não o conflito entre dois documentos oficiais (ex.: regulamento × página de venda).
   - **Afirmação sobre o futuro** — mencionada só nos "Limites" ("não verifica o futuro"), sem regra operacional: previsão de terceiro entra como estimativa de quem? Com que validade?
   - **Urgência real** — o anti-padrão nº 6 diz "pressa reduz o protocolo ao essencial — nunca a zero", mas **não define qual é o essencial**. Sob pressão real, "essencial" vira o que couber.
   - **Afirmação do próprio registro interno** — o Caso 3 mostra o problema, mas não há regra ("registros internos são alegações até reconferência") fora do exemplo.
7. **Sem integração declarada com o ecossistema.** A v1 não cita nenhuma skill vizinha. Resultado: sobreposição real e não resolvida —
   - totais e agregados → `verify_report_totals_against_source` já manda recontar da fonte (a Veritas deve **delegar**, não repetir a regra);
   - "trabalho concluído" → `verification-before-completion` cobre alegações de *conclusão de trabalho*; a Veritas cobre afirmações *sobre o mundo* — a fronteira não está escrita em nenhum dos dois lados;
   - publicação em rede social → `verify_social_account_before_publishing`; publicação no GitHub → `verify_github_publication_fresh_clone`; dados de perfil em candidatura → `verify_application_profile_data`; bloqueio humano/Cloudflare durante a conferência de uma fonte → `human_verification_user_browser`. Sem a tabela de roteamento, o agente improvisa.
8. **Sem auto-teste.** Nenhum caso de teste com saída esperada (o skill-creator trata eval como parte do ciclo de vida, não enfeite). Sem isso, "a skill funciona" é uma afirmação ⚪ NÃO VERIFICADO — a própria Veritas reprovaria a frase.
9. **Sem regra de validade/expiração do registro.** O passo 8 cria o registro, mas não diz que fatos têm validade (preço ≠ autorização ≠ prazo de campanha) nem quando um ✅ antigo volta a ser ⚪. A regra inversa ("não reverifica a cada uso") sem expiração vira salvo-conduto eterno — o oposto da skill.
10. **Frontmatter mínimo.** Válido, mas sem `version` (last30days declara; útil quando a skill evolui — e ela vai evoluir hoje, para v2). A description é boa, porém não inclui as frases-gatilho literais nem o "use mesmo quando o usuário não pedir verificação" que o skill-creator recomenda para combater o subdisparo.

## O que está FRACO/AMBÍGUO (execução diverge entre agentes)

- *"quando o erro custa caro"* (passo 5) — sem régua. Caro em quê: dinheiro, reversibilidade, público? Dois agentes graduam a mesma ação diferente.
- *"pelo menos classificar"* no nível leve — não diz o que acontece com a classificação (registra? só pensa?). Se é só mental, não é auditável; a skill não pode exigir o que não deixa rastro mínimo.
- *"quem a repetia é avisado"* (grau 🔴) — avisar quem, por onde, com o quê? Sem destinatário e formato, o aviso não acontece.
- *Passo 1, "sem adjetivos de reforço"* — bom princípio, sem exemplo de falha: falta o par errado × certo além do único exemplo dado.
- *Formato mínimo do grau:* "`grau + fonte + data da conferência`" — "data da conferência" ambígua: data em que conferi ou data do fato? (É a da conferência; a do fato entra no escopo — precisa estar explícito.)
- **Mistura de idiomas sem critério:** description em inglês, graus nomeados em inglês (VERIFIED/PARTIAL…) com corpo em português. Funciona, mas a v2 deve declarar a convenção (nomes de grau bilíngues fixos) para a saída ser idêntica em qualquer agente.

## Riscos de mau uso

1. **Paralisia por verificação** — agente roda protocolo completo em afirmação trivial e trava o trabalho. Mitigação: árvore de decisão + nível leve de verdade (só classificação + rótulo).
2. **Teatro de verificação** — agente atribui ✅ citando a primeira página que confirma (viés de confirmação), sem testar escopo/data. Mitigação: critério de saída do passo 4 obrigatório antes do ✅; segunda fonte definida por *independência de origem*, já presente, agora com teste ("se uma fonte copiou a outra, é uma só").
3. **Arma retórica** — usar a Veritas para bloquear qualquer decisão alheia exigindo ✅ de tudo, inclusive opinião e previsão. Mitigação: seção "quando NÃO disparar" ampliada + regra de que 🟡/⚪ com premissa declarada **permite** decidir.
4. **Registro virar lixo** — linhas de registro sem validade nem dono apodrecem e passam a ser citadas como ✅ eternos. Mitigação: campo `validade` no template de registro + regra de expiração.
5. **Escopo infinito** — "verificar tudo" inclui afirmações sobre o próprio usuário e sobre outros agentes; sem a regra de que a Veritas gradua *afirmações*, não *pessoas*, ela pode virar atrito pessoal ("sua palavra vale zero"). A v1 já insinua ("quem afirma não é a fonte"); a v2 explicita o tom: ataca-se a afirmação, com a evidência, nunca a pessoa.

---

## Plano da v2 (o que foi incorporado)

| # | Correção | Origem na análise |
|---|---|---|
| 1 | Description reescrita: + frases-gatilho literais, + "use mesmo sem pedido de verificação", + `version: "2.0.0"` | Lacunas 1, 10 |
| 2 | Seção **Gatilhos** com frases-tipo PT/EN e seção **Quando NÃO disparar** ampliada | Lacuna 1; Risco 3 |
| 3 | **Árvore de decisão de 10 segundos** (3 perguntas → COMPLETO / LEVE / PULAR) antes do protocolo | Lacuna 2; Risco 1 |
| 4 | Protocolo com **critério de saída** em cada passo e **limite de rastreio** no passo 3 (2 saltos de citação ou 1 tentativa direta à origem; falhou → ⚪ e segue) | Lacuna 5 |
| 5 | Régua objetiva de "erro caro" no passo 5 (irreversível OU público OU dinheiro OU reputação de terceiro) | Ambiguidades |
| 6 | **4 templates fechados** (conteúdo, comercial, relatório/decisão, registro) em blocos copiáveis | Lacuna 3 |
| 7 | Tabela de graus **com um exemplo real por grau** e convenção bilíngue declarada | Lacuna 4; Ambiguidades |
| 8 | **Casos-limite** com regra operacional: fonte inacessível, fontes conflitantes, futuro, urgência real (protocolo mínimo de emergência definido), registro interno como alegação | Lacuna 6 |
| 9 | **Tabela de integração** com as 6 skills vizinhas (fronteira + quando delegar) | Lacuna 7 |
| 10 | Campo **validade** no registro + regra de expiração por tipo de fato | Lacuna 9; Risco 4 |
| 11 | Formato do **aviso de refutação** (quem, com quê) | Ambiguidades |
| 12 | Seção **Auto-teste** com 3 casos e saídas esperadas + ponteiro para `TESTE-v2.md` | Lacuna 8 |
| 13 | Regra de tom: gradua-se a afirmação, nunca a pessoa | Risco 5 |

**Veredito da auditoria:** a v1 já é uma skill *conceitualmente* completa — tese, taxonomia, graus e exemplos reais estão acima do padrão do diretório. O que a separa de "completa e funcional" é a camada de **execução determinística**: gatilhos, árvore de decisão, templates fechados, critérios de parada, casos-limite e integração. É exatamente essa camada que a v2 adiciona, sem tocar na identidade.
