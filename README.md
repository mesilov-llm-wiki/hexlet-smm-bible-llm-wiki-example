# SMM Bible: пример llm-wiki

Учебный пример [llm-wiki](https://github.com/mesilov/llm-wiki-skill): wiki знаний,
собранная навыками `wiki-*` из руководства SMM Bible.

Исходные материалы — руководство SMM Bible, авторы — Хекслет
(https://smm.hexlet.io/, https://github.com/mesilov/smm-bible). Этот
репозиторий — учебный пример llm-wiki, собранной на основе руководства.
Материалы распространяются с сохранением атрибуции авторства.

Изображения на странице [с примерами](knowledge/content/image-examples.md) взяты
с Wikimedia Commons, это общественное достояние. Авторы и адреса файлов — в
[описании источника](raw/2026-12-23-public-domain-images/README.md).

## Версии

- llm-wiki: ветка `dev`, commit
  [`1497cb8`](https://github.com/mesilov/llm-wiki-skill/tree/1497cb8836319b0295f3d72aeb3e76d37bae2a10),
  до выпуска 0.3.0. Корпус ведётся в формате OKF 0.3. Точная ревизия и хеши
  файлов набора — в [skill-version.json](skill-version.json).
- Источник: commit
  [`6786b39`](https://github.com/mesilov/smm-bible/tree/6786b3987ac4d2e92a95eb50480e49159571b3cc/docs)
  репозитория `mesilov/smm-bible`. Ревизия каждого снимка указана в его README в `raw/`.

## Устройство

| Путь | Содержание |
| --- | --- |
| [raw/](raw/README.md) | Снимки `docs/` из smm-bible и изображения с Wikimedia Commons без изменений |
| [knowledge/](knowledge/index.md) | Страницы знаний, глоссарий и журнал изменений |
| `.agents/skills/` | Навыки `wiki-query`, `wiki-ingest`, `wiki-update`, `wiki-lint` |
| `bin/wiki/` | CLI механических проверок и обновления набора |
| [scripts/sync_raw.py](scripts/sync_raw.py) | Служебный скрипт получения нового снимка |

## Работа с примером

Новый снимок источника создаёт отдельную единицу `raw/YYYY-MM-DD-smm-bible-<sha>/`
и не перезаписывает прежние:

```bash
python3 scripts/sync_raw.py
```

После этого навык `wiki-ingest` переносит изменения в `knowledge/`.
Вопросы по wiki задают через `wiki-query`.

Проверки ссылок и структуры источников (для `raw-lint` нужен PyYAML из
`bin/wiki/requirements.txt`):

```bash
bin/wiki/lint --dry-run
bin/wiki/raw-lint --json
```

CLI проверяет только ссылки и структуру. Смысл и актуальность знаний он
не подтверждает.

Состояние на 2026-11-30: `okf-lint`, `meta-lint` и `raw-lint` проходят без
ошибок, страниц-сирот нет. `lint` сообщает об ошибках только во вложениях
`raw/`: исходные файлы руководства содержат ссылки сайта VitePress вида
`/guide/...`. Снимок намеренно не правится; исправление проверки — на стороне
набора llm-wiki.
