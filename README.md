# Veritas — no claim becomes an action until it passes the source

**EN — The problem:** every agent skill in the world teaches an agent to *do* things — write, code, sell, design, publish. None of them forces the agent to check whether what it is about to repeat is **true**. Veritas is that missing skill: a universal, pre-action claim-verification protocol. It isolates the exact claim, classifies it (verifiable fact / estimate / opinion / third-party allegation), traces the **primary source**, checks date, scope and conditions, cross-checks an independent source when the error would be expensive, grades confidence — ✅ VERIFIED · 🟡 PARTIAL · ⚪ UNVERIFIED · 🔴 REFUTED — and **rewrites the claim at exactly the level the evidence supports**. It ships with an executable registry (`scripts/veritas_log.py`, stdlib-only Python) so every verification accumulates into measurable evidence, a source-hierarchy guide and a worked-examples bank. Born on 2026-12-17 from four real cases in a single day — including a clip authorization that triple transcription **refuted** before it could cost a channel a strike. Full protocol in [`SKILL.md`](SKILL.md) (Portuguese).

---

## O problema

Todas as skills do mundo ensinam o agente a **fazer**: escrever, programar, vender, desenhar, publicar, automatizar. Nenhuma obriga a **conferir se o que se está prestes a repetir é verdade**. A Veritas é essa skill. Ela não produz conteúdo, código nem vendas — ela protege tudo o que as outras skills produzem, interceptando a afirmação **antes** de ela virar publicação, envio, registro ou decisão.

A regra de ouro:

> **Uma afirmação só pode sustentar uma ação no nível de certeza que a sua fonte primária sustenta — nem um grau acima.**

## O protocolo em 8 passos

1. **Isole a afirmação exata** — uma frase, uma linha, respondível com "verdade" ou "mentira" diante de um documento.
2. **Classifique** — fato verificável, estimativa, opinião ou alegação de terceiro. Cada tipo tem um tratamento; opinião só se rotula, alegação vale zero até a fonte.
3. **Rastreie a fonte primária** — quem produziu o fato, onde está o registro original, quando. Limite: 2 saltos de citação ou 1 tentativa direta; esgotou, é ⚪.
4. **Confira data, escopo e condições** — a maioria dos erros é verdade fora do escopo: um "sim" de outubro não autoriza um ato de dezembro.
5. **Cruze com uma segunda fonte independente** — quando o erro é caro (irreversível, público, com dinheiro ou reputação de terceiro). Independente = origem distinta, não endereço distinto.
6. **Gradue a confiança e cite a evidência** — grau sem evidência é só outra opinião.
7. **Reescreva a afirmação no nível que a evidência sustenta** — o passo que transforma verificação em proteção. Nunca deixe a frase sair um grau mais forte que o grau atribuído.
8. **Registre, com validade** — todo ✅ expira conforme o tipo de fato; dentro da validade, consulta-se o registro em vez de reverificar.

Antes do protocolo, uma **árvore de decisão de 10 segundos** escolhe o nível: COMPLETO, LEVE ou PULAR. E para urgência real existe o **protocolo mínimo de emergência** (passos 1, 2, 3 e 7) — pressa encurta o protocolo ao essencial, nunca a zero.

## Os graus

| Grau | Significado | Efeito |
|---|---|---|
| ✅ **VERIFICADO** | Fonte primária conferida, dentro da data e do escopo | Pode sustentar ação |
| 🟡 **PARCIAL** | Parte confirmada, parte aberta | Sustenta ação só na parte confirmada |
| ⚪ **NÃO VERIFICADO** | Fonte primária inacessível ou inexistente até agora | Pode ser citado *como não verificado*, nunca como fato |
| 🔴 **REFUTADO** | A fonte primária contradiz a afirmação | A afirmação morre; quem a repetiu é avisado com a evidência |

## Evidência de nascimento — os casos reais de 17/12/2026

A Veritas não nasceu de teoria. Nasceu de quatro verificações feitas num único dia de operação real:

1. **A autorização que não existia (🔴).** Alegava-se que um criador havia liberado clipes das suas lives — "ele fala no começo do vídeo". A gravação foi transcrita com três modelos independentes: a palavra dita era **"quiqueiros"** (apelido da comunidade), não "clipeiros", e não havia nenhuma autorização nos trechos conferidos. Nenhum corte foi produzido; um canal inteiro não correu risco de strike.
2. **O prazo que divergia por um dia (🟡).** A página oficial de uma campanha, lida duas vezes, divergiu no dia final (19 vs 20). A operação adotou o dia mais cedo como limite interno — errar esse prazo custaria a janela de premiação inteira.
3. **O registro errado nos próprios arquivos (🔴).** Uma vaga era monitorada com um título copiado para os registros internos; a página oficial, aberta no ato da candidatura, mostrou que era **outra função**. Registro corrigido na hora.
4. **Os números de estrelas que não se confirmaram (⚪).** Um vídeo de dicas atribuía contagens espetaculares a repositórios; os repositórios reais não batiam. Nenhuma decisão de instalação usou esses números.

## Medição de efeito

Desde a v3, toda verificação é registrada em `registro/verificacoes.csv` pela ferramenta `scripts/veritas_log.py`, que valida o grau (só entram os quatro oficiais) e gera as estatísticas:

```bash
python3 scripts/veritas_log.py resumo --registro registro/verificacoes.csv
```

**Estado inicial (17/12/2026, 11 verificações reais):** 3 ✅ · 4 🟡 · 2 ⚪ · 2 🔴 — **taxa de rebaixamento de 72,7%**: em 8 de cada 11 afirmações, a frase que chegou não sustentava a ação no nível em que foi dita. É o começo de um histórico, declarado como começo — não uma estatística de marketing.

## Testes

- **Bateria de protocolo:** 12 cenários em [`TESTE-v3.md`](TESTE-v3.md) — **12/12 PASSOU**, incluindo os casos-limite (fonte primária inacessível, fontes oficiais conflitantes, afirmação sobre o futuro, urgência real, opinião que não deve disparar a skill, grau inventado rejeitado pela ferramenta).
- **Suíte executável:** `python3 -m pytest tests/` — **6 testes, todos verdes** (adicionar entrada válida, normalização de grau, rejeição de grau inválido, rejeição de campo vazio, resumo correto, registro inexistente).
- Histórico: [`TESTE-v2.md`](TESTE-v2.md) (bateria da v2) e [`ANALISE-v1.md`](ANALISE-v1.md) (a auditoria que gerou a v2).

## Como instalar

**Manualmente:** copie a pasta inteira da skill (com `SKILL.md`, `scripts/`, `references/`, `registro/` e `tests/`) para o diretório de skills do seu agente — por exemplo `~/workspace/custom-skills/veritas/` ou o diretório equivalente da sua ferramenta — e ela passa a disparar pelos gatilhos descritos no `SKILL.md`.

**Via skills.sh:** quando este repositório estiver publicado no diretório skills.sh, a instalação é `npx skills add Sampaio12/veritas`. (Enquanto a publicação não acontece, use a cópia manual acima.)

Depois de instalar, rode a suíte para conferir a ferramenta: `python3 -m pytest tests/`.

## Estrutura

```
veritas/
├── SKILL.md                    # o protocolo completo (v3.0.0)
├── README.md                   # esta vitrine
├── CHANGELOG.md                # v1 → v2 → v3
├── LICENSE                     # MIT — Marcelo Sampaio Rego
├── ANALISE-v1.md               # auditoria estrutural que gerou a v2
├── TESTE-v2.md                 # bateria de funcionamento da v2
├── TESTE-v3.md                 # bateria expandida da v3 (12 cenários)
├── scripts/
│   └── veritas_log.py          # registro + medição (só biblioteca padrão)
├── tests/
│   └── test_veritas_log.py     # 6 testes pytest da ferramenta
├── registro/
│   └── verificacoes.csv        # o histórico de verificações (começa com 11 reais)
└── references/
    ├── guia-fontes.md          # hierarquia de fontes e fontes disfarçadas
    └── banco-exemplos.md       # 12 exemplos trabalhados, ≥2 por grau
```

## Limites honestos

- A Veritas **gradua** confiança; não fabrica certeza onde a fonte primária não existe. ⚪ é um resultado legítimo.
- Ela não verifica o futuro: previsões entram como estimativas com base declarada e saem rotuladas.
- O histórico de efeito começou em 17/12/2026 — é jovem, e este README não o apresenta como mais do que é. Nenhum resultado é prometido ou garantido: o que a skill promete é um **processo** — nenhuma afirmação vira ação sem passar pela fonte.

## Licença

MIT — © 2026 Marcelo Sampaio Rego. Ver [`LICENSE`](LICENSE).
