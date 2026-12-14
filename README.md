# БЛАГО · публичное знакомство

Статический сайт, русский основной; интерактивный вымышленный пример ремонта велосипеда. Данные демонстрации живут только в памяти страницы. Регистрации, LLM и отправки нет.

## Просмотр

Python 3: `python3 -m http.server 8765 --bind 127.0.0.1`. Открыть http://127.0.0.1:8765/.
Для телефона в той же Wi-Fi сети: `python3 -m http.server 8765 --bind 0.0.0.0`; открыть http://IP-МАКА:8765/. Сервер лучше запускать из экспортированного каталога `site`, не из Git checkout.

## Проверки

`python3 tools/check_site.py` — маршруты, ссылки, CSP, неизменность CNAME.
`npm ci && npm test` — свежие контексты Chrome, desktop/360px, шрифт 200%, демонстрация и утечки.
На Linux задать `CHROME_EXECUTABLE=/usr/bin/google-chrome`; на Mac используется установленный Chrome.
`python3 tools/build_site.py` — воспроизводит готовые HTML и sitemap из RU/EN/HI текстов.
`python3 tools/package_preview.py --source COMMIT_SHA --output /tmp/blago-preview-NEW` — статический ZIP с manifest и SHA256, без публикации.

## Публикация

GitHub Pages: legacy build, **main / (root)**; CNAME `xblago.space`. Ветка PR не публикует сайт. Workflow только проверяет и сохраняет архив/скриншоты. Решение о merge и обновлении основного домена принимает Роман.

Подробности, источники, маршруты и ограничения: [отчёт](docs/redesign/REPORT.md).
