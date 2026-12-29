import html
def t(pt,en): return f'<span class="pt">{pt}</span><span class="en">{en}</span>'
def cab(n,pt,en): return f'<p class="num">{n} · {t(pt,en)}</p>'
nums=[
 ('+60 mil','60k+','Leads gerados','Leads generated','Em três meses nos canais da Arena Afiliados, operação de time em que eu conduzia aquisição e conversão.','In three months across Arena Afiliados channels, a team operation where I ran acquisition and conversion.','c1'),
 ('+35 mil','35k+','Registros no funil','Sign-ups through the funnel','Leads que viraram registro no mesmo período, de maio a julho de 2026.','Leads that became sign-ups in the same period, May to July 2026.','c2'),
 ('10M+','10M+','Visualizações orgânicas','Organic views','Em um mês, com o sistema de conteúdo e a identidade visual de uma conta de 2,8 milhões de seguidores.','In one month, with the content system and visual identity of an account with 2.8 million followers.','c3'),
 ('R$ 10 → R$ 3','R$10 → R$3','Custo por lead','Cost per lead','Caiu de cerca de R$ 10 para menos de R$ 3 no canal de Telegram de um influenciador da agência.','Dropped from around R$10 to under R$3 on the Telegram channel of one of the agency&#39;s influencers.','c4'),
 ('+20 mil','20k+','Pessoas no canal','People in the channel','Entraram no mesmo canal depois que a conversão da entrada foi corrigida e a campanha ganhou escala.','Joined that same channel after the entry conversion was fixed and the campaign scaled.','c5'),
 ('2º lugar','2nd place','Hackathon','Hackathon','Hackathon Brasil com Médicos Sem Fronteiras e ThoughtWorks, como UX designer do time.','Hackathon Brasil with Doctors Without Borders and ThoughtWorks, as the team&#39;s UX designer.','c6'),
]
skills=[
 ('Growth Design','Growth Design','Aquisição · Ativação · Retenção · Funil de ponta a ponta','Acquisition · Activation · Retention · End-to-end funnel'),
 ('Páginas e conversão','Pages and conversion','Landing pages · Sites de serviço · Copy · CTA · Celular primeiro','Landing pages · Service websites · Copy · CTA · Mobile first'),
 ('Automação e CRM','Automation and CRM','n8n · Make · SendPulse · WhatsApp (API oficial) · E-mail · Telegram · Segmentação de base','n8n · Make · SendPulse · WhatsApp (official API) · Email · Telegram · List segmentation'),
 ('Criativos com IA','AI creatives','Estáticos · Motion · Vídeo · Roteiro · Teste de mensagem','Static ads · Motion · Video · Scripts · Message testing'),
 ('Conteúdo','Content','Sistema de formatos · Timing · Distribuição · Identidade visual','Format systems · Timing · Distribution · Visual identity'),
 ('Web','Web','HTML e CSS · Next.js · Framer · Webflow · Figma','HTML and CSS · Next.js · Framer · Webflow · Figma'),
 ('Produto','Product','Fluxos · Onboarding · Interface','Flows · Onboarding · Interface'),
 ('Jeito de trabalhar','How I work','Hipótese antes da tela · Métrica depois da entrega · Autonomia','Hypothesis before the screen · Metrics after delivery · Ownership'),
]
career=[
 ('Growth Designer | Zippi','Growth Designer | Zippi','out 2026 – hoje','Oct 2026 – Present','Fintech de crédito para pequenos empreendedores.','A credit fintech for small business owners.',
  ['Crio anúncios para mídia paga em estático, motion e vídeo, da ideia à peça final.','Desenvolvo conceitos, roteiros e copies para testar diferentes mensagens com o público.','Montei um fluxo de produção com IA para criar mais peças e variações em menos tempo.','Uso os resultados dos testes para decidir os próximos criativos.'],
  ['I create paid media ads in static, motion and video, from the idea to the final piece.','I develop concepts, scripts and copy to test different messages with the audience.','I built an AI production workflow to make more pieces and variations in less time.','I use test results to decide the next creatives.']),
 ('Growth Designer | Grupo Dupla','Growth Designer | Grupo Dupla','out 2024 – set 2026','Oct 2024 – Sep 2026','Agência de performance para influenciadores do mercado esportivo. Entrei como designer e virei dono dos números de uma das operações: marca, site, aquisição, conversão, réguas automatizadas em WhatsApp, e-mail e Telegram, e conteúdo.','A performance agency for influencers in the sports market. I joined as a designer and came to own the numbers of one of its operations: brand, website, acquisition, conversion, automated journeys on WhatsApp, email and Telegram, and content.'),
 ('Web Designer | All Nations','Web Designer | All Nations','nov 2021 – out 2024','Nov 2021 – Oct 2024','Desenhei a experiência de um grande e-commerce B2B e ajustei o fluxo de compra com base nos dados de conversão. Também participei do rebranding da marca do grupo.','Designed the experience of a large B2B e-commerce and refined the purchase flow based on conversion data. I also took part in rebranding the group.'),
 ('Formação e certificações','Education and certifications','Uninter · Google · Meta','Uninter · Google · Meta','Tecnólogo em Design Gráfico pela Uninter e técnico em Informática. Certificações Google Analytics e Meta Blueprint.','Associate degree in Graphic Design from Uninter and a technical diploma in IT. Google Analytics and Meta Blueprint certifications.'),
]
def gal(itens,rot_pt,rot_en):
    return '<p class="rot rev">'+t(rot_pt,rot_en)+'</p><div class="galeria rev">'+''.join(f'<a href="img/{f}.jpg" target="_blank" rel="noopener"><img src="img/{f}.jpg" alt="{html.escape(a)}" width="{w}" height="{h}" loading="lazy"></a>' for f,a,w,h in itens)+'</div>'
G_ARENA=gal([('arena-marca','Logo e identidade visual da Arena',1400,527),('arena-site','Site da Arena',1400,349),('arena-lp1','Landing page de afiliada',1081,760),('arena-lp2','Peça de campanha de afiliado',608,760),('arena-lp3','Identidade de campanha de afiliado',608,760),('arena-lp5','Landing page de afiliado',1081,760)],'Marca da Arena, site e páginas dos afiliados. Arraste para o lado.','Arena brand, website and affiliate pages. Swipe sideways.')
G_ARENA+='<a class="elo rev" href="https://www.arenaafiliados.com.br/" target="_blank" rel="noopener">'+t('Ver o site da Arena','See the Arena website')+' ↗</a>'
G_DUPLA=gal([('dupla-1','Resumo do mês no Instagram: 11 milhões de visualizações',464,760),('dupla-2','Post da Dupla Aposta',454,760),('dupla-3','Post da Dupla Aposta',474,760),('dupla-4','Post da Dupla Aposta',456,760),('dupla-5','Post da Dupla Aposta',454,760),('dupla-6','Post da Dupla Aposta',454,760)],'O resumo do mês e alguns dos posts. Arraste para o lado.','The monthly summary and some of the posts. Swipe sideways.')
def case(i,tp,te,sp,se,cp,ce,solp,sole,resp,rese,extra=''):
    lis=lambda xs:''.join(f'<li>{x}</li>' for x in xs)
    return f'''<section class="s caso" id="case{i}"><div class="w">
  <h2 class="rev">{t(tp,te)}</h2><p class="lead rev">{t(sp,se)}</p>
  <div class="tri">
    <div class="col rev"><h3>{t('Contexto','Context')}</h3><p>{t(cp,ce)}</p></div>
    <div class="col rev"><h3>{t('O que eu fiz','What I did')}</h3><ol class="pt">{lis(solp)}</ol><ol class="en">{lis(sole)}</ol></div>
    <div class="col rev"><h3>{t('Resultado','Results')}</h3><ul class="pt">{lis(resp)}</ul><ul class="en">{lis(rese)}</ul></div>
  </div>{extra}
</div></section>'''
cases=[
 case(1,'+60 mil leads e +35 mil registros em três meses para uma agência de influenciadores','60k+ leads and 35k+ sign-ups in three months for an influencer agency',
  'Na Arena Afiliados eu respondia por toda a comunicação visual, da marca da agência às páginas de cada afiliado, e depois passei a conduzir o funil.','At Arena Afiliados I owned all visual communication, from the agency brand to each affiliate&#39;s pages, and later came to run the funnel.',
  'A Arena é uma agência de performance que conecta influenciadores a campanhas de marcas. Cada influenciador tinha audiência própria, e o resultado dependia de post avulso e do relacionamento de cada um. Sem sistema, a conversão oscilava de uma semana para a outra.',
  'Arena is a performance agency that connects influencers to brand campaigns. Each influencer had their own audience, and results depended on one-off posts and personal relationships. With no system, conversion swung from week to week.',
  ['Marca: criei o logo, a identidade visual e o site da Arena.','Afiliados: identidade visual e landing pages de cada influenciador, cada um com a sua cara.','Funil: ofertas, mecânicas de incentivo e fluxos automatizados em Telegram e WhatsApp, do clique ao registro.'],
  ['Brand: I created Arena&#39;s logo, visual identity and website.','Affiliates: visual identity and landing pages for each influencer, each with its own look.','Funnel: offers, incentive mechanics and automated flows on Telegram and WhatsApp, from click to sign-up.'],
  ['+60 mil leads gerados nos canais','+35 mil registros de maio a julho de 2026','Recorde histórico de resultado mensal da agência','Trabalho de time, com a mesma máquina rodando em vários canais'],
  ['60k+ leads generated across channels','35k+ sign-ups from May to July 2026','The agency&#39;s all-time monthly record','Team effort, with the same machine running across several channels'],extra=G_ARENA),
 case(2,'Custo por lead de R$ 10 para menos de R$ 3, com mais de 20 mil pessoas no canal','Cost per lead from R$10 to under R$3, with 20k+ people in the channel',
  'Como a gente corrigiu a conversão da entrada de um canal de Telegram antes de colocar escala em cima.','How we fixed the entry conversion of a Telegram channel before scaling it.',
  'O canal de um influenciador da agência trazia lead a cerca de R$ 10. Quando o volume começou a subir, apareceu um problema: muita gente entrava e pouca seguia adiante no funil.',
  'The channel of one of the agency&#39;s influencers was bringing leads at around R$10. As volume grew, a problem showed up: many people joined and few moved further down the funnel.',
  ['Parei a escala e olhei a entrada: onde o lead chegava, o que via primeiro e o que era pedido dele.','Testei em sequência rápida vários fluxos de oferta, alguns com landing page própria.','Com a entrada convertendo, a campanha voltou a crescer com criativos novos.'],
  ['Paused scaling and looked at the entry: where the lead landed, what they saw first and what was asked of them.','Ran several offer flows in quick succession, some with their own landing page.','Once the entry converted, the campaign grew again with new creatives.'],
  ['Custo por lead de cerca de R$ 10 para menos de R$ 3','Mais de 20 mil pessoas no canal','Maior escala que esse canal já tinha alcançado','Agosto de 2026, trabalho de time'],
  ['Cost per lead from around R$10 to under R$3','More than 20k people in the channel','The largest scale that channel had ever reached','August 2026, team effort']),
 case(3,'10 milhões de visualizações orgânicas em um mês numa conta de 2,8 milhões de seguidores','10 million organic views in one month on an account with 2.8 million followers',
  'Como designer de social media da Dupla Aposta, montei um sistema de conteúdo e uma identidade visual para reativar o engajamento da conta.','As Dupla Aposta&#39;s social media designer, I built a content system and a visual identity to bring the account&#39;s engagement back.',
  'A conta tinha audiência grande e pouco ritmo. Cada post era uma decisão isolada, sem padrão visual, sem formato recorrente e sem aproveitar o calendário esportivo.',
  'The account had a large audience and little rhythm. Every post was a one-off decision, with no visual pattern, no recurring formats and no use of the sports calendar.',
  ['Identidade visual consistente, para a conta ser reconhecida no feed antes de ler o nome.','Formatos recorrentes que a audiência aprende a esperar.','Publicação atrelada a eventos ao vivo e enquetes diárias nos stories.'],
  ['A consistent visual identity, so the account is recognized in the feed before the name is read.','Recurring formats the audience learns to expect.','Publishing tied to live events, plus daily polls in stories.'],
  ['11 milhões de visualizações em março, 173% acima de fevereiro','Crescimento sem mídia paga','Rotina de conteúdo que o time seguiu tocando'],
  ['11 million views in March, 173% above February','Growth with no paid media','A content routine the team kept running'],extra=G_DUPLA),
 case(4,'Três páginas para escritórios de contabilidade de brasileiros nos EUA','Three pages for accounting firms run by Brazilians in the US',
  'Propostas de dezembro de 2026: texto, design e código, pensadas primeiro para o celular.','Proposals from December 2026: copy, design and code, built mobile first.',
  'São escritórios com nota máxima e centenas de avaliações no Google, e um site que não mostra nada disso. O cliente deles resolve tudo pelo celular e pelo WhatsApp.',
  'These firms have top ratings and hundreds of Google reviews, and websites that show none of it. Their clients sort everything out on their phones and on WhatsApp.',
  ['Primeira tela com o benefício, a prova e um botão só.','Avaliações reais do Google, serviços pela frase que o cliente diz e WhatsApp como conversão.','Identidade tirada do material de cada escritório, em HTML e CSS puro, rápido e sem dependência.'],
  ['A first screen with the benefit, the proof and a single button.','Real Google reviews, services named the way clients say them, and WhatsApp as the conversion.','Identity drawn from each firm&#39;s own material, in plain HTML and CSS, fast and dependency free.'],
  ['Três páginas montadas em três dias','Duas donas aprovaram mostrar o trabalho neste portfólio','Nenhum resultado de conversão para mostrar por enquanto'],
  ['Three pages built in three days','Two owners approved showing the work in this portfolio','No conversion results to show for now'],
  extra='''<div class="telas rev">
    <a class="desk" href="https://izza-eta.vercel.app/" target="_blank" rel="noopener"><img src="img/izza-desk.jpg" alt="Primeira tela do site da IZZA Accounting Services no computador" width="1440" height="750" loading="lazy"><span>IZZA Accounting Services ↗</span></a>
    <a class="cel" href="https://claudia-mauve-gamma.vercel.app/" target="_blank" rel="noopener"><img src="img/claudia-celular.jpg" alt="Primeira tela do site da Claudia Lima Tax &amp; Accounting no celular" width="780" height="1520" loading="lazy"><span>Claudia Lima ↗</span></a>
  </div>'''),
]
css='''
*{box-sizing:border-box;margin:0;padding:0}
:root{--fundo:#f6f5f1;--tinta:#1c1c1e;--suave:#5f5f66;--linha:#dcdad3;--acento:#e5431a;--branco:#fff;--ease:cubic-bezier(.16,1,.3,1);
--c1:#e5431a;--c2:#1f8a5b;--c3:#2d6cdf;--c4:#d99a00;--c5:#7a3fd1;--c6:#1c1c1e}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:Inter,system-ui,-apple-system,sans-serif;background:var(--fundo);color:var(--tinta);line-height:1.55;-webkit-font-smoothing:antialiased}
html[lang=pt-BR] .en,html[lang=en] .pt{display:none!important}
a{color:inherit}img{display:block;max-width:100%;height:auto}
.barra{position:fixed;inset:0 0 auto 0;z-index:30;display:flex;justify-content:space-between;align-items:center;padding:12px 16px;pointer-events:none}
.barra>*{pointer-events:auto}
.prog{position:fixed;top:0;left:0;height:3px;background:var(--acento);width:0;z-index:40}
.pill{display:flex;background:var(--branco);border:1px solid var(--linha);border-radius:999px;padding:4px;box-shadow:0 4px 14px rgba(0,0,0,.06)}
.pill a,.pill button{font:600 12px/1 Inter,sans-serif;letter-spacing:.04em;color:var(--tinta);background:none;border:0;border-radius:999px;padding:9px 14px;cursor:pointer;text-decoration:none}
.pill .on{background:var(--tinta);color:#fff}
.dots{position:fixed;right:10px;top:50%;transform:translateY(-50%);z-index:30;display:none;flex-direction:column;gap:9px}
.dots a{width:10px;height:10px;border-radius:50%;background:var(--linha);transition:.3s var(--ease)}
.dots a.on{background:var(--acento);transform:scale(1.35)}
.s{min-height:100svh;display:flex;align-items:center;padding:84px 0 56px;border-bottom:1px solid var(--linha)}
.w{width:100%;max-width:1120px;margin:0 auto;padding:0 22px}
.num{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--acento);margin-bottom:12px}
h1{font-size:clamp(44px,13.5vw,112px);font-weight:800;letter-spacing:-.035em;line-height:.95;text-transform:uppercase}
h2{font-size:clamp(28px,7.4vw,44px);font-weight:800;letter-spacing:-.025em;line-height:1.1;text-wrap:balance}
h3{font-size:17px;font-weight:700;letter-spacing:-.01em}
.lead{font-size:clamp(16px,4.3vw,19px);color:var(--suave);margin-top:12px;max-width:62ch}
.capa{text-align:center}.capa .w{display:flex;flex-direction:column;align-items:center}
.capa .cargo{font-size:clamp(18px,5vw,24px);font-weight:700;margin-top:18px}
.capa .tags{color:var(--suave);margin-top:6px;font-size:15px}
.rolar{margin-top:56px;font-size:11px;font-weight:600;letter-spacing:.2em;color:var(--suave);text-decoration:none;display:flex;flex-direction:column;align-items:center;gap:10px}
.rolar i{width:22px;height:34px;border:2px solid var(--tinta);border-radius:12px;position:relative}
.rolar i:after{content:"";position:absolute;left:50%;top:6px;width:3px;height:7px;margin-left:-1.5px;border-radius:2px;background:var(--acento);animation:rola 1.6s var(--ease) infinite}
@keyframes rola{0%{opacity:0;transform:translateY(-3px)}40%{opacity:1}100%{opacity:0;transform:translateY(10px)}}
.sobre .frase{font-size:clamp(20px,5.6vw,30px);font-weight:700;letter-spacing:-.02em;line-height:1.2;margin-top:6px;text-wrap:balance}
.sobre .txt{font-size:17px;color:var(--suave);margin-top:18px;max-width:60ch}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.chips>span{font-size:13px;font-weight:600;background:var(--branco);border:1px solid var(--linha);border-radius:999px;padding:8px 14px}
.grade{display:grid;gap:14px;margin-top:28px}
.card{background:var(--branco);border:1px solid var(--linha);border-top:4px solid var(--k);border-radius:14px;padding:18px 18px 20px}
.card b{display:block;font-size:clamp(30px,8.5vw,40px);font-weight:800;letter-spacing:-.03em;line-height:1.05;white-space:nowrap}
.card strong{display:block;font-size:16px;margin-top:6px}.card p{font-size:14px;color:var(--suave);margin-top:6px}
.hab{display:grid;gap:18px 40px;margin-top:26px}
.hab div{border-top:1px solid var(--linha);padding-top:14px}.hab p{font-size:14.5px;color:var(--suave);margin-top:4px}
.linha{margin-top:28px;border-left:2px solid var(--linha);padding-left:22px;display:grid;gap:26px}
.linha>li{list-style:none;position:relative}
.linha>li:before{content:"";position:absolute;left:-29px;top:6px;width:12px;height:12px;border-radius:50%;background:var(--tinta);box-shadow:0 0 0 4px var(--fundo)}
.linha>li:first-child:before{background:var(--acento)}
.linha em{font-style:normal;font-size:13px;font-weight:600;color:var(--acento);display:block;margin-top:2px}
.linha p{font-size:15px;color:var(--suave);margin-top:6px;max-width:70ch}
.linha ul{list-style:disc;margin-top:8px;padding-left:18px;display:grid;gap:5px;max-width:70ch}.linha ul li{font-size:15px;color:var(--suave)}
.divisor{background:var(--tinta);color:#fff;text-align:center;border:0}.divisor .lead{color:#b9b9c0;margin-inline:auto}
.tri{display:grid;gap:22px;margin-top:28px}
.col{border-left:3px solid var(--tinta);padding-left:16px}
.col p,.col li{font-size:15px;color:var(--suave)}.col h3{margin-bottom:8px}
.col ol,.col ul{padding-left:18px;display:grid;gap:8px}
.col:last-child{border-color:var(--acento)}.col:last-child li{color:var(--tinta);font-weight:500}
.rot{font-size:13px;color:var(--suave);margin-top:26px}
.galeria{display:flex;gap:12px;overflow-x:auto;margin:10px -22px 0;padding:0 22px 12px;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch}
.galeria a{flex:none;scroll-snap-align:start;border-radius:12px;overflow:hidden;border:1px solid var(--linha);background:#111}
.galeria img{height:230px;width:auto;max-width:none}
.elo{display:inline-block;margin-top:6px;font-size:15px;font-weight:700;color:var(--acento);text-decoration:none;border-bottom:2px solid currentColor;padding-bottom:2px}
.telas{margin-top:26px;display:grid;gap:14px}
.telas a{display:block;text-decoration:none;background:var(--branco);border:1px solid var(--linha);border-radius:14px;overflow:hidden;transition:transform .35s var(--ease),box-shadow .35s var(--ease)}
.telas a:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(0,0,0,.1)}
.telas img{width:100%}
.telas .cel{width:58%}
.telas span{display:block;padding:11px 14px;font-size:14px;font-weight:600}
.fim{text-align:center;border:0}.fim .w{display:flex;flex-direction:column;align-items:center}
.fim h2{font-size:clamp(40px,12vw,84px)}
.fim .nome{font-size:22px;font-weight:800;color:var(--acento);margin-top:26px}
.contatos{display:grid;gap:12px;margin-top:28px;width:100%;max-width:760px}
.contatos a{display:block;text-align:left;text-decoration:none;background:var(--branco);border:1px solid var(--linha);border-radius:14px;padding:16px 18px;transition:border-color .2s}
.contatos a:hover{border-color:var(--tinta)}
.contatos small{display:block;font-size:11px;font-weight:600;letter-spacing:.14em;color:var(--suave)}
.contatos b{font-size:16px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:14px 26px;border-radius:999px;background:var(--acento);color:#fff;font-weight:700;text-decoration:none;margin-top:26px}
.rev{opacity:0;transform:translateY(18px);transition:opacity .7s var(--ease),transform .7s var(--ease)}
.rev.on{opacity:1;transform:none}
.pw{display:inline-block;overflow:hidden;vertical-align:top;padding:.14em 0;margin:-.14em 0}
.pw>span{display:inline-block;transform:translateY(125%);transition:transform .9s var(--ease)}
.sobe.on .pw>span{transform:none}
@media (prefers-reduced-motion:reduce){.pw>span{transform:none;transition:none}.rev{opacity:1;transform:none;transition:none}.rolar i:after{animation:none}html{scroll-behavior:auto}}
@media (min-width:700px){.grade{grid-template-columns:repeat(2,1fr)}.hab{grid-template-columns:repeat(2,1fr)}.contatos{grid-template-columns:repeat(3,1fr)}}
@media (min-width:1000px){
 html{scroll-snap-type:y proximity}.s{scroll-snap-align:start;padding:96px 0 64px}
 .dots{display:flex}.barra{padding:16px 22px}.w{padding:0 56px}
 .grade{grid-template-columns:repeat(3,1fr);gap:18px}.hab{grid-template-columns:repeat(4,1fr)}
 .tri{grid-template-columns:1fr 1.25fr 1fr;gap:30px}
 .cabeca{display:flex;justify-content:space-between;align-items:baseline;gap:24px}.cabeca .num{order:2;margin:0;white-space:nowrap}
 .telas{display:flex;align-items:flex-start;gap:18px}.telas img{height:300px;width:auto;max-width:none}.telas .cel{width:auto}
 .galeria{margin-inline:0;padding-inline:0}.galeria img{height:250px}
}
'''
H=lambda n,pt,en: f'<div class="cabeca rev">{cab(n,pt,en)}<h2>{t(pt,en)}</h2></div>'
page=f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Natan Puggian | Growth Designer</title>
<meta name="description" content="Growth designer. Desenho, construo e automatizo funis de aquisição e conversão: da landing page ao fluxo de WhatsApp.">
<meta name="robots" content="noindex">
<meta property="og:title" content="Natan Puggian | Growth Designer">
<meta property="og:description" content="Aquisição, conversão e automação. Apresentação e cases.">
<meta name="theme-color" content="#f6f5f1">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231c1c1e'/%3E%3Cpath d='M19 46V18h7l12 17V18h7v28h-7L26 29v17z' fill='%23fff'/%3E%3Ccircle cx='50' cy='48' r='5' fill='%23e5431a'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<div class="prog" id="prog"></div>
<div class="barra">
  <div class="pill"><a href="#top" class="on">{t('Apresentação','Presentation')}</a><a href="#cases">Cases</a><a href="#contato">{t('Contato','Contact')}</a></div>
  <div class="pill" role="group" aria-label="Idioma"><button data-l="pt-BR" class="on">PT</button><button data-l="en">EN</button></div>
</div>
<nav class="dots" id="dots" aria-hidden="true"></nav>
<main>
<section class="s capa" id="top"><div class="w">
  <h1>Natan Puggian</h1>
  <p class="cargo">Growth Designer</p>
  <p class="tags">{t('Aquisição · Conversão · Automação','Acquisition · Conversion · Automation')}</p>
  <a class="rolar" href="#sobre"><i></i>{t('ROLE','SCROLL')}</a>
</div></section>
<section class="s sobre" id="sobre"><div class="w">
  <div class="rev">{cab('01','Sobre','About')}</div>
  <p class="frase rev">{t('Design que leva a audiência até o resultado.','Design that takes an audience all the way to results.')}</p>
  <p class="txt rev">{t('Oi, prazer! Sou o Natan Puggian, growth designer. Comecei no design gráfico, passei por identidade visual e produto, e hoje desenho, construo e automatizo funis de aquisição e conversão: da landing page ao fluxo de WhatsApp e Telegram, tudo ligado a uma métrica.','Hi, nice to meet you! I&#39;m Natan Puggian, a growth designer. I started in graphic design, moved through visual identity and product, and today I design, build and automate acquisition and conversion funnels: from the landing page to the WhatsApp and Telegram flow, all tied to a metric.')}</p>
  <p class="txt rev">{t('Gosto de resolver o problema inteiro. Por isso pergunto o porquê antes de abrir o Figma e confiro o número depois que a entrega vai para o ar.','I like solving the whole problem. So I ask why before opening Figma, and I check the numbers after the work goes live.')}</p>
  <div class="chips rev"><span>🌐 {t('100% remoto','100% remote')}</span><span>🗓️ UTC-3, BRT</span></div>
</div></section>
<section class="s" id="numeros"><div class="w">
  {H('02','Números','Key numbers')}
  <p class="lead rev">{t('Número só faz sentido com contexto. Estes são alguns resultados de onde trabalhei.','Numbers only mean something in context. Here are some results from places I&#39;ve worked.')}</p>
  <div class="grade">{''.join(f'<div class="card rev" style="--k:var(--{k})"><b>{t(a,b)}</b><strong>{t(c,d)}</strong><p>{t(e,f)}</p></div>' for a,b,c,d,e,f,k in nums)}</div>
</div></section>
<section class="s" id="skills"><div class="w">
  {H('03','Competências e ferramentas','Skills and tools')}
  <div class="hab">{''.join(f'<div class="rev"><h3>{t(a,b)}</h3><p>{t(c,d)}</p></div>' for a,b,c,d in skills)}</div>
</div></section>
<section class="s" id="trajetoria"><div class="w">
  {H('04','Trajetória','Career path')}
  <ul class="linha">{''.join(f'<li class="rev"><h3>{t(c[0],c[1])}</h3><em>{t(c[2],c[3])}</em><p>{t(c[4],c[5])}</p>'+(('<ul class="pt">'+''.join(f'<li>{x}</li>' for x in c[6])+'</ul><ul class="en">'+''.join(f'<li>{x}</li>' for x in c[7])+'</ul>') if len(c)>6 else '')+'</li>' for c in career)}</ul>
</div></section>
<section class="s divisor" id="cases"><div class="w">
  <h1 class="rev">Cases</h1>
  <p class="lead rev">{t('Quatro trabalhos, com contexto, o que eu fiz e o que saiu.','Four projects, with context, what I did and what came out of it.')}</p>
</div></section>
{''.join(cases)}
<section class="s fim" id="contato"><div class="w">
  <h2 class="rev">{t('Vamos conversar','Let&#39;s talk')}</h2>
  <p class="lead rev">{t('Design que leva a audiência até o resultado.','Design that takes an audience all the way to results.')}</p>
  <p class="nome rev">Natan Puggian</p>
  <p class="rev" style="font-weight:700">Growth Designer</p>
  <div class="contatos rev">
    <a href="https://wa.me/5521966740046" target="_blank" rel="noopener"><small>WHATSAPP</small><b>+55 21 96674-0046</b></a>
    <a href="https://www.linkedin.com/in/natan-puggian" target="_blank" rel="noopener"><small>LINKEDIN</small><b>/in/natan-puggian</b></a>
    <a href="https://www.natanpuggian.com.br" target="_blank" rel="noopener"><small>{t('SITE','WEBSITE')}</small><b>natanpuggian.com.br</b></a>
  </div>
  <a class="btn rev" href="https://wa.me/5521966740046" target="_blank" rel="noopener">{t('Chamar no WhatsApp','Message me on WhatsApp')}</a>
</div></section>
</main>
<script>
(function(){{
  var d=document,root=d.documentElement,secs=[].slice.call(d.querySelectorAll('.s')),dots=d.getElementById('dots'),prog=d.getElementById('prog');
  var salvo=null;try{{salvo=localStorage.getItem('lang')}}catch(e){{}}
  function lang(l){{root.lang=l;[].forEach.call(d.querySelectorAll('[data-l]'),function(b){{b.classList.toggle('on',b.dataset.l===l)}});try{{localStorage.setItem('lang',l)}}catch(e){{}}}}
  lang(salvo||((navigator.language||'pt').toLowerCase().indexOf('pt')===0?'pt-BR':'en'));
  [].forEach.call(d.querySelectorAll('[data-l]'),function(b){{b.addEventListener('click',function(){{lang(b.dataset.l)}})}});
  secs.forEach(function(s){{var a=d.createElement('a');a.href='#'+s.id;dots.appendChild(a)}});
  var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('on');io.unobserve(e.target)}}}})}},{{threshold:.12}});
  [].forEach.call(d.querySelectorAll('h1,h2,.frase'),function(el){{
    var letras=el.matches('.capa h1'),n=0,w=d.createTreeWalker(el,NodeFilter.SHOW_TEXT),ns=[],x;
    while(x=w.nextNode())ns.push(x);
    ns.forEach(function(tn){{
      var f=d.createDocumentFragment(),k=0;
      tn.nodeValue.split(/( +)/).forEach(function(p){{
        if(!p)return;
        if(p.charAt(0)===' '){{f.appendChild(d.createTextNode(' '));return}}
        (letras?p.split(''):[p]).forEach(function(c){{
          var o=d.createElement('span'),i=d.createElement('span');o.className='pw';i.textContent=c;
          i.style.transitionDelay=Math.min(k++*(letras?35:55),700)+'ms';o.appendChild(i);f.appendChild(o);
        }});
      }});
      tn.parentNode.replaceChild(f,tn);
    }});
    el.classList.remove('rev');el.classList.add('sobe');io.observe(el);
  }});
  [].forEach.call(d.querySelectorAll('.rev'),function(el,i){{el.style.transitionDelay=(i%4*70)+'ms';io.observe(el)}});
  var nav=[].slice.call(d.querySelectorAll('.barra .pill a'));
  function rola(){{
    var y=scrollY,h=root.scrollHeight-innerHeight;prog.style.width=(h>0?y/h*100:0)+'%';
    var at=0;secs.forEach(function(s,i){{if(s.offsetTop-innerHeight/2<=y)at=i}});
    [].forEach.call(dots.children,function(a,i){{a.classList.toggle('on',i===at)}});
    var id=secs[at].id,k=id==='contato'?2:(id==='cases'||id.indexOf('case')===0)?1:0;nav.forEach(function(a,i){{a.classList.toggle('on',i===k)}});
  }}
  addEventListener('scroll',rola,{{passive:true}});rola();
}})();
</script>
</body>
</html>
'''
assert '\u2014' not in page
import re
page=page.replace('R$ ','R$&nbsp;')
page=re.sub(r'(\d) mil\b',r'\1&nbsp;mil',page)
open('index.html','w').write(page); print(len(page))
