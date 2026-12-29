# Histórico de mudanças

## 2026-12-29 (5) — Menu simétrico
- Os dois grupos do menu ocupam a mesma largura, com a mesma distância das bordas e da logo.

## 2026-12-29 (4) — Menu alinhado
- Itens do menu centralizados com a logo nos dois lados; "Gestão · interno" em uma linha; espaçamento menor entre 941 e 1180 px.

## 2026-12-29 (3) — Fotos comprimidas
- 803 fotos da inauguração: lado maior 4000 px, JPEG q82 (16,2 GB → 1,5 GB). Originais seguem no Drive. Padrão dos próximos álbuns (comprimir-lib.php no servidor, usado por baixar.php).

## 2026-12-29 (2) — Fotos da inauguração
- 803 originais (18/11: 226; 19/11: 296; 20/11: 281; 16,2 GB) em fotos.stammhauspub.com.br, baixadas do Drive pelo servidor (baixar.php fora da pasta pública; agendamento removido ao concluir).
- Álbuns do site usam miniaturas; o toque abre o original. Lista de nomes em site/eventos/<slug>.json.

## 2026-12-29 — Fotos: álbuns
- Álbum "O Casarão" com as fotos que já estavam na seção; álbuns das noites de inauguração de 18, 19 e 20/11 (fotos em breve).

## 2026-12-28 — Fotos: subseção de eventos (Pagode no Casarão, 27.12.26)

- /fotos/ ganha "Eventos"; cada evento tem página própria (`EVENTOS` em site/build_site.py + pasta site/eventos/<slug>/).
- Fotos publicadas na resolução original, sem redimensionar nem recomprimir (138 de 138).

## 2026-12-27 (3) — calendário de reservas: bandas sem reserva online e dias fechados

- Causa: noites com "reservas do público = NÃO" na Programacao eram filtradas fora de `dados` (calendário de reservas), enquanto o painel de gestão e a página Programação as mostravam (ex.: Asgard 08/01, Peppers Plane 16/01).
- Agora aparecem no calendário marcadas "Sem reserva online" (sem clique; o servidor segue recusando reserva).
- Dias fechados (FECHADO na Programacao ou padrão dom/seg/ter) aparecem como "Fechado" no calendário (`fechados` em `dados`).

## 2026-12-27 (2) — programação do site: mostra até 180 dias à frente

- Causa: a página Programação usava a mesma janela das reservas (30 dias), então bandas de fevereiro (Carnaval, Hardways, Pink Remember) não apareciam.
- A programação pública agora lista as noites abertas dos próximos 180 dias (`PROG_DIAS_PUB_`); as reservas continuam limitadas a reserva_antecedencia_dias.

## 2026-12-27 (1) — reservas online por noite: aceitando / não aceitando; lista do pagode (27/12) encerrada

- Programacao, coluna R (`reservas online`: ABERTAS / ENCERRADAS; vazio = pelo horário de corte do dia). Painel de gestão, em Editar programação: "Reservas online desta noite" (Aceitando / Não aceitando).
- Não aceitando: a noite continua no site marcada como encerrada, o servidor recusa novas reservas/nomes (mensagem sem horário, com WhatsApp) e quem já está na lista não é afetado. Registrado na auditoria (Encerrou/Reabriu reservas online).
- Noite 27/12 (pagode): padrão encerrada no código (`encerrada: true`); a marcação da coluna R, se preenchida, prevalece.
- Testes: e2e38 cobre encerrar/reabrir; demais testes de lista usam coluna R = ABERTAS.

## 2026-12-25 (1) — promoter: Regina (@regina_stawas), link ?lista=regina; fotos Samara e Maria Caluana

## 2026-12-24 (3) — novo promoter: Aécio (@aecioribeiro1987), link ?lista=aecio

## 2026-12-24 (2) — novo promoter: Maria Caluana (@_caluanna), link ?lista=caluana

## 2026-12-24 (1) — novo promoter: Samara (@samarabileski), link ?lista=samara

## 2026-12-23 (13) — novo promoter: Bila (@fabiaanelisboa), link ?lista=bila

## 2026-12-23 (12) — promoter: nome e foto maiores (formulário e seleção)

## 2026-12-23 (11) — promoter Monique (@moniqueli.ma_) com foto

## 2026-12-23 (10) — 27/12: nomes na lista só até as 12h do dia (corte por noite em NOITES_ESPECIAIS_)

## 2026-12-23 (9) — 27/12: mulheres com nome na lista antecipada, free o dia todo

## 2026-12-23 (8) — clicar no card do dia 27 abre a escolha de promoter (sai o bloco no fim da página)

## 2026-12-23 (7) — card: reservas encerradas, mas com lugares disponíveis

## 2026-12-23 (6) — botões das listas dos promoters dentro do card do dia 27 (no desktop, bloco sob o calendário)

## 2026-12-23 (5) — lista: removidos textos de máximo por reserva e de limite online

## 2026-12-23 (4) — /reservas/: botões das listas dos promoters; nome do promoter em destaque

## 2026-12-23 (3) — textos da lista falam em "dia" (evento é de dia)

## 2026-12-23 (2) — lista: celular obrigatório, nome/celular únicos, banda Pagonejo
- Noite de lista exige celular de todos os nomes; nome ou celular já em qualquer lista da noite (qualquer promoter) é bloqueado.
- Linha do show: "Pagode ao vivo com a banda Pagonejo".

## 2026-12-23 — listas por promoter (27/12)
- `PROMOTERS_` (Comum): Fabi, Vanessa, Mari. Link: `/reservas/?lista=<slug>`; abre direto o formulário da noite de lista com cabeçalho do promoter (foto `site/promoters/<slug>.jpg` ou inicial).
- Planilha Reservas, coluna Q `promoter`; herdado ao adicionar pessoas; painel mostra tag, contagem por promoter e promoter nos PDFs.
- Testes: e2e38, ui38.

## 2026-12-21 (5) — 27/12 detalhes da noite; 24/12 sem horário de show
- 27/12: show 15h30; linhas (chope em dobro 14–16h, pagode ao vivo, regras Elas/Eles, espumante p/ 5 mulheres) no ingresso e na página Programação; a entrada R$ 25 da planilha deixa de ser exibida (as regras estão nas linhas).
- 24/12: sem horário de show (oculto no ingresso e na Programação).

## 2026-12-21 (4) — show do 27/12 prevalece sobre a planilha
- A Programacao já tinha linha do 27/12 (Pagode no Casarão, show 14:00, entrada R$ 25); o show definido em `NOITES_ESPECIAIS_` (16:30) agora tem prioridade. Ingresso da lista mostra a entrada quando há valor.

## 2026-12-21 (3) — 27/12: show 16:30 e chopp em dobro
- Noite especial 27/12: show 16:30 e adicional "Chopp em dobro das 14h às 16h" (Programacao tem prioridade se preencher show/adicional); ingresso da lista mostra Abertura, Show e Vagas.

## 2026-12-21 (2) — 27/12 abre às 14h
- `NOITES_ESPECIAIS_['2026-12-27']` com `abre: '14h'`.

## 2026-12-21 — domingo 27/12 em modo lista; couvert mais claro
- `NOITES_ESPECIAIS_['2026-12-27'] = {lista: true}`: a noite é criada/aberta automaticamente (não depende da aba Programacao; FECHADO a desliga), sem reserva de mesa nem escolha de ambiente; o público insere nome(s) na lista (mesmos limites, protocolo e cancelamento).
- Programação/ingresso: couvert agora diz "Consumindo R$ 100 ou mais por pessoa, não paga o couvert".

## 2026-12-19 (4) — reserva é solicitação
- Textos do formulário, comprovante e avisos do site deixam claro que é uma solicitação de reserva e que não garante mesa automaticamente.

## 2026-12-19 (3) — limite 18h e noite de 24/12
- Padrão de `reserva_limite_hora` agora 18:00.
- Noites especiais (`NOITES_ESPECIAIS_` em Comum.src.gs): 24/12/2026 abre às 23h e a reserva vale até 00h; exibido no calendário, ingresso, programação do site e comprovante.

## 2026-12-19 (2) — limite de reservas online passa para 19h
- Padrão de `reserva_limite_hora` agora 19:00 (textos do site e testes ajustados). A validade da reserva ("vale até as 20h") não mudou.

## 2026-12-19 — reservas online até as 20h, data/hora da reserva e ambiente como preferência
- Reservas online encerram às 20h do dia da noite (Config `reserva_limite_hora`, padrão 20:00; a chave antiga `reserva_encerra_as` deixou de ser usada). Depois disso o site e o servidor orientam falar no WhatsApp (47) 99250-5290 (botão no aviso).
- Data e hora em que a reserva foi feita (coluna A da aba Reservas) aparecem no painel, na lista de portaria e nos PDFs (alfabético: na linha da 1ª pessoa; por grupo: no cabeçalho do grupo).
- Textos do formulário, aviso de sucesso, ingresso e programação: escolha térreo/andar superior é preferência, sujeita à disponibilidade.
- Testes: tests/e2e36.js (rodar com FAKE_AT e EXPECT, ver fakedate2.js).

## 2026-12-17 — croqui de mesas e sugestão de lugares no painel
- "Definir mesa" abre o croqui (src/croqui.jpg) com as mesas clicáveis, ocupação da noite (mesas já atribuídas em outras reservas do mesmo dia) e sugestões conforme tamanho do grupo e ambiente escolhido.
- Capacidades em MESAS (src/Painel.html), informadas por Felipe; mesas 1 a 4 podem ser juntadas (+3 lugares por mesa adicional). Mesa do palco sem capacidade definida (não é sugerida).
- Testes: tests/e2e35.js.

## 2026-12-17 — observações na reserva e mesa no painel
- Formulário público: campo "Observações" (opcional, até 300 caracteres); gravado na coluna O da aba Reservas (1ª pessoa da reserva).
- Painel de gestão: botão "Definir mesa" por reserva (coluna P, todas as pessoas da reserva; pessoas incluídas depois herdam a mesa); observação e mesa aparecem na reserva e na lista impressa.
- Testes: tests/e2e34.js.

## 2026-12-11 — reservas encerram às 18h45 e avisos de confirmação
- Reservas online do próprio dia são encerradas às 18:45 (Config `reserva_encerra_as`, padrão 18:45): a noite aparece como "Reservas encerradas" e o servidor recusa reservas e inclusão de pessoas após o horário (a recusa orienta a vir sem reserva).
- Avisos na home de reservas, no formulário, na tela de confirmação e na Programação: reserva e escolha térreo/andar superior confirmadas pela equipe; reservas atendidas por ordem de chegada. Botão "Enviar reserva"; tela final "Recebemos a sua reserva!".
- Teste: tests/e2e33.js.

## 2026-12-08 — texto "Sem couvert"
- "Entrada livre" trocado por "Sem couvert" (site, cards, reserva, painel, WhatsApp e ingresso), para não confundir com o couvert artístico.

## 2026-12-08 — adicional opcional da noite (Open Wine)
- Programacao: nova coluna Q "adicional opcional da noite" (texto livre, até 90 caracteres, ex.: "Open Wine opcional: R$ 79,90 por pessoa"). Editável no painel (Editar programação → "Adicional opcional"). Aparece no card da noite da página Programação, no aviso de entrada da reserva e no texto de entrada do painel; não entra na receita estimada.
- Reservas: título da tela inicial e textos sem referência à inauguração; cabeçalho do site na página de reservas. Site: página Cardápio.

## 2026-12-07 — nova política de entrada
- Quarta e quinta: entrada livre. Sexta e sábado com banda ao vivo: couvert artístico de R$ 20 ou consumação de R$ 100 por pessoa; show pontualmente às 22h (novo horário padrão de sex/sáb); quem sair antes do show não paga couvert. Noite com valor próprio na coluna P da Programacao (evento especial) usa esse valor (0 = livre). Outros dias: `valor_ingresso` da Config.
- Config: novas chaves `couvert_artistico` (20) e `consumacao_minima` (100), editáveis na planilha; a regra vale sem precisar preencher a Programacao.
- Site: página Programação com o bloco "Como funciona a entrada" e a entrada de cada noite; cards/tickets e calendário das reservas mostram "Livre" ou "Couvert R$ 20"; aviso na reserva e texto do ingresso/WhatsApp seguem a regra. Painel: placeholder do valor da noite mostra a regra da casa, linha "Entrada" na noite, texto do WhatsApp atualizado.
- Testes: e2e32 (política), e2e27/e2e28 ajustados; e2e9 (convites por WhatsApp) arquivado.


## 2026-11-25 — operação só com reservas
- Fim da lista de convidados: a lotação, o painel, a lista de portaria e os relatórios vêm só da aba Reservas. Removidos a página de convidados (/convidados/ redireciona para /reservas/), busca de nomes, sincronização da lista, convites/lembretes por WhatsApp e métricas de acesso do convite.
- Legado: `Legado.src.gs` migra os convites da inauguração para Reservas (protocolo G###, coluna N "origem" = legado · …): confirmado → uma linha por pessoa (titular e acompanhante, status Confirmado); sem resposta/recusa → status Cancelado. Idempotente, roda sozinha no gatilho de 5 min, com conferência de pessoas. Cartão "Legado dos convites" no painel e botão "Apagar abas Convidados e Confirmacoes" (só se a conferência bater; guarda antes uma cópia em abas ocultas, sem exigir novo acesso ao Drive). Legado não aparece na consulta do público nem trava celular em reservas novas.
- Entrada bonificada (Reservas col M = 'Sim'), por pessoa: na nova reserva ("para todos"), ao incluir pessoas, e no painel por pessoa/reserva (`gReservaBonificar`). Ocupa vaga, mas não entra na entrada estimada (pagantes × valor); aparece no calendário, na noite, na lista de portaria (PDF) e no texto do WhatsApp.
- Aba Lotacao: novas colunas "entradas bonificadas" e "total comprometido".
- Testes: e2e31 (legado, bonificada, painel). Testes do fluxo de convidados movidos para tests/legacy-convidados (não rodam).


## 2026-11-24 (5)
- Reserva pública: quantidade de pessoas agora é digitada (1 até o máximo/vagas); pede só o celular do TITULAR e o nome completo das demais pessoas (celular das demais fica vazio na planilha; só o titular entra na fila de WhatsApp). "Adicionar pessoas" na consulta também pede só nomes.
- Gestão interna: "Incluir pessoas" na reserva aceita vários nomes de uma vez (um por linha, celular opcional após ";"), função `gReservaPessoas`; valida tudo antes de gravar.
- Testes atualizados (e2e2/4/7/11/21/30).

## 2026-11-24 (4)
- Consultar/cancelar reserva: botão "Adicionar mais pessoas" (rota `adicionarPessoas`, exige nome+celular do titular). Mantém protocolo, noite e ambiente; respeita máximo por reserva, vagas e duplicidade de nome/celular; novas pessoas entram na fila de WhatsApp. Teste: e2e30.

## 2026-11-24 (3)
- Tickets da programação: barra inferior com 4 campos iguais (Abertura, Show, Entrada, Vagas), fonte ajustada para caber no celular.
- Artes dos tickets: prontas (Rock Grande, Diego Küchler) em assets/cards; demais atrações buscam dinamicamente na pasta do Drive (rota `arte`, por nome do artista, cache; logo + 2 fotos; sem pasta/imagem = ticket de texto).
- Reserva: escolha obrigatória de ambiente (Térreo mais perto do palco / Andar superior mais calmo), gravada em Reservas col L, exibida no resumo, consulta, painel e PDF. Não incluído nas reservas internas da equipe.
- Testes: e2e29; e2e2/e2e19 ajustados.

## 2026-11-24 (2)
- Valor da entrada 0 = grátis (diferente de vazio, que usa o padrão 40): o site mostra "entrada grátis" na lista e no calendário e "Entrada gratuita nesta noite" na reserva; texto de WhatsApp do painel e ingresso (modelos novos) também.

## 2026-11-24
- Valor da entrada por noite: campo "Valor da entrada (R$)" na edição da programação (coluna P da aba Programacao); vazio = padrão 40 (`valor_ingresso`). Vale para o site (lista e reserva), resumo da reserva, texto do WhatsApp do painel, receita estimada e ingresso (marcador `{{VALOR}}` nos modelos novos). O valor acompanha a atração ao mudar de data.

## 2026-11-23 (3)
- Página pública de reservas mais rápida: carrega só as noites abertas de hoje até +30 dias (sem passado e sem noites distantes); resposta em cache de 25 s (limpo a cada reserva/cancelamento); `?p=programacao` com a mesma janela.
- PC (≥900 px): calendário domingo→sábado, clicável; celular: lista vertical.

## 2026-11-23 (2)
- Horário do show por noite: padrão 20:30 (qua/qui) e 21:30 (sex/sáb); ajustável no painel (Editar programação › Horário do show; vazio/igual ao padrão = padrão). Programacao, coluna O. Aparece no dia do painel e no ingresso do site; vai junto ao mudar a data. `showPadrao_`.
- Reservas do público: até 10 pessoas (`max_pessoas_reserva` padrão 10) e aviso no formulário: acima disso, falar com a equipe pelo WhatsApp (link com mensagem pronta).
- Testes: `e2e25`; `e2e2`/`e2e6`/`e2e18` ajustados para 10; legados e2e2/e2e4 rodam com `fakedate17.js`.

## 2026-11-23
- Reservas (site): corrigido página sem noites. O backend devolvia as noites, mas o ingresso só tinha arte para os dias 18–21 (`BANDAS`) e as demais saíam vazias. Noites sem arte própria agora têm ingresso de texto (atração, estilo, data, abertura 18h, vagas). Texto de abertura deixou de citar "18 a 21 de novembro"/"quatro noites". Teste `e2e24`.

## 2026-11-22
- Painel › editar programação: campo "Data da atração" (move atração e contratação para outro dia; convidados e reservas já feitos ficam no dia original; destino com atração é recusado; não aceita data passada). Novo `gDiaMover`.
- Contratação: checkbox "Refeição" (banda sem consumação que janta a comida da equipe). Programacao, coluna M.
- Calendário do painel começa no domingo.
- Dias fechados: "Situação do dia" Aberto/Fechado (Programacao, coluna N). Padrão: domingo, segunda e terça fechados; linha com atração é aberta; dia fechado pode ser reaberto como exceção. Dia fechado sai do site e recusa reservas do público.
- Site: exibe a programação aberta e aceita reservas só dos próximos 30 dias (Config `reserva_antecedencia_dias`, padrão 30); noites além disso aparecem como "Reservas a partir de dd/mm"; servidor recusa reserva fora da janela.
- Testes: `e2e23`; os testes passam a rodar com relógio fixo (`node -r ./fakedate.js`, 19/11/2026) e o mock da planilha ganhou `clearContent` e 15 colunas.

## 2026-11-19 (6)
- Painel › dia: exportação da lista de portaria (convidados + reservas do dia) em duas opções: "Exportar PDF em ordem alfabética" e "Exportar PDF por grupo de reserva" (cada convite ou reserva como bloco, com celular, ordenado pelo titular). Nomes de arquivo `lista-portaria-alfabetica-AAAA-MM-DD` e `lista-portaria-por-grupo-AAAA-MM-DD`. "Imprimir lista" segue alfabética.
- Teste `e2e22`.

## 2026-11-19 (5)
- Painel › Nova reserva (equipe): campo "Número de pessoas" que abre a lista de nome e celular na quantidade pedida; sem limite por reserva para a equipe (teto de segurança de 300; o limite de `max_pessoas_reserva` vale só para o público). Celular opcional (se informado, mantém o formato e a checagem de repetição). Incluir/editar pessoa em reserva existente também sem limite e com celular opcional.
- Teste `e2e21`.

## 2026-11-19 (4)
- Correção: a página estática de confirmação (`/convidados/`) falhava com erro S99 ao confirmar/recusar/atualizar presença, porque essas três funções não estavam na lista do `doPost`. Liberadas; teste `e2e19` agora verifica que toda função chamada pelas páginas está na lista.

## 2026-11-19 (3)
- Painel › editar dia: campo "Lotação desta noite" (exceção à regra). Vale só para a noite; vazio volta ao teto padrão da Config (`teto_por_noite`). Guardado na coluna L da aba Programacao; só perfil GESTAO altera e a mudança vai para a Auditoria.
- Lista, reservas do público, trava de "lotado", mover convidado e cartões/PDF do painel passam a usar o teto da própria noite.
- Teste `e2e20`.

## 2026-11-19 (2)
- Painel › Convites por WhatsApp: botão "Enviar lembrete" ao lado de "Enviar convite" para quem ainda não confirmou (inclui quem recebeu só o convite físico, desde que tenha telefone) e "Lembrete de horário" para quem já confirmou.
- Mensagem de lembrete de confirmação reescrita: calorosa, avisa que convites sem resposta até as 14h do dia serão considerados desistência (Config `confirmar_ate`, padrão agora 14h).
- Novo fluxo "Lembretes de horário": mesa guardada até as 20h, depois oferecida a outros clientes; envio registrado na coluna O da aba Convidados.

## 2026-11-19
- Correção da tela branca no navegador embutido do Instagram/WhatsApp: páginas de reservas (`/reservas/`) e confirmação (`/convidados/`) agora são HTML estático no GitHub Pages e falam com o Apps Script por `fetch` POST (`doPost`, lista fechada de rotas `ROTAS_`). O Apps Script continua servindo as mesmas páginas como alternativa (`google.script.run`).
- Teste `e2e19`.

## 2026-11-15
- Landing page de redirecionamento (`index.html`, GitHub Pages) para o QR code, pois o tiny.cc bloqueou o link do Apps Script.
- Cards "ingresso vintage" por noite (papel/tinta); Lonesome Capitain com foto vertical; Hardways em faixa larga; Rodrigo Seidel com "e banda".
- Opção "Não poderei ir"; correção de fuso/data (quarta, 18/11); rodapé com endereço, telefone e crédito.
- Texto da landing do formulário: "Semana de Inauguração".

## Parte 2 — reservas do público + métricas
- Novo projeto público (`apps-script/publico`): reservas de 1 a 4 pessoas (nome completo e celular de todas), R$ 40,00 pagos na comanda, válida até 20h; sem busca nem lista de convidados.
- Mesma planilha, abas novas: `Reservas`, `Lotacao` (painel), `Acesso` (tokens das métricas).
- Teto de 81 pessoas/noite: convidados da lista são garantidos; "Não vai"/cancelamentos liberam vaga; ao atingir o teto a noite fica LOTADA.
- Página de métricas no projeto dos convidados (`?p=metricas&k=TOKEN`), acesso por token individual (aba `Acesso`).
- Código dividido em `Comum` + módulos; `build.py` gera os dois projetos.

## Parte 3 — painel de gestão
- Nova página `?p=gestao&k=TOKEN` (projeto dos convidados): lotação por noite, confirmados/pendentes/não vão/público, e gestão por noite (mudar convidado ou reserva de dia, incluir convidado excepcional, editar status e nomes, criar/cancelar reserva, incluir/editar/remover pessoa).
- Acesso: token da aba `Acesso` + coluna G "gestão (SIM/NÃO)"; link em H. Toda gravação sob lock e registrada na aba `Auditoria`.
- Alterações que passam do teto de 81 exigem confirmação explícita ("Confirmar mesmo assim") e ficam marcadas como [forçado].
- Texto da home: "chopes artesanais" → "chopp de qualidade".

## Parte 4 — ingresso por WhatsApp (desligado por padrão)
- Fila `Whats` (Comum), envio no projeto público (`Whats.src.gs`): ingresso em imagem (Slides → PNG), Drive por dia, API da Meta, template com imagem.
- Ganchos em reserva, confirmação, cancelamento e gestão; cartão "Ingressos por WhatsApp" no painel de gestão (status e Reenviar).
- Roteiro de ativação em `docs/WHATSAPP.md`.

## Parte 5 — painel único com login
- Métricas e gestão numa só página: `<url dos convidados>?p=painel` (links antigos `?p=metricas|gestao` abrem a mesma página).
- Acesso por usuário e senha (aba `Usuarios`: usuario, nome, perfil GESTAO/CONSULTA, ativo SIM/NÃO, senha inicial). No primeiro acesso a pessoa define a própria senha (mín. 8; guardada só como hash com salt). Nova senha inicial na planilha = reset.
- Sessão de 6 h; 5 erros bloqueiam o usuário por 15 min; ativo=NÃO derruba a sessão na hora. CONSULTA vê tudo e não altera.
- Removidos: tokens (`Acesso`) e "Gerar tokens". `Metricas.src.gs` → `Setup.src.gs`.
- Painel: layout de computador (≥1024 px) com KPIs em 5 colunas, noites em grade (2 colunas; 4 em telas ≥1500 px), lista de pessoas ao lado de WhatsApp/movimentações/auditoria (coluna lateral fixa), cabeçalho fixo e hover; celular inalterado.

## Parte 6 — Agenda perpétua
- Painel vira calendário mensal (de hoje em diante, sem limite): cada dia mostra atração, lotação/teto, lista e público; clique abre o detalhe do dia (ingresso, KPIs, convidados, reservas, WhatsApp).
- Dias novos: "+ abrir dia" (GESTAO) grava na aba Programacao (chave AAAAMMDD; as 4 noites da inauguração mantêm a chave 18–21). Coluna F "reservas do público" (SIM/NÃO; vazio = SIM) controla se o dia aparece na página pública. Página pública lista só dias abertos e futuros.
- Exportar lista de portaria: PDF (gListaPdf, qualquer usuário logado) e "Imprimir lista"; nomes da lista + reservas, ordem alfabética, coluna OK.
- Login do painel com a logo padrão branco e dourado e "Área restrita"; /painel/ no site abre o login direto (iframe).
- Testes: e2e6.js (23 verificações).

## Parte 7 — envio manual do ingresso por WhatsApp (sem depender da Meta)
- Painel, detalhe do dia: botão "WhatsApp" por pessoa (convidados: titular e acompanhante; reservas do público: cada pessoa). Abre o WhatsApp do pub com o número e a mensagem prontos (noite, atração, protocolo; reserva traz validade e valor); a equipe só toca em enviar.
- `estadoGestao_` passa a devolver `prot` (C+linha) do convidado confirmado.
- Teste novo: `tests/e2e7.js`.

## Parte 8 — lista da equipe → banco oficial, telefones e convites por WhatsApp
- `src/Lista.src.gs`: harmonização da planilha de trabalho "Lista de convidados" com a aba Convidados (telefone em J, tipo do convite em K, envio em L). Aplica só o seguro (telefones válidos, pessoas novas com noite definida, "+1" que ganhou nome) e escreve o resto na aba `Harmonizacao`. Idempotente. Menu Stammhaus > Sincronizar lista de convidados; botão no painel.
- Painel: tela "Convites WhatsApp" (filtros, KPIs, botão por pessoa com mensagem pronta, registro de envio, desfazer). Editar convidado ganha celular.
- `gConviteMarcar`, `gSincronizarLista`; `estadoGestao_` devolve tel, tipo, env.
- Dados de pessoas (telefones) NÃO ficam no repositório: a lista é lida da planilha na hora.
- Revisão da harmonização (lista reajustada pela equipe): casamento por grafia (Maicon/Maycon, Hoffman/Hoffmann), por apelido com mesmo sobrenome e noite (Beto/Roberto Olsen) com nome da lista em busca_extra; "+1" da lista vira acompanhante = 1 no banco e a linha do acompanhante que tinha nome (e a lista não traz mais) é removida se ainda não respondeu. `sincronizarListaAgora` roda sem menu.
- Parte 9 (convites por WhatsApp pela API, projeto público): `processarConvitesWhats` (gatilho de 1 min, 15 por rodada, máx. 200/dia) envia o template de convite (Marketing, `convite_inauguracao`: nome, noite, atração, acompanhante) a quem tem celular válido (col J) e coluna L vazia; grava L (data) e M (situação: ENVIADO · wamid / ERRO n / FALHOU). Liga/desliga em Config `convites_ativo`. `instalarConvitesWhats`, `resumoConvitesWhats`, `testeConviteWhats`. Teste: tests/e2e9.js.

- Painel de gestão: celular digitado sem máscara (47996015131, +55…) é normalizado para (47) 99601-5131 antes de validar (status do convidado, edição, reservas). Teste: tests/e2e10.js.
- Painel (calendário): barra superior com pessoas listadas, convidadas (convite enviado), confirmadas e entrada estimada; removido 'dias com programação'; cada dia mostra listadas/convidadas/confirmadas.
- Reservas do público: máximo de 2 pessoas por reserva (teto fixo no código, vale mesmo se Config max_pessoas_reserva for maior).
- Site: página inicial enxuta (sem parreiral/Kaffee, Heineken resumida, sem último box); nova aba Programação lê as noites da planilha via ?p=programacao do projeto do público.

Atenção (deploy do projeto do público): apps-script/publico/Code.gs vem com o marcador __SHEET_ID__; antes de colar no editor, troque pelo ID real da planilha (build.py --sheet-id) ou o projeto perde o acesso à planilha.
- Painel > Convites WhatsApp: botão 'Exportar todos (PDF)' (convidados por noite com status, celular, pessoas, titular/acompanhante e envio). Teste: tests/e2e13.js.

## Correção: nomes parecidos e convites duplicados
- `nomesIguais_` agora é estrito (palavras iguais ou foneticamente idênticas): Helon ≠ Heron. O titular digitando o próprio nome tem precedência sobre outros convites (`regrasUnicidade_`/`pontuaTitular_`).
- Sincronização da lista (`Lista.src.gs`): mesmo celular + mesma noite + nome com grafia parecida (palavras de 6+ letras com 1 letra de diferença) = mesma pessoa; não cria convite novo e remove duplicata já existente (mantém o mais antigo, nome vai para busca_extra).
- Testes: e2e14 (lista), e2e15 (unicidade).

## Mesma pessoa em mais de uma noite
- Inclusão no painel só barra nome duplicado na MESMA noite; confirmação e sincronização da lista tratam nome+noite (e2e16).

## Contratação das atrações (interno)
- Programacao colunas G-K: cachê, nº integrantes, consumação/integrante, estadia, transporte. Só perfil GESTAO recebe (`contrato` em estadoGestao_); não é lido pelo projeto público. Modal "Editar programação" + resumo com custo total no detalhe do dia. Teste e2e17.

## Reservas até 8 pessoas (hiperparâmetro) + lembrete de confirmação
- `max_pessoas_reserva` (aba Config) agora manda: padrão 8, limite de segurança 20; migração única do valor antigo 2 -> 8 em prepararReservas. Nova chave `confirmar_ate` (12h).
- Painel > Convites WhatsApp > "Lembretes de confirmação": só convidados sem resposta, mensagem pedindo confirmação até as 12h do dia do evento, envio semi-automático por wa.me; registro na coluna N da aba Convidados (`gLembreteMarcar`). Testes e2e18.
- Deploy do projeto PÚBLICO exige trocar `__SHEET_ID__` pelo ID real.

## Seletor de quantidade pelas vagas
- Página pública mostra só as quantidades que cabem (1 até min(vagas restantes, máx. por reserva)); servidor já recusava excesso (sem_vagas). Teste em e2e2.
