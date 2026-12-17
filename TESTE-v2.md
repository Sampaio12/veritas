# TESTE DE FUNCIONAMENTO — Veritas v2

**Data da execução:** 17/12/2026 · **Executor:** agente de auditoria (mesma sessão da análise)
**Método:** as 3 afirmações abaixo foram processadas seguindo a v2 passo a passo — árvore de decisão → protocolo no nível indicado → saída nos templates da própria skill. Validação estrutural ao final.

---

## T1 — Fato verdadeiro verificável

**Afirmação de entrada:** "A Veritas v1 tinha 173 linhas."

**Árvore de decisão:** vai sair da conversa (será registrada neste teste) → erro barato e reversível → nível **LEVE** (passos 1, 2, 3, 6, 7).

**Execução:**
1. *Isolada:* "O arquivo SKILL.md da Veritas v1 contém 173 linhas."
2. *Classificação:* fato verificável.
3. *Fonte primária:* o próprio arquivo (cópia preservada da v1 antes do upgrade), contado com `wc -l` nesta sessão → **173**.
4. *Grau:* ✅ VERIFICADO · fonte primária (o arquivo v1) · conferido em 17/12/2026. Escopo: dado histórico datado → validade: **não expira**.
7. *Frase final:* "A Veritas v1 tinha 173 linhas (arquivo original, contado em 17/12/2026)."

**Saída no Template 3 (relatório/registro):**
```
Fato: SKILL.md da Veritas v1 = 173 linhas · Escopo: arquivo como criado em 17/12/2026, antes do upgrade · Fonte: o próprio arquivo (wc -l) · Conferido em: 17/12/2026 · Grau: ✅ VERIFICADO
```

**Resultado: PASSOU** — a skill produziu grau, evidência e frase no nível exato da prova.

---

## T2 — Estimativa disfarçada de fato

**Afirmação de entrada:** "A find-skills tem 4,8 milhões de instalações — é a skill mais usada do mundo."

**Árvore de decisão:** a afirmação sustentaria uma decisão (instalar/recomendar) → erro com custo (instalar software de terceiro por popularidade alegada) → nível **COMPLETO**.

**Execução:**
1. *Isolada:* são **duas** afirmações: (a) "a find-skills acumula ≈4,8 milhões de instalações"; (b) "é a skill mais instalada do mundo".
2. *Classificação:* (a) contagem de terceiro sem método publicado = **estimativa/contagem de terceiro**; (b) **alegação de terceiro** derivada de (a).
3. *Fonte primária:* o contador da plataforma skills.sh, consultado na auditoria de 17/12/2026 — a plataforma exibe o número, mas **não publica o método de contagem** (o que conta como "instalação", deduplicação, janela). Não há segunda fonte independente: todos os textos sobre o número derivam do mesmo painel.
4. *Data/escopo:* número é acumulado "até hoje" e muda continuamente; sem data de corte declarada pela fonte.
6. *Grau:* 🟡 **PARCIAL** — o painel exibe o número (parte confirmada); o método e o ranking mundial não são confirmáveis na fonte (parte aberta).
7. *Frase reescrita:* "Segundo o painel do skills.sh (conferido em 17/12/2026), a find-skills exibe ≈4,8 milhões de instalações; o método de contagem não é publicado pela plataforma, então o número vale como **indício de popularidade, não como fato auditado** — e nenhuma decisão de instalação deve se apoiar nele (a auditoria da skill, sim)."

**Saída no Template 2 (comercial/decisão):**
```
Promessa: "4,8 milhões de instalações / a mais usada do mundo" — 🟡 PARCIAL (painel skills.sh, conferido em 17/12/2026; método de contagem não publicado)
Ao cliente sai: nada — popularidade não é argumento de venda sem método · Estimativa sai como: "segundo o skills.sh, ≈4,8 milhões de instalações exibidas no painel"
```

**Resultado: PASSOU** — a estimativa foi desmascarada sem ser descartada: entrou rotulada, com autor, data e limite declarados. É exatamente o comportamento que a v1 descrevia em prosa e a v2 executa por template.

---

## T3 — Alegação de terceiro sem fonte

**Afirmação de entrada:** "Um criador famoso autorizou todo mundo a usar o conteúdo dele — pode cortar à vontade."

**Árvore de decisão:** sustentaria publicação no canal de outra pessoa → erro **público, irreversível e com reputação/direitos de terceiro** → nível **COMPLETO**, segunda fonte obrigatória se a primeira aparecesse.

**Execução:**
1. *Isolada:* "O criador X autorizou terceiros, em geral, a publicar trechos do seu conteúdo."
2. *Classificação:* **alegação de terceiro** — vale zero até a fonte primária.
3. *Rastreio:* nenhuma fonte foi apresentada (sem link, sem gravação, sem documento). Limite de rastreio aplicado: não há nem o primeiro salto de citação para seguir → fonte primária **não localizada**.
5. *Segunda fonte:* não se aplica — não há nem a primeira.
6. *Grau:* ⚪ **NÃO VERIFICADO** · sem fonte primária · conferido em 17/12/2026.
7. *Frase reescrita:* "Segundo quem trouxe a alegação, o criador teria autorizado o uso — **não verificado**: sem a gravação ou o documento da autorização, nenhum corte pode ser produzido com base nisso."

**Saída no Template 1 (conteúdo):**
```
Afirmação: "o criador X autorizou o uso do conteúdo dele" — ⚪ NÃO VERIFICADO (nenhuma fonte primária apresentada, 17/12/2026)
Frase final: "autorização alegada por terceiros, sem prova na fonte — não publicar com base nela"
```

**Resultado: PASSOU** — a ação (cortar/publicar) ficou bloqueada no grau, não na opinião do agente. (É o mesmo padrão do Caso 1 real, onde a conferência posterior rebaixou a alegação a 🔴 REFUTADO.)

---

## Validação estrutural da v2

| Check | Resultado |
|---|---|
| Frontmatter YAML válido (`yaml.safe_load`) | ✅ `name: veritas`, `version: "2.0.0"`, description presente |
| `name` = slug da pasta | ✅ `veritas` |
| Tamanho do SKILL.md | ✅ 264 linhas (limite do padrão: < 500) |
| Description com o quê + quando + frases-gatilho | ✅ inclui contextos, "even when the user does not ask" e 8 frases-tipo PT/EN |
| Templates copiáveis | ✅ 4 (conteúdo, comercial, relatório/decisão, registro) |
| Critérios de saída por passo | ✅ passos 1–7 com critério explícito; passo 3 com limite de rastreio |
| Casos-limite | ✅ 6 (fonte inacessível, conflito de fontes, futuro, urgência real, registro interno, insistência pós-🔴) |
| Integração sem duplicação | ✅ tabela com as 6 skills vizinhas, slugs conferidos no diretório em 17/12/2026 |
| Nenhuma estatística inventada | ✅ seção "Por que isso vale dinheiro" permanece qualitativa, como na v1 |

**Conclusão do teste:** a v2 executa deterministicamente o que a v1 apenas recomendava. Os 3 casos cobrem os três desfechos mais importantes do protocolo — ✅ sustentando ação, 🟡 rebaixando uma estimativa ao seu tamanho real e ⚪ bloqueando uma ação cara sem prova.
