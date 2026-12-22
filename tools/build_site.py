"""Generate static, self-contained pages; no runtime/server/build service required."""
from pathlib import Path
import html
import os
import json

ROOT=Path(__file__).resolve().parents[1]
if __package__:
 from . import discovery
else:
 import discovery

TEXT={
'ru':{
 'name':'БЛАГО',
 'tagline':'Мы все соседи<br>на Земле.',
 'eyebrow':'БЛАГО / Проект мирового сообщества',
 'lead':'Мы создаём БЛАГО, чтобы люди из разных стран могли на равных решать, как обеспечить каждого необходимым. Задача личного ИИ-агента — помочь найти тех, кто готов откликнуться.',
 'cta':'Посмотреть, как это работает',
 'fine':'В демонстрации — вымышленная просьба. Без регистрации и отправки.',
 'nav':['Замысел', 'Демо', 'Что готово', 'Обсудить'],
 'skip':'К содержанию',
 'promises':['Равные права для всех', 'Помощь по своей воле', 'Решения принимают люди'],
 'demo_title':'Починим один<br>велосипед.',
 'notice':'Демонстрация на вымышленном примере. Сообщения никому не отправляются.',
 'steps':['Разговор', 'Предпросмотр', 'Отклик'],
 'step_title':'Сначала — своими словами.',
 'step_desc':'Личный разговор помогает разобраться в просьбе. Не каждую его подробность нужно показывать другим.',
 'private':'Личный разговор · вымышленный пример',
 'you':'Человек',
 'agent':'Агент БЛАГО',
 'first':'Хочу починить велосипед дочери. Цепь всё время слетает.',
 'agent_reply':'Могу помочь оформить просьбу. Вы сами решите, что показать другим и кому её адресовать.',
 'neighbors_reply':'Пока только соседям',
 'preview_button':'Посмотреть карточку',
 'preview_title':'Что увидят соседи',
 'audience':'Только соседи',
 'card_label':'Просьба о помощи',
 'request':'На детском велосипеде слетает цепь. Кто-нибудь из соседей может показать, как её поправить?',
 'edit':'Изменить текст',
 'confirm':'Подтвердить',
 'preview_note':'Проверьте весь текст и аудиторию. Пока это только ваш черновик.',
 'edit_title':'Скажите по-своему',
 'edit_label':'Текст просьбы',
 'edit_hint':'Можно до 2 000 символов. Используйте вымышленные данные, без телефона и адреса.',
 'save':'Сохранить и проверить',
 'cancel':'Отменить правку',
 'empty':'Напишите просьбу: пустой текст подтвердить нельзя.',
 'neighbor_title':'Карточка глазами соседа',
 'received_label':'После вашего подтверждения · в этом примере',
 'volunteer':'Могу посмотреть цепь в субботу',
 'volunteer_label':'Пример добровольного отклика',
 'restart':'Пройти ещё раз',
 'learn':'Узнать о проекте',
 'end_note':'В настоящем сценарии помочь или отказаться решает другой человек. Здесь отклик заранее задан.',
 'aside_preview':'Вы решаете, что показать.',
 'aside_preview_text':'Это полный текст будущей карточки. Аудитория примера — только соседи; реального списка людей здесь нет.',
 'aside_final':'Так появляется возможность помочь.',
 'aside_final_text':'Сосед видит только тот текст, который вы одобрили. Личный разговор не становится частью карточки.',
 'demo_bottom':'Здесь нет поиска соседей, геолокации или реальной отправки. Введённый текст остаётся только в памяти этой страницы.',
 'why_title':'Можно к вам<br>обратиться?',
 'why_lead':'«Если кому-то понадобится перевод, спроси меня». Так вы могли бы разрешить своему ИИ-агенту обращаться к вам за помощью. Когда появится просьба, вы решите, сможете ли помочь. Разрешение можно отозвать в любой момент.',
 'values':[
  ['Одна потребность', 'Представьте, что отец хочет научиться чинить велосипед дочери. Ему нужен понятный урок на родном языке. В его городе такого курса нет.'],
  ['Знания без границ', 'Мастер из другой страны готов снять урок. Переводчица разрешила обращаться к ней с такими просьбами. Агент мог бы спросить, удобно ли ей помочь сейчас.'],
  ['Общее дело', 'С разрешения авторов семьи делятся уроком и вместе открывают мастерскую. Следующей семье уже есть куда прийти, у кого поучиться и где взять инструмент.']],
 'privacy_title':'Вы решаете,<br>чем поделиться.',
 'privacy_lead':'В разговоре можно объяснить, почему дело важно лично для вас. В просьбе оставить только то, что нужно знать другим. Перед отправкой вы проверяете текст и выбираете, кто его увидит.',
 'private_label':'01 / Остаётся в личном разговоре',
 'public_label':'02 / Согласованный текст карточки',
 'privacy_body':'В закрытых испытаниях на вымышленных примерах мы проверяли, что просьбу видят только выбранные получатели. Ещё предстоит проверить защиту личной памяти, удаление и восстановление данных в реальных условиях.',
 'status_title':'Что уже можно<br>проверить',
 'status_lead':'На сайте можно попробовать один диалог. Наша долгосрочная цель — соединить самостоятельные сообщества по всему миру.',
 'statuses':[
  ['На сайте', 'Пример просьбы', 'В демонстрации можно изменить текст и посмотреть на него глазами соседа. Ответ написан заранее. Регистрация и подключение к ИИ не нужны.'],
  ['В испытаниях', 'Личный помощник', 'На вымышленных данных проверяем, как сохранить план, вернуться к нему на следующий день и отметить результат. Отдельно проверяем согласие на отправку просьбы.'],
  ['Цель проекта', 'Всемирная сеть', 'Люди смогут находить друг друга с помощью личных ИИ-агентов, вместе создавать общие ресурсы и договариваться о правилах их использования.']],
 'checked':'Публичный доступ к приложению пока не открыт. Сайт не собирает заявки на помощь или деньги.',
 'about_title':'Что вы хотели бы<br>сделать вместе?',
 'about_text':'Какую задачу люди из разных мест могли бы решить сообща? Предложите пример или объясните, где наш замысел может дать сбой.',
 'description':'Зачем мы создаём БЛАГО',
 'code':'Репозиторий проекта',
 'roadmap':'Исследования',
 'footer':'Мы хотим, чтобы каждый мог попросить о помощи, даже когда ему нечего предложить взамен.',
 'footer_copy':'БЛАГО / BLAGO · проект в разработке',
 'access':'Как попробовать',
 'finance':'О ранних материалах',
 'article_titles':{'description': 'Зачем мы создаём БЛАГО', 'access': 'Как попробовать БЛАГО', 'finance': 'О деньгах и ранних материалах', 'notfound': 'Такой страницы здесь нет'},
 'description_lead':'БЛАГО — проект всемирного децентрализованного сообщества равноправных людей. Мы хотим научиться жить так, чтобы у каждого было необходимое и каждый мог участвовать в решениях, от которых зависит наша общая жизнь на Земле.',
 'description_body':[
  ['От каждого по возможностям, каждому по потребностям', 'У человека может быть важная потребность и не быть денег на её решение. У других уже есть нужные знания, инструменты или время. Мы хотим проверить, какую часть повседневных задач люди смогут решать вместе без денежных расчётов друг с другом. Участие добровольно, а право попросить о помощи сохраняется и у того, кто сегодня ничего не может предложить.'],
  ['Когда можно обратиться за помощью', '«Я знаю два языка» говорит о навыке. «Можно спрашивать меня о переводе учебных материалов» разрешает задать вопрос по этой теме. И только «Да, я переведу этот урок к пятнице» означает согласие на конкретное дело. Разрешение можно отозвать. Отказ не уменьшает прав человека.'],
  ['Что поручить личному ИИ-агенту', 'Начать можно с одной записи о том, что нужно вам. Агент поможет составить план, вспомнить о нём завтра и оценить результат. Если понадобится помощь других людей, вы решите, с кем и чем поделиться. Запись об инструменте не делает его общим, а личный дневник остаётся личным.'],
  ['Почему одной просьбы мало', 'Если многим семьям нужен инструмент лишь изредка, они могут устроить общую мастерскую. Сообщество в другом городе сможет воспользоваться их чертежами, перевести инструкции и рассказать, что пришлось изменить. Так из отдельных дел может вырасти коллективная память.'],
  ['Как принимать решения вместе', 'Участники сами определяют, что передают в общее пользование, как распределяют ограниченные ресурсы и как оспаривают решения. Размер вклада не даёт больше власти. Мы хотим, чтобы разные сообщества могли сотрудничать, сохраняя самостоятельность.'],
  ['Как узнать, стало ли лучше', 'Спросим, чья потребность удовлетворена, кто остался без помощи и сколько времени, материалов и энергии потребовалось. Учтём работу тех, кто помогал, и затраты на технологии. Важно увидеть и случаи, когда привычное решение оказалось лучше.'],
  ['С чего мы начали', 'В открытой демонстрации используется вымышленная просьба о ремонте велосипеда. Поиска участников и отправки сообщений здесь нет. Личного помощника пока проверяем на тестовых данных. Всемирная сеть остаётся целью проекта.']],
 'access_lead':'Начните с открытой демонстрации. Для неё не нужны аккаунт, приглашение или доступ к закрытому стенду.',
 'access_body':'Прежняя страница SIGN IN заменена объяснением доступа. Подтверждённого публичного входа в полноценное приложение нет. Закрытые испытания проводятся отдельно на вымышленных участниках. Сайт не выдаёт приглашения и не просит пароль от Telegram или Hugging Face.',
 'finance_lead':'На этом сайте нет покупки токенов, приёма средств или инвестиционного предложения.',
 'finance_body':'Ранние страницы TOKEN и «Для инвесторов», включая призывы переводить криптовалюту, устарели и заменены этим пояснением. Сейчас первый практический сценарий БЛАГО — добровольная нефинансовая помощь. Исследовательские идеи учёта не являются доступной финансовой функцией, обещанием доходности или обеспечением токена.',
 'notfound_lead':'Возможно, адрес изменился. Начните с демонстрации или откройте описание проекта.',
 'noscript':'Для интерактивного примера нужен JavaScript. Описание проекта и все ссылки доступны без него.',
 'more':'О замысле',
 'planet':'Земля без границ. Линии показывают возможные связи между людьми.',
 'discuss':'Предложить идею на GitHub',
 'safe':'Обсуждение публичное. Используйте вымышленный пример без имён, адресов и контактов. Публикация ни к чему не обязывает.',
 'history':'Как развивалась идея',
 'history_text':'Роман Малоев описал замысел БЛАГО в эссе на Medium в декабре 2021 года. В архиве можно проследить, как менялись предложения об экономике, технологиях и управлении сообществом. Ранние публикации отражают этапы поиска.',
},
'en':{
 'name':'BLAGO',
 'tagline':'We are all<br>neighbours<br>on Earth.',
 'eyebrow':'BLAGO / A vision for a global community',
 'lead':'We’re building BLAGO so people everywhere can have an equal say in how we meet one another’s needs. A personal AI assistant could help you find people who are open to being asked.',
 'cta':'See how it works',
 'fine':'Try a fictional request. No sign-up or real messages.',
 'nav':['Vision', 'Demo', 'Progress', 'Discuss'],
 'skip':'Skip to content',
 'promises':['Equal rights for everyone', 'Help is voluntary', 'People make the decisions'],
 'demo_title':'Let’s fix<br>one bicycle.',
 'notice':'A demonstration using a fictional example. Messages are not sent to anyone.',
 'steps':['Conversation', 'Preview', 'Response'],
 'step_title':'First, in your own words.',
 'step_desc':'A private conversation helps clarify the request. Not every detail belongs in a card for other people.',
 'private':'Private conversation · fictional example',
 'you':'Person',
 'agent':'BLAGO agent',
 'first':'I want to fix my daughter’s bicycle. The chain keeps slipping off.',
 'agent_reply':'I can help you put the request into words. You decide what to show others and who should see it.',
 'neighbors_reply':'Only the neighbours for now',
 'preview_button':'Preview the card',
 'preview_title':'What neighbours will see',
 'audience':'Neighbours only',
 'card_label':'Request for help',
 'request':'The chain keeps slipping off a child’s bicycle. Could a neighbour show me how to adjust it?',
 'edit':'Edit the text',
 'confirm':'Confirm',
 'preview_note':'Review the entire text and the audience. This is still your private draft.',
 'edit_title':'Put it your way',
 'edit_label':'Request text',
 'edit_hint':'Up to 2,000 characters. Use fictional details, without a phone number or address.',
 'save':'Save and review',
 'cancel':'Cancel edit',
 'empty':'Write a request. An empty text cannot be confirmed.',
 'neighbor_title':'The card as a neighbour sees it',
 'received_label':'After your confirmation · in this example',
 'volunteer':'I can take a look at the chain on Saturday',
 'volunteer_label':'An example of a voluntary response',
 'restart':'Try again',
 'learn':'About the project',
 'end_note':'In a real interaction, another person chooses whether to help. This example uses a prewritten response.',
 'aside_preview':'You decide what to show.',
 'aside_preview_text':'This is the complete card text. The fictional audience is neighbours only; there is no real recipient list here.',
 'aside_final':'An opportunity to help.',
 'aside_final_text':'A neighbour sees exactly the text you approved. Your private conversation is not part of the card.',
 'demo_bottom':'No neighbour search, location access or real sending. Anything you type stays only in this page’s memory.',
 'why_title':'May we ask<br>for your help?',
 'why_lead':'Imagine telling your AI assistant, “If someone needs a translation, ask me.” When a request comes in, you decide whether you can help. You can withdraw permission to ask at any time.',
 'values':[
  ['One need', 'Imagine a father who wants to learn to fix his daughter’s bike. He needs a clear lesson in his own language. There is no course nearby.'],
  ['Skills across borders', 'A mechanic abroad offers to film a lesson. A translator has welcomed requests like this one. An assistant could ask whether she has time to help today.'],
  ['Something we share', 'With the authors’ permission, families share the lesson and open a workshop together. The next family has someone to learn from and a place to borrow tools.']],
 'privacy_title':'You choose<br>what to share.',
 'privacy_lead':'You can explain why a task matters in a private conversation. Only the details other people need belong in the request. You review the wording and choose who can see it.',
 'private_label':'01 / In the private conversation',
 'public_label':'02 / Approved card text',
 'privacy_body':'In closed trials with fictional participants we checked that only selected recipients could see a request. We still need to test protection, deletion and recovery of personal data in real conditions.',
 'status_title':'What you can<br>try today',
 'status_lead':'This site demonstrates a single conversation. Our long-term aim is a network of self-governing communities.',
 'statuses':[
  ['On this site', 'A sample request', 'Edit the text and read it from a neighbour’s perspective. The reply is scripted. The example uses no account or live AI model.'],
  ['In testing', 'A personal assistant', 'We use fictional data to test saving a plan, returning to it the next day and recording an outcome. We also test consent before sharing a request.'],
  ['Our goal', 'A worldwide network', 'We want people to find one another through personal AI assistants, build resources together and agree on how to share them.']],
 'checked':'The full application is not open to the public. This site collects neither requests for help nor funds.',
 'about_title':'What would you<br>do together?',
 'about_text':'What could people in different places solve together? Suggest an example or tell us where our approach might fail.',
 'description':'Why we are building BLAGO',
 'code':'Project repository',
 'roadmap':'Research',
 'footer':'We want everyone to be able to ask for help, including those who have nothing to offer in return today.',
 'footer_copy':'BLAGO · a project in development',
 'access':'How to try it',
 'finance':'About earlier materials',
 'article_titles':{'description': 'Why we are building BLAGO', 'access': 'How to try BLAGO', 'finance': 'Money and earlier materials', 'notfound': 'This page is not here'},
 'description_lead':'BLAGO is a project to build a worldwide, decentralised community of equals. We want everyone to have what they need and a voice in decisions about our shared life on Earth.',
 'description_body':[
  ['From each according to their ability, to each according to their needs', 'Someone may have a pressing need without the means to pay for a solution. Someone else may already have the skills, tools or time. We want to see how much people can do together without money changing hands. People choose whether to contribute. Everyone can ask for help.'],
  ['When can someone ask?', '“I speak two languages” describes a skill. “You can ask me about translating teaching materials” gives permission to ask. “Yes, I can translate this lesson by Friday” is consent to a specific task. Permission can be withdrawn. Declining does not cost anyone their rights.'],
  ['A personal AI assistant', 'Start with a private note about something you need. We want the assistant to help you plan, pick up the task tomorrow and assess the result. If you need other people, you choose what to share and with whom. Mentioning a tool does not make it common property. Your diary stays yours.'],
  ['Beyond one request', 'Families that need tools only occasionally might start a shared workshop. People in another town could reuse their plans, translate instructions and share what they changed. This is how everyday work could build a collective memory.'],
  ['How decisions would work', 'People decide what to share, how to allocate scarce resources and how to challenge a decision. A larger contribution gives no one extra authority. We want communities to work together while retaining their independence.'],
  ['What counts as progress?', 'Ask whose needs were met, who missed out and how much time, material and energy the solution required. Include the effort of those who helped and the cost of the technology. Record cases where the usual solution worked better, too.'],
  ['Where we are today', 'The public demo uses a fictional bicycle repair request. It does not find people or send messages. Personal assistant trials use test data. Building a worldwide network is a longer-term goal.']],
 'access_lead':'Start with the open demonstration. No account, invitation or private test environment is needed.',
 'access_body':'The former SIGN IN page now explains access. A public login to a complete application has not been verified. Closed trials are separate and use fictional participants. This website does not issue invitations or ask for your Telegram or Hugging Face password.',
 'finance_lead':'This website offers no token purchase, collection of funds or investment proposal.',
 'finance_body':'Earlier TOKEN and investor pages, including requests to transfer cryptocurrency, are outdated and have been replaced with this explanation. BLAGO’s first practical scenario is voluntary nonfinancial help. Research ideas about accounting are not an available financial service, a promise of returns or token backing.',
 'notfound_lead':'The address may have changed. Start with the demonstration or the project description.',
 'noscript':'The interactive example requires JavaScript. The project description and links work without it.',
 'more':'Our vision',
 'planet':'A globe without borders. Lines illustrate possible connections between people.',
 'discuss':'Suggest an idea on GitHub',
 'safe':'The discussion is public. Use a fictional case without names, addresses or contact details. Posting does not commit you to helping.',
 'history':'How the idea evolved',
 'history_text':'Roman Maloev described the vision for BLAGO in a Medium essay in December 2021. The archive traces how the ideas about economics, technology and shared decisions have changed. Early proposals are part of that history.',
}}
# Retain former home paths without presenting copies as distinct search results.
ROUTES = {
 **discovery.PAGES,
 'ru/index.html': ('ru', 'home'), 'ru/ru_home/index.html': ('ru', 'home'),
 'en/en_home/index.html': ('en', 'home'), 'in/in_home/index.html': ('hi', 'home'),
 '404.html': ('ru', 'notfound'),
}

def esc(s):return html.escape(s,quote=True)
def rel(path,current):
 # Pages may serve 404.html from any depth, including unknown nested URLs.
 if current == '404.html':
  return '/' + path
 return os.path.relpath(path,Path(current).parent).replace(os.sep,'/')
def local(current,lang,kind='home',anchor=''):
 path=rel(discovery.page_path(lang,kind),current).removesuffix('index.html')
 return (path or './')+anchor
def button(label,href=None,action=None,secondary=False):
 cls='button'+(' secondary' if secondary else '')
 return f'<a class="{cls}" href="{href}">{esc(label)} <span aria-hidden="true">↗</span></a>' if href else f'<button type="button" class="{cls}" data-action="{action}">{esc(label)}</button>'
def header(t,current,lang,kind):
 nav=''.join(f'<a href="{local(current,lang,"home",a)}">{esc(label)}</a>' for a,label in zip(['#why','#demo','#status','#about'],t['nav']))
 langs=''.join(f'<a href="{local(current,l,kind if kind!="notfound" else "home")}" lang="{l}" hreflang="{l}"'+(' aria-current="page"' if l==lang else '')+f'>{label}</a>' for l,label in [('ru','Русский'),('en','EN'),('hi','हिन्दी')])
 return f'<div class="wrap"><header class="site-header"><a class="brand" href="{local(current,lang)}"><span class="brand-mark" aria-hidden="true">✳</span><span class="brand-name">БЛАГО <small>BLAGO</small></span></a><nav class="main-nav" aria-label="{"Главная навигация" if lang=="ru" else "Main navigation"}">{nav}</nav><nav class="languages" aria-label="{"Язык" if lang=="ru" else "Language"}">{langs}</nav></header></div>'
def resources(t,current,lang):
 labels = {'ru': 'Принципы БЛАГО', 'en': 'Project principles', 'hi': 'परियोजना के सिद्धांत (अंग्रेज़ी)'}
 links = [(discovery.DOCS+('/blob/main/README.ru.md' if lang=='ru' else ''), labels[lang]),
          (discovery.MEDIUM, {'ru':'Публикации на Medium','en':'Essays on Medium','hi':'Medium पर लेख'}[lang]),
          (discovery.SOURCE, t['code'] if lang!='hi' else 'प्रोजेक्ट का कोड'),
          (discovery.SOURCE+'/pull/62', t['roadmap'] if lang!='hi' else 'शोध प्रस्ताव'),
          (discovery.RESEARCH, discovery.ARCHIVE_LABEL[lang])]
 result = ''
 if ROUTES[current][1] != 'description':
  label = t['description'] if lang!='hi' else 'परियोजना का उद्देश्य'
  result = f'<a href="{local(current,lang,"description")}">{label} ↗</a>'
 result += ''.join(f'<a href="{url}" rel="noreferrer">{label} ↗</a>' for url,label in links)
 return f'<div class="resource-links">{result}</div>'
def feedback(t,lang):
 url=discovery.DOCS+'/issues/new?template=idea-'+lang+'.md'
 return f'<div class="feedback" id="feedback"><a class="button" rel="noreferrer" href="{url}">{esc(t["discuss"])} <span aria-hidden="true">↗</span></a><p>{esc(t["safe"])}</p></div>'

def history(t,lang):
 label='Эссе Романа Малоева' if lang=='ru' else 'Roman Maloev’s essay'
 return f'<h2>{t["history"]}</h2><p>{t["history_text"]}</p><div class="resource-links"><a href="{discovery.ESSAY}" rel="noreferrer">{label} ↗</a><a href="{discovery.ENVIRONMENT}" rel="noreferrer">Well-being environment ↗</a></div>'

def demo(t,current):
 return f'''<section id="demo" class="demo-section" aria-labelledby="demo-heading" data-demo data-default-text="{esc(t['request'])}">
 <div class="wrap"><div class="section-head"><div><span class="section-num">02 / {"ПОПРОБУЙТЕ" if t is TEXT['ru'] else 'TRY IT'}</span><h2 id="demo-heading">{t['demo_title']}</h2></div><p class="demo-intro">{t['notice']}</p></div>
 <ol class="step-rail" aria-label="{"Шаги примера" if t is TEXT['ru'] else 'Demo steps'}">{''.join(f'<li data-step="{i}"'+(' aria-current="step"' if i==0 else '')+f'><b>0{i+1}</b>{label}</li>' for i,label in enumerate(t['steps']))}</ol>
 <div class="demo-workspace"><aside class="demo-aside"><h3 data-aside-title>{t['step_title']}</h3><p data-aside-description>{t['step_desc']}</p><img class="demo-bike" src="{rel('img/bicycle.svg',current)}" width="760" height="550" alt="{"Детский велосипед из примера" if t is TEXT['ru'] else "Child’s bicycle in the example"}"></aside>
 <div class="demo-board">
 <div data-panel="conversation"><p class="demo-kicker">{t['private']}</p><div class="chat-list"><p class="bubble person"><span class="speaker">{t['you']}</span>{t['first']}</p><p class="bubble agent"><span class="speaker">{t['agent']}</span>{t['agent_reply']}</p><p class="bubble person"><span class="speaker">{t['you']}</span>{t['neighbors_reply']}</p></div><div class="demo-actions">{button(t['preview_button'],action='preview')}</div></div>
 <div data-panel="preview" hidden><h3 tabindex="-1" data-focus>{t['preview_title']}</h3><p class="audience">{t['audience']}</p><article class="request-card"><p class="card-label">{t['card_label']}</p><p class="request-text" data-preview-text></p></article><p class="small-note">{t['preview_note']}</p><div class="demo-actions">{button(t['edit'],action='edit',secondary=True)}{button(t['confirm'],action='confirm')}</div></div>
 <div data-panel="editing" hidden><h3 tabindex="-1" data-focus>{t['edit_title']}</h3><label class="edit-label" for="request-text">{t['edit_label']}</label><textarea class="request-input" id="request-text" maxlength="2000" autocomplete="off" spellcheck="false" aria-describedby="edit-hint empty-warning"></textarea><p class="small-note" id="edit-hint">{t['edit_hint']}</p><p class="empty-error" id="empty-warning" hidden>{t['empty']}</p><p class="audience">{t['audience']}</p><div class="demo-actions">{button(t['save'],action='save')}{button(t['cancel'],action='cancel',secondary=True)}</div></div>
 <div data-panel="confirmed" hidden><p class="demo-kicker">{t['received_label']}</p><h3 tabindex="-1" data-focus>{t['neighbor_title']}</h3><p class="audience">{t['audience']}</p><article class="request-card"><p class="card-label">{t['card_label']}</p><p class="request-text" data-final-text></p></article><div class="reply-example"><span class="avatar" aria-hidden="true">↗</span><p><span class="speaker">{t['volunteer_label']}</span>{t['volunteer']}</p></div><p class="small-note">{t['end_note']}</p><div class="demo-actions">{button(t['restart'],action='reset')}{button(t['learn'],href='#about',secondary=True)}</div></div>
 </div></div><p class="demo-status" role="status" aria-live="polite" data-announcement></p><p class="demo-notice">{t['demo_bottom']}</p><noscript><p>{t['noscript']}</p></noscript></div></section>'''
def home(t,current,lang):
 return f'''<main id="main"><div class="wrap"><section class="hero" aria-labelledby="hero-heading"><div><p class="eyebrow">{t['eyebrow']}</p><h1 id="hero-heading">{t['tagline']}</h1><p class="hero-copy">{t['lead']}</p>
 <div class="hero-actions">{button(t['more'],href=local(current,lang,"description"))}<a class="example-link" href="#demo">{t['cta']} <span aria-hidden="true">↓</span></a></div>
 <p class="hero-fine">{t['fine']}</p></div>
 <img class="planet" src="{rel('img/earth.svg',current)}" width="640" height="530" alt="{esc(t['planet'])}"></section><div class="promise-strip">{''.join('<span><i class="dot" aria-hidden="true"></i>'+p+'</span>' for p in t['promises'])}</div></div>
 <section id="why" class="section wrap"><div class="section-head"><div><span class="section-num">01 / {"ЗАЧЕМ БЛАГО" if lang=="ru" else 'WHY BLAGO'}</span><h2>{t['why_title']}</h2></div><p>{t['why_lead']}</p></div><div class="values">{''.join(f'<article class="value"><p class="value-index">0{i+1}</p><h3>{row[0]}</h3><p>{row[1]}</p></article>' for i,row in enumerate(t['values']))}</div></section>
 {demo(t,current)}
 <section class="section privacy-section"><div class="wrap"><div class="section-head"><div><span class="section-num">03 / {"КТО УВИДИТ ПРОСЬБУ" if lang=="ru" else 'WHO SEES THE REQUEST'}</span><h2>{t['privacy_title']}</h2></div><p>{t['privacy_lead']}</p></div><div class="privacy-comparison"><div class="privacy-quote"><p class="eyebrow">{t['private_label']}</p><blockquote>«{t['first']}»</blockquote></div><div class="privacy-quote public"><p class="eyebrow">{t['public_label']}</p><blockquote>«{t['request']}»</blockquote><p class="audience">{t['audience']}</p></div></div><p class="privacy-explanation">{t['privacy_body']}</p></div></section>
 <section id="status" class="section wrap"><div class="section-head"><div><span class="section-num">04 / {"ЧТО УЖЕ РАБОТАЕТ" if lang=="ru" else 'WHAT WORKS TODAY'}</span><h2>{t['status_title']}</h2></div><p>{t['status_lead']}</p></div><div class="status-list">{''.join(f'<article class="status-row"><span class="status-tag">{row[0]}</span><h3>{row[1]}</h3><p>{row[2]}</p></article>' for row in t['statuses'])}</div><p class="checked-date">{t['checked']}</p></section>
 <section id="about" class="section wrap"><div class="about-bottom"><div><span class="section-num">05 / {"ОБСУЖДЕНИЕ" if lang=="ru" else 'JOIN THE DISCUSSION'}</span><h2>{t['about_title']}</h2></div><div><p>{t['about_text']}</p>{feedback(t,lang)}{resources(t,current,lang)}</div></div></section></main>'''
def article(t,current,lang,kind):
 title=t['article_titles'][kind];lead=t[kind+'_lead']
 if kind=='description':body=''.join(f'<h2>{h}</h2><p>{p}</p>' for h,p in t['description_body'])+history(t,lang)+feedback(t,lang)+resources(t,current,lang)
 elif kind=='notfound':body=''
 else:body=f'<p class="route-note">{t[kind+"_body"]}</p>'+resources(t,current,lang)
 return f'<main id="main" class="wrap"><article class="article"><p class="eyebrow">БЛАГО / BLAGO</p><h1>{title}</h1><p class="lead">{lead}</p>{body}{button(t["cta"],href=local(current,lang,"home","#demo"))}</article></main>'
def hindi(current,kind):
 titles={'home':'हम सब इस धरती पर पड़ोसी हैं।','description':'BLAGO का उद्देश्य','access':'BLAGO को कैसे देखें','finance':'पुरानी सामग्री के बारे में'}
 title=titles[kind]
 summary='BLAGO एक ऐसे विकेंद्रीकृत विश्व समुदाय की परिकल्पना है जहाँ सभी को बराबर अधिकार हों। अलग-अलग देशों के लोग मिलकर तय कर सकें कि एक-दूसरे की ज़रूरतें पूरी करने के लिए अपना ज्ञान, समय और संसाधन कैसे साझा करें।'
 detail={'home':'साइकिल की मरम्मत का उदाहरण काल्पनिक है। कोई संदेश किसी को नहीं भेजा जाता। रूसी और अंग्रेज़ी में पूरा इंटरैक्टिव उदाहरण उपलब्ध है।','description':'आप अपने निजी एआई सहायक को किसी खास विषय पर आपसे मदद माँगने की अनुमति दे सकते हैं। जब ज़रूरत आएगी, तब आप तय करेंगे कि मदद करनी है या नहीं। अनुमति कभी भी वापस ली जा सकती है। हम चाहते हैं कि लोग बिना पैसे के लेन-देन के भी मिलकर काम कर सकें। यह अभी परियोजना का लक्ष्य है।','access':'सार्वजनिक ऐप के लिए सत्यापित लॉगिन उपलब्ध नहीं है। इस वेबसाइट का उदाहरण बिना पंजीकरण चलता है। बंद परीक्षण काल्पनिक प्रतिभागियों के साथ होते हैं।','finance':'पुराने TOKEN और निवेश पृष्ठ अब लागू नहीं हैं। यहाँ टोकन खरीदने, धन भेजने या निवेश करने की पेशकश नहीं है। शुरुआती परीक्षण बिना वित्तीय लेन-देन के हैं।'}[kind]
 extra=feedback({'discuss':'GitHub पर सुझाव दें','safe':'यह चर्चा सार्वजनिक है। केवल काल्पनिक उदाहरण दें। निजी जानकारी साझा न करें।'},'en') if kind=='description' else ''
 return f'<main id="main" class="wrap"><article class="article"><p class="eyebrow">BLAGO / БЛАГО</p><h1>{title}</h1><p class="lead">{summary}</p><p>{detail}</p><p class="route-note">यह संक्षिप्त हिंदी परिचय है, पूरा अनुवाद नहीं। विस्तृत सामग्री और प्रदर्शन रूसी तथा अंग्रेज़ी में हैं।</p><div class="demo-actions">{button("रूसी में उदाहरण देखें",href=local(current,"ru","home","#demo"))}{button("View the English example",href=local(current,"en","home","#demo"),secondary=True)}</div><p class="checked-date">ऐप के सार्वजनिक लॉन्च की घोषणा अभी नहीं हुई है।</p>{extra}{resources(None,current,"hi")}</article></main>'
def render(current,lang,kind):
 t=TEXT['ru' if lang=='hi' else lang]
 if lang=='hi':
  # Hindi routes are explicitly labelled summaries; no mixed-language hidden demo.
  navt=dict(t,nav=['उद्देश्य','उदाहरण','प्रगति','सुझाव'])
  top=header(navt,current,'hi',kind).replace(local(current,'hi','home','#demo'),local(current,'ru','home','#demo')).replace(local(current,'hi','home','#why'),local(current,'hi','description')).replace(local(current,'hi','home','#status'),local(current,'ru','home','#status')).replace(local(current,'hi','home','#about'),local(current,'hi','description','#feedback'))
  body=hindi(current,kind)
 else:
  top=header(t,current,lang,kind);body=home(t,current,lang) if kind=='home' else article(t,current,lang,kind)
 csp="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'; worker-src 'none'"
 footer=f'<footer class="site-footer wrap"><div><p class="footer-copy">{t["footer_copy"] if lang!="hi" else "BLAGO · विकास में एक प्रोजेक्ट"}</p><p class="footer-note">{t["footer"] if lang!="hi" else "भागीदारी और जानकारी साझा करना व्यक्ति का अपना निर्णय है।"}</p></div><div class="footer-links"><a href="{local(current,lang,"access")}">{t["access"] if lang!="hi" else "कैसे देखें"}</a><a href="{local(current,lang,"finance")}">{t["finance"] if lang!="hi" else "पुरानी सामग्री"}</a><a href="https://github.com/xBLAGO/web2" rel="noreferrer">GitHub ↗</a></div></footer>'
 script=f'<script src="{rel("js/demo.js",current)}" defer></script>' if lang!='hi' and kind=='home' else ''
 return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{esc(csp)}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#193f32">
{discovery.metadata(lang,kind)}
<link rel="icon" type="image/png" href="{rel("favicon.png",current)}">
<link rel="apple-touch-icon" href="{rel("favicon.png",current)}">
<link rel="stylesheet" href="{rel("css/site.css",current)}">
{script}
</head>
<body><a class="skip-link" href="#main">{t["skip"] if lang!="hi" else "मुख्य सामग्री"}</a>{top}{body}{footer}</body></html>
'''

def output_files():
 for current, (lang, kind) in ROUTES.items():
  yield current, render(current,lang,kind)
 yield from discovery.directory_files().items()

def main():
 for path, content in output_files():
  p=ROOT/path
  p.parent.mkdir(parents=True,exist_ok=True)
  p.write_text(content, encoding='utf-8')
 print(json.dumps({'pages':len(ROUTES),'canonical':len(discovery.PAGES),'languages':{'ru':'full','en':'full','hi':'labelled summary'}}))
if __name__=='__main__':main()
