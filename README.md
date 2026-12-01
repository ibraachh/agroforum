# International Agro Business Forum — agrobusiness.az

Статический многостраничный сайт на трёх языках (AZ в корне, EN в `/en/`, TR в `/tr/`).
CMS и базы данных нет: контент лежит в JSON, HTML собирает генератор на чистом Python 3 (только stdlib).
Сгенерированный HTML коммитится в репозиторий, поэтому деплой не меняется.

Полная спецификация: `docs/ARCHITECTURE.md` (URL-карта, состав страниц, схема данных, политика фактов,
CSS/JS-контракт, SEO, проверки). Источники каждого факта: `docs/audit/*.md`.

## Как устроен контент

```
content/
  site.json            — общее: организация, контакты, соцсети, activeForum, тексты главной и «О форуме»,
                         «Почему участвовать», форматы, FAQ, футер, ВСЕ UI-строки, SEO по умолчанию
  forums/2023.json     — по одному файлу на каждый форум: даты, место, обзор, цифры (с источником),
  forums/2024.json       программа, панели, спикеры, партнёры ПО ГОДУ, галерея, видео, документы,
  forums/2026.json       новости, регистрация, SEO
  forums/2027.json
build/
  build.py             — генератор (по одной функции на шаблон: home, about, forum-upcoming,
                         forum-archive, forums-index, gallery, 404)
  check.py             — валидатор готового сайта
  common.py            — общие хелперы (парсер HTML, размеры картинок, проверка ссылок)
site/                  — результат сборки + ассеты
  index.html, en/, tr/, about/, forums/, gallery/, 404.html, sitemap.xml, robots.txt   ← генерируется
  assets/css/site.css, assets/js/site.js                                               ← пишутся руками
  assets/img, assets/video, assets/docs, assets/data/youtube.json
```

Правила:
- Каждое человекочитаемое поле — `{"az": "...", "en": "...", "tr": "..."}`. Имена людей и компаний — обычные строки.
- Картинки: `{"src": "/assets/...", "width": W, "height": H, "alt": {az,en,tr}}`, размеры реальные
  (`sips -g pixelWidth -g pixelHeight файл.jpg`). Сборка падает, если файл отсутствует или размер не совпадает.
- Факты — только подтверждённые (см. §5 ARCHITECTURE.md). Неподтверждённое = «скоро», ничего не выдумываем,
  суммарные цифры по всем форумам не показываем, партнёров одного года в другой не копируем.
- Старые `style.css`, `main.js`, `i18n.js` вынесены из `site/` в `legacy/assets/` (не деплоятся, только для справки).

## Сборка

```bash
python3 build/build.py   # пишет все страницы, sitemap.xml, robots.txt; выход ≠ 0 при пропущенном переводе,
                         # отсутствующем файле или битой внутренней ссылке
python3 build/check.py   # проверяет готовый HTML: ссылки/якоря, один H1 и порядок заголовков, длину title (≤60)
                         # и description (≤155), canonical + hreflang, JSON-LD, img width/height/alt/loading,
                         # азербайджанские слова на EN/TR страницах, sitemap/robots; выход ≠ 0 при ошибке
```

Локальный просмотр:
```bash
cd site && python3 -m http.server 4188   # http://localhost:4188
```

## Как добавить форум 2028

1. Создать `content/forums/2028.json` по образцу `2027.json`: `"status": "upcoming"`, даты (`startISO`),
   место, организаторы, `registration` (`"open"` + ссылки BirBilet по языкам, когда продажа открыта),
   `comingSoon`, `seo`, `heroImage`/`cardImage`, `sources`.
2. В `content/forums/2027.json` поставить `"status": "completed"`, `"registration": {"status": "closed", ...}`,
   дописать итоговые данные (цифры с источником, программу, спикеров, партнёров 2027, галерею, видео).
3. В `content/site.json` поставить `"activeForum": 2028` и обновить тексты, где явно упоминается IV форум /
   18 мая 2027 (hero главной, финальный CTA, FAQ, «О форуме», SEO главной, баннер на /forums/).
4. `python3 build/build.py && python3 build/check.py` — новая страница `/forums/2028/`, архивная `/forums/2027/`,
   меню, sitemap и hreflang появятся автоматически.
5. Закоммитить `content/` и сгенерированный `site/`.

## YouTube-лента

`scripts/youtube-feed.sh` обновляет `site/assets/data/youtube.json`; `site.js` подмешивает ролики в ленту видео.
Cron на сервере:
```
*/30 * * * * root /var/www/agroforum/scripts/youtube-feed.sh >/dev/null 2>&1
```

## Деплой (без изменений)

1. Локально: правка `content/` → `python3 build/build.py && python3 build/check.py`.
2. Закоммитить и запушить вместе с сгенерированным `site/`.
3. На сервере: `bash /var/www/agroforum/deploy.sh` (git reset на origin/main + reload nginx).

## Рекомендуемые доработки nginx / Cloudflare

- Своя страница 404: `error_page 404 /404.html;` в server-блоке (страница уже генерируется, `noindex`).
- 301 `www.agrobusiness.az` → `https://agrobusiness.az` (один канонический хост; canonical/hreflang уже на apex).
- 301 `/index.html` → `/` (и `/en/index.html` → `/en/`, `/tr/index.html` → `/tr/`), например:
  `location ~ ^(.*/)index\.html$ { return 301 $1; }`
- Старые ссылки вида `/#y2024`, `/#sponsorship` обрабатывает встроенный скрипт на главной (редирект на новые URL).
