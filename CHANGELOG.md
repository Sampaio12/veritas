# CHANGELOG — Veritas

Todas as versões nasceram em 17/12/2026, em ciclos de auditoria no mesmo dia. Formato: o que mudou e por quê.

## v3.0.0 — 17/12/2026 · Ativos executáveis e medição

A v2 era um protocolo completo, mas um **arquivo único de texto**, com **medição de efeito inexistente** e uma **bateria de 7 afirmações**. A v3 fecha as três lacunas que eram fecháveis no mesmo dia (histórico longo e adoção externa não são fabricáveis — seguem declarados como pendentes):

- **Ativos executáveis:** `scripts/veritas_log.py` (registro + estatísticas, só biblioteca padrão, com validação dos 4 graus oficiais) e suíte `tests/test_veritas_log.py` — 6 testes pytest, todos verdes.
- **Referências:** `references/guia-fontes.md` (hierarquia de fontes em 6 níveis, fonte primária por domínio, sinais de fonte disfarçada) e `references/banco-exemplos.md` (12 exemplos trabalhados, ≥2 por grau).
- **Medição de efeito:** nova seção no SKILL.md — toda verificação é registrada em `registro/verificacoes.csv`; a **taxa de rebaixamento** (🟡+⚪+🔴 ÷ total) é a métrica central. Registro semeado com as **11 verificações reais de 17/12/2026**: 3 ✅ · 4 🟡 · 2 ⚪ · 2 🔴 (taxa inicial: 72,7%).
- **Bateria expandida:** `TESTE-v3.md` com 12 cenários (inclui os 4 casos-limite formais) — 12/12 PASSOU, com a contagem de regressão × novidade declarada.
- **Passo 8 e Template 4** agora apontam para a ferramenta de registro; **auto-teste** aponta para a bateria v3 e a suíte pytest; **limites honestos** atualizados (medição começou hoje; adoção externa pendente do repositório público).

## v2.0.0 — 17/12/2026 · De recomendação a protocolo executável

Gerada pela auditoria estrutural registrada em `ANALISE-v1.md` (comparação contra o guia de criação de skills e 3 skills maduras). A v1 tinha a tese e os 4 casos reais, mas **10 lacunas** — entre elas: sem frases-gatilho literais, sem árvore de decisão, sem critério de parada por passo, templates em prosa, registro sem validade e nenhuma integração declarada com o ecossistema. A v2 ganhou:

- Description reescrita com contextos, frases-gatilho PT/EN e a cláusula anti-subdisparo ("mesmo quando o usuário não pedir verificação") + campo `version`.
- Árvore de decisão de 10 segundos (COMPLETO × LEVE × PULAR) e régua objetiva de "erro caro".
- Critério de saída em cada passo e **limite de rastreio** no passo 3 (máx. 2 saltos ou 1 tentativa direta → ⚪).
- 4 templates fechados e copiáveis; tabela de graus com um exemplo real por grau.
- **Validade/expiração do registro** por tipo de fato — fim do "✅ eterno".
- 6 casos-limite com regra operacional, incluindo o protocolo mínimo de emergência e "registro interno é alegação, não fonte".
- Tabela de integração com as 6 skills vizinhas de verificação e a regra de fronteira entre elas.
- Formato do aviso de refutação e auto-teste embutido (3 casos). Bateria executada em `TESTE-v2.md`: 3/3 PASSOU, mais 4 afirmações no teste ao vivo do mesmo dia.

## v1.0.0 — 17/12/2026 · Nascimento

Criada a pedido de Marcelo Sampaio Rego: uma skill inédita, necessária para o ser humano e para os trabalhos, a partir do panorama de todas as skills existentes. Tese fundadora: as skills ensinam a **fazer**; nenhuma obriga a **verificar** antes de agir. A v1 já trazia a regra de ouro, a taxonomia de 4 tipos de afirmação, os 4 graus, o passo distintivo (reescrever a afirmação no nível da evidência), a proporcionalidade e os **4 casos reais do dia do nascimento** — a autorização de clipes refutada por transcrição tripla, o prazo de campanha divergente, o título de vaga errado nos próprios registros e os números de estrelas não confirmados. 173 linhas.
