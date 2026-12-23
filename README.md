# Симулятор сезона «Манчестер Юнайтед»

Страница сама обновляет результаты каждые три часа. Неофициальный фанатский проект.

## Запуск
1. Получите бесплатный ключ: https://www.football-data.org/client/register (придёт на почту).
2. Создайте на GitHub **публичный** репозиторий, например `mu-simulator`, с веткой `main`.
3. Settings → Secrets and variables → Actions → New repository secret.
   Имя: `FOOTBALL_DATA_TOKEN`, значение: ваш ключ.
4. Settings → Pages → Build and deployment → Source: **GitHub Actions**.
5. Загрузите `index.html`, `data.json`, `update.py` (Add file → Upload files).
6. Add file → Create new file, имя `.github/workflows/update.yml`, вставьте содержимое этого файла.
7. Actions → Update and publish → Run workflow. Ссылка на сайт появится в результате запуска.

Ключ нигде в файлы не вписывайте: репозиторий публичный.

## Если не обновляется
Откройте вкладку Actions и посмотрите текст ошибки последнего запуска.
GitHub может запускать расписание с задержкой и отключает его в репозиториях без активности 60 дней.
