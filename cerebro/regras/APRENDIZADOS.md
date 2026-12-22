# Aprendizados (diário de testes)

Regra: depois de cada teste (criativo, página, oferta, campanha, mineração), Claude registra uma linha aqui. Antes de criar algo novo de marketing, Claude lê este arquivo. O mais novo fica em cima.

Formato:
`AAAA-MM-DD | Produto | O que testou | Resultado (números) | Venceu ou perdeu | Por quê | Próximo passo`

## Regras que já se provaram
(Quando o mesmo padrão vencer 2 ou mais vezes, ele sobe para cá como regra.)
- Formato nativo novo vence layout de anúncio: chat com notas de voz e split-screen race (16/11/2026, 2 testes que venceram).
- Cobrir o rosto ou o celular da criadora no UGC perde. Intercut com cena full-screen de app ganha (16/11/2026, 2 testes: v1 perdeu, v3 venceu).
- Campanha de Meta otimizada para o evento final (depósito, cadastro) traz resultado. Campanha que otimiza para clique não traz cadastro (Bolão, 10/10/2026, 1 teste; confirmar em outro).
- Foto orgânica de iPhone ou Pinterest vence IA e stock polido (16/11/2026, 1 teste; já é preferência declarada).

## Registro
- 2026-11-17 | Máquina de Conteúdo | piloto de cortes 9:16 (cartões genéricos, voz crua, corte no meio da frase) | sem número; "ridículo" | perdeu | falta de edição por categoria | refazer com estilo de edição por categoria e legenda de uma cor
- 2026-10-21 | Bolão | campanhas isoladas de R$25/dia por criativo | CA 7D-03 publicou 2; CA 7D-02 bloqueada por verificação do anunciante | parcial | documento de anunciante | regularizar conta antes de testar
- 2026-10-14 | Bolão | estrutura de campanha, semana 07 a 13/10 (CA 7D-02) | cadastro R$10,42 (campanhas de cadastro); conversa R$2,84 (DIRETO CONVERSAS R$1,93; DIRETO ZAP R$6,58); depósito R$1,36; CPC R$0,45; CPM R$17,53 | sem veredito | misturou cadastro e mensagem | separar em campanhas
- 2026-10-13 | Bolão | cadastro via Videos | R$7,43 por cadastro no Meta; R$8,47 com imposto de 14% | — | medido | comparar com DEPOSITOS
- 2026-10-12 | Bolão | Videos CTA (visual sugestivo) | publicado, desfecho não registrado | em aberto | risco alto de reprovação | verificar status
- 2026-10-10 | Bolão | otimização para DEPOSITOS vs cliques | só DEPOSITOS gerou cadastro: 6 a R$57,84 por cadastro | venceu: DEPOSITOS | cliques atraem quem clica | otimizar para depósito
- 2026-10-10 | Bolão | "Imagens Mascote" | rejeitado pela Meta (motivo não lido) | perdeu | reprovação | ler o motivo antes de reenviar
- 2026-09-02 | Bolão | pixel Purchase = depósito (auditoria) | depósito real de R$6 validou o evento no Test Events | venceu | gatilho AJAX | manter
- 2026-08-25 | DZI | roteiro local vs VSL gravada | sem número | VSL gravada venceu | arquivo local divergente (5 alimentos vs 8) | usar a VSL gravada como fonte
- 2026-08-13 | TanpzWhisper | Claude vs modelo local para limpar ditado | Claude 8,8 s; local 1 a 2 s | venceu: local | velocidade | manter local
