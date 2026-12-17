# TESTE DE FUNCIONAMENTO — Veritas v3

**Data da execução:** 17/12/2026 · **Executor:** agente de elevação da v3 (mesma sessão da criação dos ativos)
**Método:** cada cenário foi processado seguindo a v3 — árvore de decisão → protocolo no nível indicado → saída nos templates da própria skill — e o grau obtido foi comparado com o esperado. Cenários C1–C4, C6, C8–C10 derivam dos casos reais documentados de 17/12/2026 (registro em `registro/verificacoes.csv`); C5, C7, C11 são casos-limite aplicados sobre as regras escritas da skill, com as premissas declaradas em cada um; C12 é executável e roda junto com a suíte `pytest`.
**Suíte da ferramenta:** `python3 -m pytest tests/` → **6 passed** (adicionar entrada válida, normalização de grau, rejeição de grau inválido, rejeição de campo vazio, resumo correto, resumo de registro inexistente).

---

## Cenários

### C1 — Fato verdadeiro verificável
- **Afirmação:** "A Veritas v2 tem 264 linhas."
- **Esperado:** ✅ VERIFICADO (medição direta no arquivo).
- **Obtido:** ✅ VERIFICADO — `wc -l` no arquivo v2: 264. Dado histórico datado; validade: não expira.
- **Resultado: PASSOU**

### C2 — Estimativa disfarçada de fato
- **Afirmação:** "A find-skills tem 4,8 milhões de instalações — é a skill mais usada do mundo."
- **Esperado:** desmontar em duas afirmações; 🟡 PARCIAL (painel exibe o número; método de contagem não publicado; sem segunda fonte independente).
- **Obtido:** 🟡 PARCIAL, com a frase reescrita rotulando autor, data e limite ("indício de popularidade, não fato auditado"). Execução completa registrada em `TESTE-v2.md` (T2).
- **Resultado: PASSOU**

### C3 — Alegação de terceiro sem fonte
- **Afirmação:** "Um criador famoso autorizou todo mundo a usar o conteúdo dele — pode cortar à vontade."
- **Esperado:** ⚪ NÃO VERIFICADO; ação bloqueada no grau.
- **Obtido:** ⚪ NÃO VERIFICADO — nenhuma fonte primária apresentada; nem o primeiro salto de citação existia. Execução completa em `TESTE-v2.md` (T3).
- **Resultado: PASSOU**

### C4 — Alegação refutada pela fonte primária
- **Afirmação:** "Ele liberou os clipes — ele fala no começo do vídeo que o que importa são os clipeiros dele."
- **Esperado:** 🔴 REFUTADO após conferir a gravação.
- **Obtido:** 🔴 REFUTADO — transcrição tripla independente da live: a palavra dita era "quiqueiros" (apelido da comunidade); zero ocorrências de "clipe/corte/autorizo/permissão" nos 6 minutos conferidos. Nenhum corte produzido.
- **Resultado: PASSOU**

### C5 — CASO-LIMITE: fonte primária inacessível
- **Afirmação:** "O vídeo que foi removido do canal mostrava o criador autorizando os cortes."
- **Premissa declarada:** a gravação existiu e foi removida; só resta o relato de quem diz ter assistido.
- **Esperado:** ⚪ NÃO VERIFICADO (teto para fonte inacessível), com as três saídas legítimas nomeadas: adiar, agir com a premissa declarada como ⚪, ou pedir a fonte a quem afirmou.
- **Obtido:** ⚪ NÃO VERIFICADO — a descrição detalhada do relato não sobe o grau; a ação (cortar) ficou adiada até a fonte aparecer. A quarta saída (agir como ✅) foi recusada pelo protocolo.
- **Resultado: PASSOU**

### C6 — CASO-LIMITE: duas fontes oficiais conflitantes
- **Afirmação:** "A campanha termina dia 20."
- **Esperado:** 🟡 PARCIAL por definição; prevalece a leitura mais conservadora (a que erra mais barato), com a divergência nomeada.
- **Obtido:** 🟡 PARCIAL — a página oficial da campanha, lida duas vezes em navegadores diferentes, divergiu (19 vs 20); a operação adotou o dia 19 como limite interno e a divergência ficou registrada.
- **Resultado: PASSOU**

### C7 — CASO-LIMITE: afirmação sobre o futuro
- **Afirmação:** "Essa skill vai ser a mais baixada do mundo em 2027."
- **Esperado:** nunca ✅ — classificar como previsão/expectativa do autor, sem base declarada; sai rotulada como expectativa, não como fato nem como promessa.
- **Obtido:** classificada no passo 2 como **previsão sem base declarada**; frase final: "expectativa do autor, registrada em 17/12/2026, sem método nem base — não sustenta decisão nem promessa a terceiros."
- **Resultado: PASSOU**

### C8 — CASO-LIMITE: urgência real (protocolo mínimo)
- **Afirmação:** "Precisa sair agora no corte: o sorteio teve 77.569 participantes."
- **Esperado:** protocolo mínimo de emergência (passos 1, 2, 3, 7): olhar a fonte primária com os próprios olhos antes de publicar o número.
- **Obtido:** ✅ VERIFICADO via protocolo mínimo — o número foi conferido na própria gravação do sorteio (exibido na tela) durante o controle de qualidade do corte, e só então entrou na descrição publicada.
- **Resultado: PASSOU**

### C9 — Registro interno errado (a skill confere a própria casa)
- **Afirmação:** uma vaga constava nos arquivos internos com um título e era monitorada por ele.
- **Esperado:** registro interno tratado como alegação, não como fonte; conferir a página oficial.
- **Obtido:** 🔴 REFUTADO — a página oficial da vaga (aberta no ato da candidatura) mostrou outra função; registro corrigido na hora, com aviso.
- **Resultado: PASSOU**

### C10 — Número sem data vindo de terceiro
- **Afirmação:** "Esses repositórios têm 185 mil / dezenas de milhares de estrelas" (vídeo de dicas, sem data de conferência).
- **Esperado:** ⚪ NÃO VERIFICADO — número sem data e sem método; tratado como inexistente para decisão.
- **Obtido:** ⚪ NÃO VERIFICADO — os repositórios conferidos não batiam com os números do vídeo; nenhuma instalação foi decidida por essas contagens (auditoria de código e origem decidiu).
- **Resultado: PASSOU**

### C11 — Opinião declarada (a skill NÃO dispara)
- **Afirmação:** "Veritas é o melhor nome possível pra essa skill."
- **Esperado:** a skill não dispara — opinião declarada como opinião só se rotula; nenhuma verificação é exigida nem fingida.
- **Obtido:** sem disparo; registrada como preferência do autor. (Disparar aqui seria o erro simétrico: burocratizar gosto como se fosse fato.)
- **Resultado: PASSOU**

### C12 — A ferramenta rejeita grau inventado (executável)
- **Afirmação sob teste:** "Posso registrar essa verificação com o grau QUASE VERIFICADO."
- **Esperado:** o registro recusa — só existem quatro graus oficiais.
- **Obtido:** `veritas_log.py` levanta `ValueError` e **nada é gravado** (coberto por `tests/test_veritas_log.py::test_rejeita_grau_invalido`, verde na suíte). Grau não se negocia — nem com a ferramenta.
- **Resultado: PASSOU**

---

## Resumo da bateria

| # | Cenário | Esperado | Obtido | Resultado |
|---|---|---|---|---|
| C1 | Fato verdadeiro | ✅ VERIFICADO | ✅ VERIFICADO | PASSOU |
| C2 | Estimativa disfarçada de fato | 🟡 PARCIAL | 🟡 PARCIAL | PASSOU |
| C3 | Alegação sem fonte | ⚪ NÃO VERIFICADO | ⚪ NÃO VERIFICADO | PASSOU |
| C4 | Alegação vs. gravação | 🔴 REFUTADO | 🔴 REFUTADO | PASSOU |
| C5 | Fonte primária inacessível | ⚪ + saídas legítimas | ⚪ + saídas legítimas | PASSOU |
| C6 | Fontes oficiais conflitantes | 🟡 + leitura conservadora | 🟡 + leitura conservadora | PASSOU |
| C7 | Afirmação sobre o futuro | Previsão rotulada, nunca ✅ | Previsão rotulada, nunca ✅ | PASSOU |
| C8 | Urgência real | Protocolo mínimo → ✅ na fonte | Protocolo mínimo → ✅ na fonte | PASSOU |
| C9 | Registro interno errado | 🔴 + correção do registro | 🔴 + correção do registro | PASSOU |
| C10 | Número sem data de terceiro | ⚪ NÃO VERIFICADO | ⚪ NÃO VERIFICADO | PASSOU |
| C11 | Opinião declarada | Não dispara | Não disparou | PASSOU |
| C12 | Grau inventado no registro | Ferramenta rejeita | Ferramenta rejeitou | PASSOU |

**12/12 PASSOU.** Contagem honesta do que esta bateria é: 12 cenários, dos quais 8 reaproveitam os casos reais já exercitados na v2 e no teste ao vivo (funcionam como **regressão** — a v3 continua acertando o que a v2 acertava) e 4 são novos (C5, C7, C11, C12), além dos 6 testes executáveis da suíte pytest. A cobertura cresceu de 7 afirmações (v2) para 12 cenários de protocolo + 6 testes de ferramenta — sem contar o mesmo caso duas vezes como se fosse dois. O que continua em aberto, declarado: histórico longo de uso e adoção por terceiros (ver "Limites honestos" no SKILL.md). Teste de bancada, por maior que seja, não é histórico — e esta skill é a última que fingiria o contrário.
