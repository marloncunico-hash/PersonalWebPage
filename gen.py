import json, os
T = {
 'pt': dict(
  lang='pt-BR', path='', other='/en/', otherlabel='EN', title='Marlon Cunico — P&D e Engenharia de Produto | Desenvolvimento, Industrialização e PLM',
  desc='Líder de P&D e engenharia de produto: plataformas modulares, design to cost e industrialização, com PLM e excelência operacional como diferenciais. Ph.D. pela USP, 8 patentes. Curitiba, presencial, híbrido ou remoto.',
  nav=['Resultados','O que eu resolvo','Trajetória','Formação','Contato'],
  kicker='P&amp;D · Engenharia de produto · Industrialização',
  h1='Lidero P&amp;D que chega à fábrica.',
  lead='Quase 20 anos levando produto do conceito à linha, em linha branca, autopeças, máquinas agrícolas, metais sanitários e equipamentos tecnológicos. Plataformas modulares que reduzem custo, industrialização sem retrabalho e engenharia governada em PLM, com a lista de materiais e cada mudança com dono.',
  cta1='Falar comigo', cta2='Baixar currículo', cta2href='/cv/CV_Executivo_Marlon_Cunico_PT.pdf',
  where='Onde construí isso',
  kpis=[('US$ 25 mi','de redução de custo com a modularização global de plataformas','Electrolux'),
        ('2 → 11','produtos na mesma plataforma, com NPS de 23 para 52','Infant.ID'),
        ('−83%','de refugo em três plantas, revendo especificação e processo: R$ 7 milhões por ano','Dexco'),
        ('8 patentes','de invenção depositadas, com tecnologia própria levada de TRL 6 a TRL 8','Zirconium')],
  solve_h='O que eu resolvo bem',
  solve=[('Do conceito à linha de produção','Roadmap, stage-gate enxuto, DFM e industrialização num fluxo só: protótipo, lote piloto e ramp-up com engenharia, manufatura e compras na mesma mesa.','Lavadora de 20 kg em 6 meses · Electrolux'),
         ('Custo de produto decidido no projeto','Modularização, design to cost e análise de valor por família. O custo que mais pesa costuma estar no item que nem precisava existir, ou na tolerância que ninguém sabe por que está no desenho.','US$ 25 mi · Electrolux · −83% de refugo · Dexco'),
         ('Engenharia governada em PLM','PLM, ERP e gestão de projetos implantados a partir do processo, não da ferramenta: uma lista de materiais oficial, mudança de engenharia com dono e a fábrica avisada da revisão certa.','2 implantações em 2026 · −R$ 820 mil/ano')],
  tl_h='Trajetória',
  tl=[('Ago–Out 2026','IBEG — Instituto de Bioengenharia Erasto Gaertner','Gerente Geral de Unidade','25 profissionais e nove áreas, incluindo produto e P&amp;D; PLM, CRM e gestão de projetos implantados.'),
      ('Fev–Ago 2026','Infant.ID','Head de Produto, Tecnologia e Pesquisa','Linha de 2 para 11 produtos na mesma plataforma · NPS 23→52 · chamados 42→7/mês · −R$ 820 mil/ano em sistemas.'),
      ('2020 – atual','Zirconium Equipamentos Tecnológicos','Fundador e CEO','Tecnologias proprietárias de manufatura aditiva levadas de TRL 6 a TRL 8, com custo até 20× menor e patentes depositadas. Dedicação parcial desde 2026.'),
      ('2021–2022','Senzo Health · Reino Unido','Engenheiro Mecânico Sênior / Gerente de Projetos','Plataforma Mobile Analyzer desenvolvida em seis meses.'),
      ('2019','Rebartek · HAX/SOSV, Shenzhen','Chief Technology Officer','MVP de robótica para construção em três meses.'),
      ('2013–2020','Concep3D','Diretor de Pesquisa e Tecnologia — cofundador','Mais de 20 projetos de desenvolvimento de produto para clientes industriais; faturamento +120%.'),
      ('2017–2018','Dexco — Hydra Corona','Gerente de Qualidade Assegurada','Três plantas, 60 pessoas: refugo −83% (R$ 7 mi/ano) e reclamações −73%, revendo especificação e processo junto com a engenharia.'),
      ('2010–2015','Electrolux','Engenheiro de Desenvolvimento de Produto','Modularização global de plataformas com US$ 25 mi de redução de custo; lavadora de 20 kg do conceito ao lançamento em seis meses.'),
      ('2007–2010','ZM S.A. · Altran (CNH)','Engenheiro Mecânico de Produto','Autopeças e máquinas agrícolas: 20+ produtos aprovados em três meses; Consultor Destaque CNH 2008.')],
  edu_h='Formação e produção',
  edu=[('Ph.D. em Engenharia Mecânica','USP, 2013 · dois pós-doutorados pela USP (2016 e 2018), com períodos nos Estados Unidos e na França'),
       ('Mestrado e graduação','Engenharia Mecânica e de Materiais · UTFPR, 2009 e 2006'),
       ('8 patentes · 7 livros','Patentes de invenção depositadas no INPI (2012–2024); sete livros em treze edições, em português e inglês'),
       ('Reconhecimento','BRICS Young Innovator Award 2023 · Emerald Outstanding Doctoral Research Award · bolsista DT do CNPq'),
       ('Idiomas','Português, inglês e francês fluentes · atuação profissional em 18 países')],
  c_h='Vamos conversar',
  c_p='Estou aberto a posições de coordenação, gerência ou Head de P&amp;D e engenharia de produto, em que PLM e excelência operacional façam diferença, e a projetos de diagnóstico e estruturação de P&amp;D. Presencial em Curitiba, híbrido ou remoto, com disponibilidade para viagens.',
  cv_h='Currículo', cvs=[('Executivo · 2 páginas','/cv/CV_Executivo_Marlon_Cunico_PT.pdf'),('Uma página','/cv/CV_OnePage_Marlon_Cunico_PT.pdf'),('Detalhado','/cv/CV_Detalhado_Marlon_Cunico_PT.pdf')],
  wa='Olá, Marlon. Vi seu site e gostaria de conversar.', foot='Curitiba, Paraná, Brasil'),
 'en': dict(
  lang='en', path='en/', other='/', otherlabel='PT', title='Marlon Cunico — R&amp;D and Product Engineering | Development, Industrialisation and PLM',
  desc='R&amp;D and product engineering leader: modular platforms, design to cost and industrialisation, with PLM and operational excellence as differentiators. Ph.D., University of São Paulo; 8 patents. Curitiba, Brazil — on-site, hybrid or remote.',
  nav=['Results','What I solve','Career','Education','Contact'],
  kicker='R&amp;D · Product engineering · Industrialisation',
  h1='I lead R&amp;D that reaches the factory floor.',
  lead='Nearly 20 years taking products from concept to production line, in home appliances, auto parts, agricultural machinery, sanitary fittings and technology equipment. Modular platforms that cut cost, industrialisation without rework, and engineering governed in PLM, with the bill of materials and every change owned.',
  cta1='Get in touch', cta2='Download CV', cta2href='/cv/CV_Executive_Marlon_Cunico_EN.pdf',
  where='Where I built it',
  kpis=[('US$ 25M','cost reduction through global platform modularisation','Electrolux'),
        ('2 → 11','products on the same platform, with NPS from 23 to 52','Infant.ID'),
        ('−83%','scrap across three plants by revisiting specification and process: R$ 7 million a year','Dexco'),
        ('8 patents','invention patents filed, with proprietary technology taken from TRL 6 to TRL 8','Zirconium')],
  solve_h='What I solve well',
  solve=[('From concept to production line','Roadmap, lean stage-gate, DFM and industrialisation as a single flow: prototype, pilot run and ramp-up with engineering, manufacturing and purchasing at the same table.','20 kg washer in 6 months · Electrolux'),
         ('Product cost decided in design','Modularisation, design to cost and value analysis by product family. The heaviest cost is often an item that never needed to exist, or a tolerance nobody remembers adding.','US$ 25M · Electrolux · −83% scrap · Dexco'),
         ('Engineering governed in PLM','PLM, ERP and project management deployed from the process, not the tool: one official bill of materials, engineering changes with an owner and the plant told about the right revision.','2 deployments in 2026 · −R$ 820k/year')],
  tl_h='Career',
  tl=[('Aug–Oct 2026','IBEG — Instituto de Bioengenharia Erasto Gaertner','General Manager, Business Unit','25 professionals and nine functions, including product and R&amp;D; PLM, CRM and project management deployed.'),
      ('Feb–Aug 2026','Infant.ID','Head of Product, Technology and Research','Line grown from 2 to 11 products on one platform · NPS 23→52 · tickets 42→7/month · −R$ 820k/year in systems.'),
      ('2020 – present','Zirconium Equipamentos Tecnológicos','Founder and CEO','Proprietary additive-manufacturing technologies taken from TRL 6 to TRL 8 at up to 20× lower cost, with patents filed. Part-time since 2026.'),
      ('2021–2022','Senzo Health · United Kingdom','Senior Mechanical Engineer / Project Manager','Mobile Analyzer platform developed in six months.'),
      ('2019','Rebartek · HAX/SOSV, Shenzhen','Chief Technology Officer','Construction-robotics MVP in three months.'),
      ('2013–2020','Concep3D','Director of Research and Technology — Co-founder','20+ product development projects for industrial clients; revenue +120%.'),
      ('2017–2018','Dexco — Hydra Corona','Quality Assurance Manager','Three plants, 60 people: scrap −83% (R$ 7M/year) and complaints −73%, revisiting specification and process together with engineering.'),
      ('2010–2015','Electrolux','Product Development Engineer','Global platform modularisation with US$ 25M cost reduction; 20 kg washer from concept to launch in six months.'),
      ('2007–2010','ZM S.A. · Altran (CNH)','Product Mechanical Engineer','Auto parts and agricultural machinery: 20+ products approved in three months; CNH Outstanding Consultant 2008.')],
  edu_h='Education and output',
  edu=[('Ph.D. in Mechanical Engineering','University of São Paulo, 2013 · two post-doctorates (2016 and 2018), with periods in the United States and France'),
       ('M.Sc. and B.Eng.','Mechanical and Materials Engineering · UTFPR, 2009 and 2006'),
       ('8 patents · 7 books','Invention patents filed with INPI (2012–2024); seven books in thirteen editions, in Portuguese and English'),
       ('Recognition','BRICS Young Innovator Award 2023 · Emerald Outstanding Doctoral Research Award · CNPq DT research fellow'),
       ('Languages','Fluent Portuguese, English and French · professional experience in 18 countries')],
  c_h="Let's talk",
  c_p='I am open to coordination, management or Head roles in R&amp;D and product engineering where PLM and operational excellence make a difference, and to R&amp;D diagnostic and structuring projects. On-site in Curitiba, hybrid or remote, available to travel.',
  cv_h='Résumé', cvs=[('Executive · 2 pages','/cv/CV_Executive_Marlon_Cunico_EN.pdf'),('One page','/cv/CV_OnePage_Marlon_Cunico_EN.pdf'),('Detailed','/cv/CV_Detailed_Marlon_Cunico_EN.pdf')],
  wa='Hello Marlon, I saw your website and would like to talk.', foot='Curitiba, Paraná, Brazil')
}
CSS = open('style.css').read()
from urllib.parse import quote
for k, t in T.items():
    kpis = ''.join(f'<div class="kpi"><b>{a}</b><span>{b}</span><em>{c}</em></div>' for a,b,c in t['kpis'])
    solve = ''.join(f'<article class="card"><h3>{a}</h3><p>{b}</p><span class="tag">{c}</span></article>' for a,b,c in t['solve'])
    tl = ''.join(f'<li><time>{a}</time><div><h3>{b}</h3><p class="role">{c}</p><p>{d}</p></div></li>' for a,b,c,d in t['tl'])
    edu = ''.join(f'<div class="edu"><h3>{a}</h3><p>{b}</p></div>' for a,b in t['edu'])
    cvs = ''.join(f'<a class="btn ghost" href="{h}" target="_blank" rel="noopener">{a}</a>' for a,h in t['cvs'])
    navs = ''.join(f'<a href="#{i}">{n}</a>' for i,n in zip(['resultados','resolvo','trajetoria','formacao','contato'], t['nav']))
    schema = json.dumps({"@context":"https://schema.org","@type":"Person","name":"Marlon Wesley Machado Cunico","alternateName":"Marlon Cunico","jobTitle":"R&D and Product Engineering Leader","url":"https://www.marloncunico.com/","image":"https://www.marloncunico.com/assets/img/marlon-cunico.jpg","email":"mailto:marloncunico@gmail.com","telephone":"+55 41 99670-4747","address":{"@type":"PostalAddress","addressLocality":"Curitiba","addressRegion":"PR","addressCountry":"BR"},"alumniOf":[{"@type":"CollegeOrUniversity","name":"Universidade de São Paulo"},{"@type":"CollegeOrUniversity","name":"Universidade Tecnológica Federal do Paraná"}],"sameAs":["https://www.linkedin.com/in/marlon-cunico-b2b38110"]}, ensure_ascii=False)
    html = f'''<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}">
<link rel="canonical" href="https://www.marloncunico.com/{t['path']}">
<link rel="alternate" hreflang="pt-BR" href="https://www.marloncunico.com/"><link rel="alternate" hreflang="en" href="https://www.marloncunico.com/en/">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:image" content="https://www.marloncunico.com/assets/img/marlon-cunico.jpg"><meta property="og:url" content="https://www.marloncunico.com/{t['path']}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%231e2533'/%3E%3Ctext x='32' y='42' font-family='Arial' font-weight='700' font-size='26' fill='%23f5f3ee' text-anchor='middle'%3EMC%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{schema}</script></head>
<body>
<header class="top"><div class="wrap nav"><a class="brand" href="/{t['path']}">Marlon Cunico</a><nav>{navs}<a class="lang" href="{t['other']}">{t['otherlabel']}</a></nav></div></header>
<main>
<section class="hero"><div class="wrap hero-grid">
 <div><p class="kicker">{t['kicker']}</p><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
 <div class="ctas"><a class="btn" href="#contato">{t['cta1']}</a><a class="btn ghost" href="{t['cta2href']}" target="_blank" rel="noopener">{t['cta2']}</a></div></div>
 <figure class="photo"><img src="/assets/img/marlon-cunico.jpg" alt="Marlon Cunico" width="640" height="800"></figure>
</div></section>
<section class="where"><div class="wrap"><span>{t['where']}</span><p>Electrolux · Dexco · CNH · ZM · Concep3D · Zirconium · Senzo Health · Infant.ID · IBEG</p></div></section>
<section id="resultados" class="wrap kpis">{kpis}</section>
<section id="resolvo" class="wrap"><h2>{t['solve_h']}</h2><div class="cards">{solve}</div></section>
<section id="trajetoria" class="wrap"><h2>{t['tl_h']}</h2><ol class="tl">{tl}</ol></section>
<section id="formacao" class="wrap"><h2>{t['edu_h']}</h2><div class="edus">{edu}</div></section>
<section id="contato" class="contact"><div class="wrap"><h2>{t['c_h']}</h2><p class="lead">{t['c_p']}</p>
 <div class="ctas"><a class="btn" href="mailto:marloncunico@gmail.com">marloncunico@gmail.com</a><a class="btn ghost" href="https://wa.me/5541996704747?text={quote(t['wa'])}" target="_blank" rel="noopener">WhatsApp +55 41 99670-4747</a><a class="btn ghost" href="https://www.linkedin.com/in/marlon-cunico-b2b38110" target="_blank" rel="noopener">LinkedIn</a></div>
 <h3 class="cvh">{t['cv_h']}</h3><div class="ctas">{cvs}</div></div></section>
</main>
<footer class="wrap foot">© 2026 Marlon Cunico · {t['foot']}</footer>
</body></html>'''
    os.makedirs(t['path'] or '.', exist_ok=True)
    open(os.path.join(t['path'], 'index.html'), 'w').write(html)
print('ok')
