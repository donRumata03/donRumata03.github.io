#!/usr/bin/env python3
"""Generate two indexable HTML pages. Python standard library only."""
import html,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
D=json.loads((R/'content.json').read_text(encoding='utf-8'))
BASE='https://donrumata03.github.io'
ESC=html.escape

def a(label,url):return f'<a href="{ESC(url,quote=True)}">{ESC(label)} <span class="arrow" aria-hidden="true">↗</span></a>'
def links(items):return '<div class="links">'+''.join(a(*x) for x in items)+'</div>'


# The covers are original schematic illustrations, not experiment results.
ART_IDS={'GOLEM':'golem','Topological regularization':'topology',
         'Painter':'painter','Chord Approximator':'chord',
         'Notion → Google Calendar Sync':'calendar','VPN Lab':'network'}

def project_art(project,pre):
 slug=ART_IDS.get(project['title'])
 if not slug:
  return ''
 # Decorative SVG; the visible project title remains its accessible link.
 return (f'<div class="project-visual art-{slug}" aria-hidden="true">'
         f'<svg class="project-art" viewBox="0 0 640 300" focusable="false">'
         f'<use href="{pre}assets/project-art.svg#{slug}"></use></svg></div>')

def build(i):
 lang=['en','ru'][i];pre=['./','../'][i];path=['/','/ru/'][i]
 def tr(en,ru):return [en,ru][i]
 name=tr('Vladimir Latypov','Владимир Латыпов');alt=tr('Владимир Латыпов','Vladimir Latypov')
 title=name+' · '+alt+' | '+tr('ML Researcher','Исследователь ML')
 desc=tr('Vladimir Latypov / Владимир Латыпов. ML researcher at BayesGroup, HSE × YSDA master’s student. Generative modeling, publications, teaching, and personal projects.','Владимир Латыпов / Vladimir Latypov. ML researcher в BayesGroup, магистрант ВШЭ × ШАД. Generative modeling, публикации, преподавание и личные проекты.')
 cv=pre+'assets/vladimir-latypov-cv.pdf'
 nav=['research','projects','teaching','beyond','contact'];labels=tr(['Research','Projects','Teaching','Beyond research','Links'],['Исследования','Проекты','Преподавание','Вне работы','Ссылки'])
 schema={'@context':'https://schema.org','@type':'ProfilePage','url':BASE+path,'inLanguage':lang,'mainEntity':{'@type':'Person','@id':BASE+'/#person','name':'Vladimir Latypov','alternateName':['Владимир Латыпов','Латыпов Владимир','donRumata03'],'url':BASE+'/','image':'https://avatars.githubusercontent.com/u/49616375?v=4','email':'mailto:donrumata03@gmail.com','telephone':'+79995163856','contactPoint':{'@type':'ContactPoint','contactType':'preferred contact','url':'https://t.me/donRumata03'},'sameAs':[x[1] for x in D['profiles']]}}
 s=f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark"><meta name="theme-color" content="#f8f4ec"><title>{ESC(title)}</title><meta name="description" content="{ESC(desc,quote=True)}"><meta name="author" content="Vladimir Latypov / Владимир Латыпов"><meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{BASE+path}"><link rel="alternate" hreflang="en" href="{BASE}/"><link rel="alternate" hreflang="ru" href="{BASE}/ru/"><link rel="alternate" hreflang="x-default" href="{BASE}/"><meta property="og:type" content="profile"><meta property="og:title" content="{ESC(title,quote=True)}"><meta property="og:description" content="{ESC(desc,quote=True)}"><meta property="og:url" content="{BASE+path}"><meta property="og:image" content="https://avatars.githubusercontent.com/u/49616375?v=4"><meta property="og:image:alt" content="Vladimir Latypov"><meta name="twitter:card" content="summary"><link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=JetBrains+Mono:wght@400;500&amp;family=Literata:ital,wght@0,400;0,500;0,600;1,400&amp;display=swap"><link rel="stylesheet" href="{pre}assets/style.css"><script src="{pre}assets/theme.js"></script><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head><body>
<a class="skip" href="#main">{tr('Skip to content','Перейти к содержанию')}</a><header class="header"><div class="shell header-inner"><a class="brand" href="#about" aria-label="Vladimir Latypov">VL<span>.</span></a><nav aria-label="{tr('Main navigation','Основная навигация')}">{''.join(f'<a href="#{k}">{v}</a>' for k,v in zip(nav,labels))}</nav><div class="settings"><a href="{pre}" lang="en" hreflang="en" {'aria-current="page"' if i==0 else ''}>EN</a><span>/</span><a href="{pre}ru/" lang="ru" hreflang="ru" {'aria-current="page"' if i==1 else ''}>RU</a><button class="theme-toggle" type="button" aria-label="{tr('Toggle dark mode','Переключить тёмную тему')}" aria-pressed="false" hidden>◐</button></div></div></header>{tr('', '<aside class="shell beta-note" role="note"><strong>Дисклеймер:</strong> сайт жёска навайбкожен, особенно, русская версия. По содержанию всё ок, а формулировки в бета-версии могут быть косноязычными…</aside>')}<main id="main" class="shell">
<section class="hero" id="about"><div><p class="eyebrow">{tr('ML Researcher · generative modeling','ML Researcher · генеративные модели')}</p><h1>{name}</h1><p class="alt-name" lang="{tr('ru','en')}">{alt}</p><p class="lead">{tr("I'm an ML researcher at <a href='https://bayesgroup.org/'>BayesGroup</a> and a master's student at HSE × YSDA. I work on generative models, with a focus on diffusion models, GFlowNets and reinforcement learning.","Я занимаюсь ML-исследованиями в <a href='https://bayesgroup.org/'>BayesGroup</a> и учусь в магистратуре ВШЭ × ШАД. Мои основные темы — generative modeling, diffusion models, GFlowNets и RL fine-tuning.")}</p><p class="hero-detail">{tr("Alongside research, I develop real-time telecommunications equipment at <a href='https://kometeh.ru/'>KOMETEH</a>. Outside work: music, outdoor sports, debates and a book in progress.","Параллельно занимаюсь embedded-разработкой устройств синхронизации в <a href='https://kometeh.ru/'>КОМЕТЕХ</a>. А вне работы люблю музыку, спорт и дебаты и пишу книгу.")}</p><div class="hero-links"><a class="button" href="{cv}" type="application/pdf">{tr('Full CV · PDF','CV (PDF, полная версия)')} <span class="arrow">↗</span></a>{a(tr('Get in touch on Telegram','Написать в Telegram'),'https://t.me/donRumata03')}{a('Google Scholar',D['profiles'][1][1])}</div><div class="hero-socials">{links([p for p in D['profiles'] if p[0] in ('GitHub','LinkedIn','YouTube')])}</div></div><aside class="hero-aside"><figure class="portrait-frame"><span class="portrait-fallback" aria-hidden="true">VL.</span><img class="portrait" src="https://avatars.githubusercontent.com/u/49616375?v=4" alt="{name}" width="205" height="235" fetchpriority="high" referrerpolicy="no-referrer"></figure><p class="caption">{tr('Also online as donRumata03','В соцсетях — donRumata03')}</p><p class="affiliations"><a href="https://bayesgroup.org/">BayesGroup</a><br><a href="https://www.hse.ru/en/">HSE</a> × <a href="https://dataschool.yandex.com/">YSDA</a></p></aside></section>
<aside class="personal-epigraph" aria-label="{tr('A thought inspired by music','Мысль из любимой музыки')}">
 <p>{ESC(D['epigraph']['text'][i])}</p>
 <div class="epigraph-source"><a href="{ESC(D['epigraph']['url'],quote=True)}">{ESC(D['epigraph']['source'][i])}</a> · {ESC(D['epigraph']['credit'][i])}</div>
</aside>
'''
 def section(key,num,heading,intro=''):
  return f'<section class="section" id="{key}" aria-labelledby="{key}-heading"><p class="eyebrow">0{num} / {labels[nav.index(key)]}</p><h2 id="{key}-heading">{heading}</h2>'+ (f'<p class="section-intro">{intro}</p>' if intro else '')
 s+=section('research',1,tr('Selected work','Избранные работы'),tr('My current focus is RL alignment of latent diffusion language models. My broader interests include protein design, Physics-informed ML, and evolutionary computation.','Сейчас занимаюсь RL fine-tuning и alignment для latent diffusion language models. Другие исследовательские интересы: protein design, Physics-informed ML и evolutionary computation.'))
 for x in D['papers']:
  label=x.get('link_label',[tr("Read the paper","Открыть статью"),tr("Read the paper","Открыть статью")])[i]
  s+=f'<article class="work"><div class="meta">{x["meta"][i]}</div><div><h3><a href="{x["url"]}">{ESC(x["title"])}</a></h3><p>{ESC(x["text"][i])}</p>{links([[label,x["url"]]])}</div></article>'
 s+=f'<p class="outro">{a(tr("More publications on Google Scholar","Другие публикации в Google Scholar"),D["profiles"][1][1])}</p></section>'
 s+=section('projects',2,tr('Code & projects','Код и проекты'))+'<div class="project-grid">'
 for x in D['projects']:
  status=f'<span class="project-status">{tr("Private repository · public release planned","Приватный репозиторий · публикация планируется")}</span>' if x.get('private') else ''
  art=project_art(x,pre)
  s+=f'<article class="project">{art}<h3>{a(x["title"],x["url"])}</h3><p>{ESC(x["text"][i])}</p>{status}</article>'
 s+='</div>'
 pr=D['press']
 s+=f'<aside class="press-mention"><p class="eyebrow">{tr("In the media","Публикации обо мне")}</p><p><strong>{pr["title"][i]}</strong> · {ESC(pr["text"][i])}</p>{links(pr["links"] if i==0 else pr["links_ru"])}</aside></section>'
 s+=section('teaching',3,tr('Sharing what I learn','Преподавание и образовательные проекты'),tr('Courses, technical videos and spaces for learning together.','Курсы, видеолекции и разговорный клуб.'))+'<div class="grid-three">'
 for x in D['teaching']:s+=f'<article class="card"><p class="eyebrow">{x["meta"][i]}</p><h3>{ESC(x["title"][i])}</h3><p>{ESC(x["text"][i])}</p>{links(x["links"])}</article>'
 s+='</div></section>'+section('beyond',4,tr('A few other sides of me','Чем ещё занимаюсь'))+'<div class="grid-two">'
 for x in D['interests']:
  extra=links([['AmDm · '+tr('My chord sheets','Мои подборы аккордов'),'https://amdm.ru/users/donRumata03/songs/']]) if x['title'][0]=='Music' else ''
  s+=f'<article class="card"><h3>{x["title"][i]}</h3><p>{ESC(x["text"][i])}</p>{extra}</article>'
 s+=f'</div><p class="outro">{a(tr("Study notes","Мои конспекты"),"https://github.com/donRumata03/Conspects")} · {a(tr("Economics club recordings","Записи экономического клуба"),"https://www.youtube.com/playlist?list=PLMdakVOACD9XE3PzWCs-CRNVUCjx3BdiG")}</p><article class="book"><p class="eyebrow">{tr("A book in progress · seeking a co-author","Книга в работе · поиск соавтора")}</p><h3>{tr("I’m writing a book about the war of the sexes.","Пишу книгу про войну полов, ищу женщину-соавтора.")}</h3><p>{tr("A discussion-driven project about relationships, gender expectations and the social mechanisms behind them. I’m looking for a woman co-author to bring another perspective and develop the arguments together.","Пишу дискуссионную книгу про отношения, гендерные стереотипы и социальные механизмы. Ищу соавтора-женщину: хочется вместе сопоставлять разные точки зрения и разбирать спорные вопросы.")}</p>{links([[tr("Get in touch about co-authoring","Обсудить соавторство в Telegram"),"https://t.me/donRumata03"]])}</article></section>'
 s+=section('contact',5,tr('Find me elsewhere','Где меня найти'),tr('Research, teaching, collaborations, or a conversation.','По вопросам исследований, преподавания, совместных проектов и книги лучше писать в Telegram.'))
 s+=f'<div class="contact-layout"><div class="contact-direct"><span class="contact-hint">{tr("Preferred contact","Основной контакт")}</span><a class="primary-contact" href="https://t.me/donRumata03">Telegram · @donRumata03</a><a class="email" href="mailto:donrumata03@gmail.com">donrumata03@gmail.com</a><a href="tel:+79995163856">+7 999 516 38 56</a><a href="{cv}" download="Vladimir-Latypov-CV.pdf">{tr("Download the complete CV","Скачать полное CV")} ↓</a></div><div class="profiles">{"".join(a(*p) for p in D["profiles"])}</div></div></section></main><footer class="shell footer"><span>Vladimir Latypov / Владимир Латыпов</span><span>{tr("Updated October 2026","Обновлено в октябре 2026")} · {a(tr("Website source","Исходники сайта"),"https://github.com/donRumata03/donRumata03.github.io")}</span><a href="#about">{tr("Back to top","Наверх")} ↑</a></footer><script src="{pre}assets/site.js" defer></script></body></html>'
 dest=R/('index.html' if i==0 else 'ru/index.html');dest.parent.mkdir(exist_ok=True);dest.write_text(s,encoding='utf-8')
 print('Built',dest.relative_to(R))

if __name__=='__main__':
 for i in (0,1):build(i)
 urls=''.join(f'<url><loc>{BASE}{p}</loc><lastmod>2026-10-19</lastmod><xhtml:link rel="alternate" hreflang="en" href="{BASE}/"/><xhtml:link rel="alternate" hreflang="ru" href="{BASE}/ru/"/></url>' for p in ['/','/ru/'])
 (R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'+urls+'</urlset>')
