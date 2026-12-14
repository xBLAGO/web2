"""Generate static, self-contained pages; no runtime/server/build service required."""
from pathlib import Path
import html
import os
import json

ROOT=Path(__file__).resolve().parents[1]
DATE='2026-12-14'
TEXT={
'ru':{
 'name':'БЛАГО','tagline':'Помощь начинается<br>с разговора.','eyebrow':'Люди, которым не всё равно',
 'lead':'Расскажите, с чем нужна помощь. БЛАГО поможет сформулировать просьбу и выбрать, кому её показать.',
 'cta':'Посмотреть, как это работает','fine':'Без регистрации. На вымышленном примере.',
 'nav':['Как это работает','Зачем БЛАГО','Что уже работает'],'skip':'К содержанию',
 'scene':'Цепь всё время слетает…','scene_tag':'Знакомая история','scene_label':'Небольшое дело. Настоящая польза.',
 'scene_caption':'Не новый велосипед. Немного внимания и чей-то навык.',
 'promises':['Помощь — по желанию','Аудиторию выбираете вы','Сначала превью, потом решение'],
 'demo_title':'Починим один<br>велосипед.','notice':'Демонстрация на вымышленном примере. Сообщения никому не отправляются.',
 'steps':['Разговор','Предпросмотр','Отклик'],'step_title':'Сначала — своими словами.',
 'step_desc':'Личный разговор помогает разобраться в просьбе. Не каждую его подробность нужно показывать другим.',
 'private':'Личный разговор · вымышленный пример','you':'Человек','agent':'Агент БЛАГО',
 'first':'Хочу починить велосипед дочери. Цепь всё время слетает.',
 'agent_reply':'Могу помочь оформить просьбу. Вы сами решите, что показать другим и кому её адресовать.',
 'neighbors_reply':'Пока только соседям','preview_button':'Посмотреть карточку',
 'preview_title':'Что увидят соседи','audience':'Только соседи','card_label':'Просьба о помощи',
 'request':'На детском велосипеде слетает цепь. Кто-нибудь из соседей может показать, как её поправить?',
 'edit':'Изменить текст','confirm':'Подтвердить','preview_note':'Проверьте весь текст и аудиторию. Пока это только ваш черновик.',
 'edit_title':'Скажите по-своему','edit_label':'Текст просьбы','edit_hint':'Можно до 2 000 символов. Используйте вымышленные данные, без телефона и адреса.',
 'save':'Сохранить и проверить','cancel':'Отменить правку','empty':'Напишите просьбу: пустой текст подтвердить нельзя.',
 'neighbor_title':'Карточка глазами соседа','received_label':'После вашего подтверждения · в этом примере',
 'volunteer':'Могу посмотреть цепь в субботу','volunteer_label':'Пример добровольного отклика',
 'restart':'Пройти ещё раз','learn':'Узнать о проекте',
 'end_note':'В настоящем сценарии помочь или отказаться решает другой человек. Здесь отклик заранее задан.',
 'aside_preview':'Вы решаете, что показать.','aside_preview_text':'Это полный текст будущей карточки. Аудитория примера — только соседи; реального списка людей здесь нет.',
 'aside_final':'Так появляется возможность помочь.','aside_final_text':'Сосед видит только тот текст, который вы одобрили. Личный разговор не становится частью карточки.',
 'demo_bottom':'Здесь нет поиска соседей, геолокации или реальной отправки. Введённый текст остаётся только в памяти этой страницы.',
 'why_title':'У кого-то — просьба.<br>У кого-то — возможность.',
 'why_lead':'БЛАГО создаётся, чтобы этим двум сторонам было проще встретиться. Без обязанности делиться и без оценки ценности человека по размеру его вклада.',
 'values':[
 ['Научиться новому','Один человек хочет научиться паять. Другой умеет и готов показать основы. Разговор помогает договориться о посильной помощи.'],
 ['Найти нужную вещь','Кому-то нужен инструмент на один вечер. У соседа есть такой — и он сам решает, готов ли одолжить его и на каких условиях.'],
 ['Сделать небольшое дело','Велосипеду нужен ремонт. Чьи-то полчаса и знакомый навык могут вернуть ребёнку прогулку. Решение помочь остаётся добровольным.']],
 'privacy_title':'Ваши слова —<br>ещё не публикация.',
 'privacy_lead':'Личный разговор и карточка просьбы — разные вещи. Вы выбираете, какую формулировку увидят другие и кому её показать.',
 'private_label':'01 / Остаётся в личном разговоре','public_label':'02 / Согласованный текст карточки',
 'privacy_body':'В разрабатываемом приложении личный контекст и опубликованная просьба разделены. На закрытом синтетическом стенде проверяли доступ только выбранных участников. Защита памяти, удаление и восстановление продолжают испытываться. Это не обещание абсолютной приватности или готовности к общему запуску.',
 'status_title':'Маленькие шаги.<br>Проверяемые результаты.',
 'status_lead':'Мы отделяем то, что можно попробовать сейчас, от закрытых испытаний и долгосрочного замысла.',
 'statuses':[
 ['Открыто на сайте','Пройти этот пример','Любой посетитель может изменить просьбу и увидеть её глазами соседа. Регистрация, ИИ-модель и настоящий получатель для этого не нужны.'],
 ['Закрытые испытания','Проверить путь взаимопомощи','В отчётах о вымышленных аккаунтах проверены вход, выбор адресата, отзыв подтверждения и помощь с двумя подтверждениями результата. Это не общедоступное приложение.'],
 ['Цель разработки','Больше возможностей для каждого','Персональный агент, надёжная память и координация потребностей, знаний и ресурсов равноправных участников. Общий запуск ещё не объявлен.']],
 'checked':'Источники сверены 14 декабря 2026. Доступного всем входа в приложение сейчас не подтверждено.',
 'about_title':'Больше, чем<br>одна просьба.',
 'about_text':'Долгосрочная цель БЛАГО — справедливое распределение помощи, знаний и ресурсов между равноправными участниками. Начинаем с понятного: человек говорит о потребности, сам выбирает, что показать, а другой добровольно откликается.',
 'description':'Описание проекта','code':'Репозиторий проекта','roadmap':'Сценарий интерфейса в issue #55',
 'footer':'Создаём условия для добровольной взаимопомощи. Участие и раскрытие сведений остаются выбором человека.',
 'footer_copy':'БЛАГО / BLAGO · проект в разработке','access':'Как попробовать','finance':'О ранних материалах',
 'article_titles':{'description':'Зачем мы создаём БЛАГО','access':'Как попробовать БЛАГО','finance':'О деньгах и ранних материалах','notfound':'Такой страницы здесь нет'},
 'description_lead':'Люди могут быть полезны друг другу задолго до того, как появятся сложные платформы. БЛАГО ищет простой и добровольный способ соединить потребность с возможностью помочь.',
 'description_body':[
 ['От разговора — к делу','Можно рассказать о потребности своими словами: научиться паять, одолжить инструмент, помочь соседу с ремонтом. Персональный ИИ-агент задуман как помощник в формулировке, а не как распорядитель чужих данных или ресурсов.'],
 ['Человек принимает решение','Упоминание навыка или вещи не означает согласия поделиться ими. Личные слова не публикуются автоматически. Для отправки просьбы человек должен увидеть её текст, выбрать аудиторию и явно подтвердить своё решение. Взаимопомощь не даёт права ранжировать достоинство людей.'],
 ['Равноправие и добровольность','Долгосрочная цель — справедливый доступ к помощи, знаниям и ресурсам. Человек сохраняет личное пространство и право отказаться. Собственность не становится общей только потому, что о ней рассказали.'],
 ['Что пока не доказано','Синтетические тесты и открытые Draft PR не означают готовность к реальным участникам или действующую независимую сеть. Память, удаление, восстановление, устройства и эксплуатационные условия требуют отдельной проверки.']],
 'access_lead':'Начните с открытой демонстрации. Для неё не нужны аккаунт, приглашение или доступ к закрытому стенду.',
 'access_body':'Прежняя страница SIGN IN заменена объяснением доступа. Подтверждённого публичного входа в полноценное приложение нет. Закрытые испытания проводятся отдельно на вымышленных участниках. Сайт не выдаёт приглашения и не просит пароль от Telegram или Hugging Face.',
 'finance_lead':'На этом сайте нет покупки токенов, приёма средств или инвестиционного предложения.',
 'finance_body':'Ранние страницы TOKEN и «Для инвесторов», включая призывы переводить криптовалюту, устарели и заменены этим пояснением. Сейчас первый практический сценарий БЛАГО — добровольная нефинансовая помощь. Исследовательские идеи учёта не являются доступной финансовой функцией, обещанием доходности или обеспечением токена.',
 'notfound_lead':'Возможно, адрес изменился. Начните с демонстрации или откройте описание проекта.',
 'noscript':'Для интерактивного примера нужен JavaScript. Описание проекта и все ссылки доступны без него.',
},
'en':{
 'name':'BLAGO','tagline':'Help begins<br>with a conversation.','eyebrow':'People who care',
 'lead':'Tell us what you need help with. BLAGO helps you shape a request and choose who can see it.',
 'cta':'See how it works','fine':'No registration. A fictional example.',
 'nav':['How it works','Why BLAGO','What works today'],'skip':'Skip to content',
 'scene':'The chain keeps slipping…','scene_tag':'An everyday story','scene_label':'A small act. A real difference.',
 'scene_caption':'Not a new bicycle. A little attention and someone’s skill.',
 'promises':['Helping is voluntary','You choose the audience','Preview first, then decide'],
 'demo_title':'Let’s fix<br>one bicycle.','notice':'A demonstration using a fictional example. Messages are not sent to anyone.',
 'steps':['Conversation','Preview','Response'],'step_title':'First, in your own words.',
 'step_desc':'A private conversation helps clarify the request. Not every detail belongs in a card for other people.',
 'private':'Private conversation · fictional example','you':'Person','agent':'BLAGO agent',
 'first':'I want to fix my daughter’s bicycle. The chain keeps slipping off.',
 'agent_reply':'I can help you put the request into words. You decide what to show others and who should see it.',
 'neighbors_reply':'Only the neighbours for now','preview_button':'Preview the card',
 'preview_title':'What neighbours will see','audience':'Neighbours only','card_label':'Request for help',
 'request':'The chain keeps slipping off a child’s bicycle. Could a neighbour show me how to adjust it?',
 'edit':'Edit the text','confirm':'Confirm','preview_note':'Review the entire text and the audience. This is still your private draft.',
 'edit_title':'Put it your way','edit_label':'Request text','edit_hint':'Up to 2,000 characters. Use fictional details, without a phone number or address.',
 'save':'Save and review','cancel':'Cancel edit','empty':'Write a request. An empty text cannot be confirmed.',
 'neighbor_title':'The card as a neighbour sees it','received_label':'After your confirmation · in this example',
 'volunteer':'I can take a look at the chain on Saturday','volunteer_label':'An example of a voluntary response',
 'restart':'Try again','learn':'About the project',
 'end_note':'In a real interaction, another person chooses whether to help. This example uses a prewritten response.',
 'aside_preview':'You decide what to show.','aside_preview_text':'This is the complete card text. The fictional audience is neighbours only; there is no real recipient list here.',
 'aside_final':'An opportunity to help.','aside_final_text':'A neighbour sees exactly the text you approved. Your private conversation is not part of the card.',
 'demo_bottom':'No neighbour search, location access or real sending. Anything you type stays only in this page’s memory.',
 'why_title':'Someone has a need.<br>Someone can help.',
 'why_lead':'BLAGO is being built to make that connection easier. Sharing is voluntary, and a person’s worth is never measured by their contribution.',
 'values':[
 ['Learn something new','One person wants to learn to solder. Another has the skill and is willing to teach the basics. A conversation helps them agree on manageable help.'],
 ['Find a useful thing','Someone needs a tool for an evening. A neighbour has one, and decides whether to lend it and on what terms.'],
 ['Make a small difference','A bicycle needs a repair. Half an hour and a familiar skill could bring back a child’s ride. The choice to help remains voluntary.']],
 'privacy_title':'Your words are not<br>a publication.',
 'privacy_lead':'A private conversation and a request card are different things. You choose the wording others will see and its audience.',
 'private_label':'01 / In the private conversation','public_label':'02 / Approved card text',
 'privacy_body':'The application under development separates personal context from published requests. Closed synthetic tests checked access for selected participants only. Memory protection, deletion and recovery are still being tested. This is not a promise of absolute privacy or readiness for a public launch.',
 'status_title':'Small steps.<br>Verifiable results.',
 'status_lead':'We distinguish what you can try now from closed tests and our long-term aims.',
 'statuses':[
 ['Open on this site','Try this example','Anyone can edit the request and see it from a neighbour’s perspective. No account, AI model or real recipient is needed.'],
 ['Closed tests','Test a complete help cycle','Reports on fictional accounts cover login, recipient selection, withdrawn confirmation and a help cycle confirmed by both people. This is not a publicly available application.'],
 ['In development','More possibilities for everyone','A personal agent, reliable memory and coordination of needs, knowledge and resources among equal participants. A general launch has not been announced.']],
 'checked':'Sources checked on 14 December 2026. A publicly accessible application login has not been verified.',
 'about_title':'More than<br>one request.',
 'about_text':'BLAGO’s long-term aim is a fair distribution of help, knowledge and resources among equals. We start with something understandable: a person describes a need, chooses what to share, and another person voluntarily responds.',
 'description':'Project description','code':'Project repository','roadmap':'Interface scenario in issue #55',
 'footer':'Creating conditions for voluntary mutual help. Participation and sharing personal information remain a person’s choice.',
 'footer_copy':'BLAGO · a project in development','access':'How to try it','finance':'About earlier materials',
 'article_titles':{'description':'Why we are building BLAGO','access':'How to try BLAGO','finance':'Money and earlier materials','notfound':'This page is not here'},
 'description_lead':'People can help each other long before complex platforms exist. BLAGO looks for a simple, voluntary way to connect a need with an opportunity to help.',
 'description_body':[
 ['From conversation to action','Describe a need in ordinary words: learning to solder, borrowing a tool or helping a neighbour with a repair. The personal AI agent is intended to help formulate it, not to control other people’s data or resources.'],
 ['A person makes the decision','Mentioning a skill or possession does not mean consenting to share it. Personal words are not published automatically. Sending a request requires seeing its text, choosing an audience and explicitly confirming. Mutual help must not turn into a hierarchy of human worth.'],
 ['Equality and voluntary participation','The long-term aim is fair access to help, knowledge and resources. People keep their personal space and the right to decline. Describing property does not turn it into common property.'],
 ['What has not been established','Synthetic tests and open Draft PRs do not establish readiness for real participants or a functioning independent network. Memory, deletion, recovery, devices and operating conditions require separate verification.']],
 'access_lead':'Start with the open demonstration. No account, invitation or private test environment is needed.',
 'access_body':'The former SIGN IN page now explains access. A public login to a complete application has not been verified. Closed trials are separate and use fictional participants. This website does not issue invitations or ask for your Telegram or Hugging Face password.',
 'finance_lead':'This website offers no token purchase, collection of funds or investment proposal.',
 'finance_body':'Earlier TOKEN and investor pages, including requests to transfer cryptocurrency, are outdated and have been replaced with this explanation. BLAGO’s first practical scenario is voluntary nonfinancial help. Research ideas about accounting are not an available financial service, a promise of returns or token backing.',
 'notfound_lead':'The address may have changed. Start with the demonstration or the project description.',
 'noscript':'The interactive example requires JavaScript. The project description and links work without it.',
}}
HOME={'ru':'index.html','en':'en/index.html','hi':'in/index.html'}
KINDS={'home':'home','description':'description','investors':'finance','log':'access'}
ROUTES={'index.html':('ru','home'),'ru/index.html':('ru','home'),'en/index.html':('en','home'),'in/index.html':('hi','home'),'en/en_home/index.html':('en','home'),'404.html':('ru','notfound')}
for directory,lang in [('ru','ru'),('en','en'),('in','hi')]:
 for suffix,kind in KINDS.items():
  if directory=='en' and suffix=='home':continue
  ROUTES[f'{directory}/{directory}_{suffix}/index.html']=(lang,kind)
def esc(s):return html.escape(s,quote=True)
def rel(path,current):return os.path.relpath(path,Path(current).parent).replace(os.sep,'/')
def local(current,lang,kind='home',anchor=''):
 target=HOME[lang] if kind=='home' else f'{"in" if lang=="hi" else lang}/{"in" if lang=="hi" else lang}_{"investors" if kind=="finance" else "log" if kind=="access" else "description"}/index.html'
 return rel(target,current)+anchor
def button(label,href=None,action=None,secondary=False):
 cls='button'+(' secondary' if secondary else '')
 return f'<a class="{cls}" href="{href}">{esc(label)} <span aria-hidden="true">↗</span></a>' if href else f'<button type="button" class="{cls}" data-action="{action}">{esc(label)}</button>'
def header(t,current,lang,kind):
 nav=''.join(f'<a href="{local(current,lang,"home",a)}">{esc(label)}</a>' for a,label in zip(['#demo','#why','#status'],t['nav']))
 langs=''.join(f'<a href="{local(current,l,kind if kind!="notfound" else "home")}" lang="{l}" hreflang="{l}"'+(' aria-current="page"' if l==lang else '')+f'>{label}</a>' for l,label in [('ru','Русский'),('en','EN'),('hi','हिन्दी')])
 return f'<div class="wrap"><header class="site-header"><a class="brand" href="{local(current,lang)}"><span class="brand-mark" aria-hidden="true">✳</span><span class="brand-name">БЛАГО <small>BLAGO</small></span></a><nav class="main-nav" aria-label="{"Главная навигация" if lang=="ru" else "Main navigation"}">{nav}</nav><nav class="languages" aria-label="{"Язык" if lang=="ru" else "Language"}">{langs}</nav></header></div>'
def resources(t,current,lang):
 return f'<div class="resource-links"><a href="{local(current,lang,"description")}">{t["description"]} ↗</a><a href="https://github.com/xBLAGO/space" rel="noreferrer">{t["code"]} ↗</a><a href="https://github.com/xBLAGO/space/issues/55" rel="noreferrer">{t["roadmap"]} ↗</a></div>'
def demo(t):
 return f'''<section id="demo" class="demo-section" aria-labelledby="demo-heading" data-demo data-default-text="{esc(t['request'])}">
 <div class="wrap"><div class="section-head"><div><span class="section-num">01 / {"ПОПРОБУЙТЕ" if t is TEXT['ru'] else 'TRY IT'}</span><h2 id="demo-heading">{t['demo_title']}</h2></div><p class="demo-intro">{t['notice']}</p></div>
 <ol class="step-rail" aria-label="{"Шаги примера" if t is TEXT['ru'] else 'Demo steps'}">{''.join(f'<li data-step="{i}"'+(' aria-current="step"' if i==0 else '')+f'><b>0{i+1}</b>{label}</li>' for i,label in enumerate(t['steps']))}</ol>
 <div class="demo-workspace"><aside class="demo-aside"><h3 data-aside-title>{t['step_title']}</h3><p data-aside-description>{t['step_desc']}</p></aside>
 <div class="demo-board">
 <div data-panel="conversation"><p class="demo-kicker">{t['private']}</p><div class="chat-list"><p class="bubble person"><span class="speaker">{t['you']}</span>{t['first']}</p><p class="bubble agent"><span class="speaker">{t['agent']}</span>{t['agent_reply']}</p><p class="bubble person"><span class="speaker">{t['you']}</span>{t['neighbors_reply']}</p></div><div class="demo-actions">{button(t['preview_button'],action='preview')}</div></div>
 <div data-panel="preview" hidden><h3 tabindex="-1" data-focus>{t['preview_title']}</h3><p class="audience">{t['audience']}</p><article class="request-card"><p class="card-label">{t['card_label']}</p><p class="request-text" data-preview-text></p></article><p class="small-note">{t['preview_note']}</p><div class="demo-actions">{button(t['edit'],action='edit',secondary=True)}{button(t['confirm'],action='confirm')}</div></div>
 <div data-panel="editing" hidden><h3 tabindex="-1" data-focus>{t['edit_title']}</h3><label class="edit-label" for="request-text">{t['edit_label']}</label><textarea class="request-input" id="request-text" maxlength="2000" autocomplete="off" spellcheck="false" aria-describedby="edit-hint empty-warning"></textarea><p class="small-note" id="edit-hint">{t['edit_hint']}</p><p class="empty-error" id="empty-warning" hidden>{t['empty']}</p><p class="audience">{t['audience']}</p><div class="demo-actions">{button(t['save'],action='save')}{button(t['cancel'],action='cancel',secondary=True)}</div></div>
 <div data-panel="confirmed" hidden><p class="demo-kicker">{t['received_label']}</p><h3 tabindex="-1" data-focus>{t['neighbor_title']}</h3><p class="audience">{t['audience']}</p><article class="request-card"><p class="card-label">{t['card_label']}</p><p class="request-text" data-final-text></p></article><div class="reply-example"><span class="avatar" aria-hidden="true">↗</span><p><span class="speaker">{t['volunteer_label']}</span>{t['volunteer']}</p></div><p class="small-note">{t['end_note']}</p><div class="demo-actions">{button(t['restart'],action='reset')}{button(t['learn'],href='#about',secondary=True)}</div></div>
 </div></div><p class="demo-status" role="status" aria-live="polite" data-announcement></p><p class="demo-notice">{t['demo_bottom']}</p><noscript><p>{t['noscript']}</p></noscript></div></section>'''
def home(t,current,lang):
 return f'''<main id="main"><div class="wrap"><section class="hero" aria-labelledby="hero-heading"><div><p class="eyebrow">{t['eyebrow']}</p><h1 id="hero-heading">{t['tagline']}</h1><p class="hero-copy">{t['lead']}</p>{button(t['cta'],href='#demo')}<p class="hero-fine">{t['fine']}</p></div><figure class="bike-scene" style=""><div class="bike-mat"><img src="{rel('img/bicycle.svg',current)}" width="760" height="550" alt="{"Детский велосипед, которому нужно поправить цепь" if lang=="ru" else "A child’s bicycle with a chain that needs adjusting"}"></div><div class="scene-note"><span>{t['scene_tag']}</span>{t['scene']}</div><span class="scene-label">{t['scene_label']}</span><figcaption class="scene-caption">{t['scene_caption']}</figcaption></figure></section><div class="promise-strip">{''.join('<span><i class="dot" aria-hidden="true"></i>'+p+'</span>' for p in t['promises'])}</div></div>
 {demo(t)}
 <section id="why" class="section wrap"><div class="section-head"><div><span class="section-num">02 / {"ЗАЧЕМ БЛАГО" if lang=="ru" else 'WHY BLAGO'}</span><h2>{t['why_title']}</h2></div><p>{t['why_lead']}</p></div><div class="values">{''.join(f'<article class="value"><p class="value-index">0{i+1}</p><h3>{row[0]}</h3><p>{row[1]}</p></article>' for i,row in enumerate(t['values']))}</div></section>
 <section class="section privacy-section"><div class="wrap"><div class="section-head"><div><span class="section-num">03 / {"КТО УВИДИТ ПРОСЬБУ" if lang=="ru" else 'WHO SEES THE REQUEST'}</span><h2>{t['privacy_title']}</h2></div><p>{t['privacy_lead']}</p></div><div class="privacy-comparison"><div class="privacy-quote"><p class="eyebrow">{t['private_label']}</p><blockquote>«{t['first']}»</blockquote></div><div class="privacy-quote public"><p class="eyebrow">{t['public_label']}</p><blockquote>«{t['request']}»</blockquote><p class="audience">{t['audience']}</p></div></div><p class="privacy-explanation">{t['privacy_body']}</p></div></section>
 <section id="status" class="section wrap"><div class="section-head"><div><span class="section-num">04 / {"ЧТО УЖЕ РАБОТАЕТ" if lang=="ru" else 'WHAT WORKS TODAY'}</span><h2>{t['status_title']}</h2></div><p>{t['status_lead']}</p></div><div class="status-list">{''.join(f'<article class="status-row"><span class="status-tag">{row[0]}</span><h3>{row[1]}</h3><p>{row[2]}</p></article>' for row in t['statuses'])}</div><p class="checked-date">{t['checked']}</p></section>
 <section id="about" class="section wrap"><div class="about-bottom"><div><span class="section-num">05 / {"ПОДРОБНЕЕ О ПРОЕКТЕ" if lang=="ru" else 'ABOUT THE PROJECT'}</span><h2>{t['about_title']}</h2></div><div><p>{t['about_text']}</p>{resources(t,current,lang)}</div></div></section></main>'''
def article(t,current,lang,kind):
 title=t['article_titles'][kind];lead=t[kind+'_lead']
 if kind=='description':body=''.join(f'<h2>{h}</h2><p>{p}</p>' for h,p in t['description_body'])+resources(t,current,lang)
 elif kind=='notfound':body=''
 else:body=f'<p class="route-note">{t[kind+"_body"]}</p>'+resources(t,current,lang)
 return f'<main id="main" class="wrap"><article class="article"><p class="eyebrow">БЛАГО / BLAGO</p><h1>{title}</h1><p class="lead">{lead}</p>{body}{button(t["cta"],href=local(current,lang,"home","#demo"))}</article></main>'
def hindi(current,kind):
 titles={'home':'एक-दूसरे की मदद के लिए BLAGO','description':'BLAGO का उद्देश्य','access':'BLAGO को कैसे देखें','finance':'पुरानी सामग्री के बारे में'}
 title=titles[kind]
 summary='BLAGO ऐसा प्रोजेक्ट है जिसमें लोग अपनी ज़रूरतें बता सकें और अपनी इच्छा से दूसरों की मदद कर सकें। निजी बातचीत अपने आप सार्वजनिक नहीं होती। व्यक्ति तय करता है कि कौन-सा अनुरोध किसे दिखाना है।'
 detail={'home':'साइकिल की मरम्मत का उदाहरण काल्पनिक है। कोई संदेश किसी को नहीं भेजा जाता। रूसी और अंग्रेज़ी में पूरा इंटरैक्टिव उदाहरण उपलब्ध है।','description':'लक्ष्य बराबरी के आधार पर मदद, ज्ञान और संसाधनों तक न्यायपूर्ण पहुँच है। किसी कौशल या वस्तु का ज़िक्र उसे साझा करने की सहमति नहीं है।','access':'सार्वजनिक ऐप के लिए सत्यापित लॉगिन उपलब्ध नहीं है। इस वेबसाइट का उदाहरण बिना पंजीकरण चलता है। बंद परीक्षण काल्पनिक प्रतिभागियों के साथ होते हैं।','finance':'पुराने TOKEN और निवेश पृष्ठ अब लागू नहीं हैं। यहाँ टोकन खरीदने, धन भेजने या निवेश करने की पेशकश नहीं है। शुरुआती परीक्षण बिना वित्तीय लेन-देन के हैं।'}[kind]
 return f'<main id="main" class="wrap"><article class="article"><p class="eyebrow">BLAGO / БЛАГО</p><h1>{title}</h1><p class="lead">{summary}</p><p>{detail}</p><p class="route-note">यह संक्षिप्त हिंदी परिचय है, पूरा अनुवाद नहीं। विस्तृत सामग्री और प्रदर्शन रूसी तथा अंग्रेज़ी में हैं।</p><div class="demo-actions">{button("रूसी में उदाहरण देखें",href=local(current,"ru","home","#demo"))}{button("View the English example",href=local(current,"en","home","#demo"),secondary=True)}</div><p class="checked-date">स्रोतों की जाँच: 14 दिसंबर 2026।</p><div class="resource-links"><a href="https://github.com/xBLAGO/space" rel="noreferrer">प्रोजेक्ट का कोड ↗</a><a href="https://github.com/xBLAGO/space/issues/55" rel="noreferrer">इंटरफ़ेस का प्रस्ताव ↗</a></div></article></main>'
def render(current,lang,kind):
 t=TEXT['ru' if lang=='hi' else lang]
 if lang=='hi':
  # Hindi routes are explicitly labelled summaries; no mixed-language hidden demo.
  navt=dict(t,nav=['रूसी में उदाहरण','परियोजना का उद्देश्य','विकास की स्थिति'])
  top=header(navt,current,'hi',kind).replace(local(current,'hi','home','#demo'),local(current,'ru','home','#demo')).replace(local(current,'hi','home','#why'),local(current,'hi','description')).replace(local(current,'hi','home','#status'),local(current,'ru','home','#status'))
  body=hindi(current,kind);title='BLAGO — एक-दूसरे की मदद';description='ज़रूरतों और स्वैच्छिक मदद को जोड़ने के लिए विकसित होता प्रोजेक्ट।'
 else:
  top=header(t,current,lang,kind);body=home(t,current,lang) if kind=='home' else article(t,current,lang,kind)
  title=('БЛАГО — помощь начинается с разговора' if lang=='ru' else 'BLAGO — help begins with a conversation') if kind=='home' else t['article_titles'][kind]+' / BLAGO'
  description=t['lead'] if kind=='home' else t[kind+'_lead']
 csp="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'; worker-src 'none'"
 canonical='https://xblago.space/'+('' if current=='index.html' else current.removesuffix('index.html'))
 footer=f'<footer class="site-footer wrap"><div><p class="footer-copy">{t["footer_copy"] if lang!="hi" else "BLAGO · विकास में एक प्रोजेक्ट"}</p><p class="footer-note">{t["footer"] if lang!="hi" else "भागीदारी और जानकारी साझा करना व्यक्ति का अपना निर्णय है।"}</p></div><div class="footer-links"><a href="{local(current,lang,"access")}">{t["access"] if lang!="hi" else "कैसे देखें"}</a><a href="{local(current,lang,"finance")}">{t["finance"] if lang!="hi" else "पुरानी सामग्री"}</a><a href="https://github.com/xBLAGO/web2" rel="noreferrer">GitHub ↗</a></div></footer>'
 script=f'<script src="{rel("js/demo.js",current)}" defer></script>' if lang!='hi' and kind=='home' else ''
 return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{esc(csp)}"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="referrer" content="no-referrer"><meta name="description" content="{esc(description)}"><title>{esc(title)}</title><link rel="canonical" href="{canonical}"><link rel="icon" type="image/png" href="{rel("favicon.png",current)}"><link rel="stylesheet" href="{rel("css/site.css",current)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}"><meta property="og:image" content="https://xblago.space/img/newLOGO.png">{script}</head><body><a class="skip-link" href="#main">{t["skip"] if lang!="hi" else "मुख्य सामग्री"}</a>{top}{body}{footer}</body></html>
'''.replace(' style=""','')
def main():
 for path,(lang,kind) in ROUTES.items():
  p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(render(path,lang,kind))
 (ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://xblago.space/{"" if p=="index.html" else p.removesuffix("index.html")}</loc><lastmod>{DATE}</lastmod></url>\n' for p in ROUTES if p!='404.html')+'</urlset>\n')
 print(json.dumps({'pages':len(ROUTES),'languages':{'ru':'full','en':'full','hi':'labelled summary'},'cname':'UNCHANGED'}))
if __name__=='__main__':main()
