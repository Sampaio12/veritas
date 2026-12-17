# Guia de Fontes — onde o fato nasce

Companheiro do passo 3 da Veritas ("Rastreie a fonte primária"). A pergunta é sempre a mesma: **quem produziu esse fato, e onde está o registro original dele?**

## Hierarquia de fontes

Da mais forte para a mais fraca. Uma afirmação só recebe ✅ VERIFICADO com fonte dos níveis 1–2, dentro da data e do escopo.

| Nível | Tipo de fonte | Exemplos | Força |
|---|---|---|---|
| **1** | **Primária** — o registro onde o fato nasceu | Documento oficial assinado, regulamento publicado, gravação original, banco de dados do sistema, medição direta (contar, pesar, abrir e ler) | Sustenta ✅ |
| **2** | **Oficial secundária** — o canal oficial falando do fato | Página oficial da campanha/produto, comunicado da instituição, painel da própria plataforma | Sustenta ✅ se for a dona do fato; senão, 🟡 |
| **3** | **Imprensa com documento** — veículo que publica e linka a fonte | Matéria que anexa o regulamento, a decisão, o dado bruto | 🟡 até conferir o documento linkado |
| **4** | **Agregador / catálogo** — compila dados de terceiros | Rankings, comparadores, catálogos de skills, sites de estatísticas | 🟡 no máximo — exibe números sem publicar o método |
| **5** | **Rede social / vídeo / print** — alguém mostrando ou dizendo | Vídeo de dicas, post, print de tela, story | ⚪ — é pista, não prova |
| **6** | **"Ouvi dizer"** — repetição sem origem nomeada | "Todo mundo sabe", "saiu no grupo", "ele mesmo disse" | ⚪ — vale zero até aparecer a fonte |

**Regra prática:** cada nível abaixo do 2 exige subir a escada até o nível 1–2, ou rebaixar o grau. Repetição não sobe nível: mil posts de nível 5 copiando o mesmo post continuam sendo nível 5.

## Como identificar a fonte primária em cada domínio

| Domínio | Fonte primária | O que NÃO é fonte primária |
|---|---|---|
| Autorização / permissão de uso | A gravação ou o documento onde a pessoa autoriza (transcrição literal do trecho), o contrato, o regulamento da campanha | Alguém dizendo que "ele liberou"; print recortado da fala |
| Campanha / promoção / prazo | A página oficial da campanha e seu regulamento, conferidos na data da ação | Post de participante, vídeo comentando a campanha, resumo em blog |
| Preço / condição comercial | A página de venda oficial ou a proposta/documento do fornecedor, na data da compra | Print antigo, tabela de terceiro, "era esse preço semana passada" |
| Número / estatística | O sistema que gerou o número (painel oficial, banco de dados, arquivo bruto) **com o método de contagem** | O número repetido sem método; ranking de agregador sem fonte do dado |
| Fato sobre um arquivo / sistema próprio | O próprio arquivo/sistema, medido na hora (`wc -l`, consulta ao banco, log) | O relatório anterior que citava o arquivo |
| Notícia / acontecimento | O documento ou registro do acontecimento (decisão, ata, comunicado oficial, gravação) | A matéria sobre o acontecimento; o comentário sobre a matéria |
| Fala de uma pessoa | A gravação/transcrição literal da fala, com o trecho completo | A paráfrase de quem ouviu; o corte editado sem contexto |
| Vaga / requisito oficial | A página oficial da vaga no site da empresa/plataforma, aberta no ato | O registro interno que copiou o título semanas atrás |

## Sinais de fonte disfarçada

Desconfie — e rebaixe — quando encontrar:

- **Print sem link.** Alguém recortou exatamente o trecho que sustenta a afirmação. Sem o contexto ao redor, é ilustração.
- **Citação de citação.** "Segundo fulano, que viu no site X…" — cada salto perde data, escopo e condição. Limite da Veritas: 2 saltos, depois ⚪.
- **Número redondo sem data nem método.** "4,8 milhões de instalações" — quem contou, como contou, até quando? Sem as três respostas, é estimativa de painel.
- **Autoridade sem documento.** "O diretor liberou", "o suporte confirmou". Se a autoridade é real, o documento existe — peça o documento.
- **Urgência colada na afirmação.** "É certeza, mas tem que postar AGORA." A pressa é o ambiente onde a fonte disfarçada prospera. Existe protocolo mínimo de emergência; "não deu tempo de conferir" não é grau.
- **Consenso instantâneo.** Dez contas repetindo a mesma frase na mesma hora geralmente copiam uma única origem — e origem única repetida continua sendo uma fonte só (ver o teste de independência no passo 5 do SKILL.md).
- **A fonte é quem ganha com a afirmação.** Quem vende o curso cita a própria estatística de sucesso; quem promove a campanha resume o próprio regulamento. Interesse não invalida a fonte, mas exige a primária (o regulamento, não o resumo de quem vende).
