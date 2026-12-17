# ЛР 12 · Эксплуатация BookNest
Публичный адрес и сертификат пока не получены. books.example.org во всех примерах замените выданным именем. Конфигурация рассчитана на Ubuntu, Docker Engine с Compose v2 и штатный Nginx. В корне Git-репозитория должны лежать файлы из Lab12.

## Сервер
1. Создайте пользователя с sudo и установите его открытый SSH-ключ. Проверьте вход по ключу и sudo во втором терминале. Оставьте первую сессию открытой. Убедитесь, что sshd слушает 22. Создайте /etc/ssh/sshd_config.d/00-booknest.conf со строками `PermitRootLogin no`, `PasswordAuthentication no`, `KbdInteractiveAuthentication no`. Проверьте `sudo sshd -t` и `sudo sshd -T`, затем `sudo systemctl reload ssh`. Повторно проверьте вход.
2. Обновите пакеты и установите Docker с плагином Compose из репозитория Docker. Проверьте `docker compose version`. Установите остальное через `sudo apt update && sudo apt install nginx certbot python3-certbot-nginx ufw git`. Разрешите входящие TCP только на 22, 80 и 443 в облачной панели и UFW. Проверьте существующие правила перед включением.
```sh
sudo ufw default deny incoming
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status verbose
```
3. Направьте A-запись домена на VPS, AAAA добавьте только для работающего IPv6. Сверьте `getent ahosts books.example.org`. Клонируйте собственный репозиторий, перейдите в корень. Команды Docker выполняйте с правами доступа к Docker.
```sh
umask 077
python3 configure.py
chmod 600 .env
```
В .env замените ORIGINS на ["https://books.example.org"], сохраните WEB_PORT=8080. Генератор создаёт новые пароли и ключ. Не переносите секреты разработки. При первом запуске bootstrap создаст две роли и шесть книг. Адреса аккаунтов указаны в .env, пароли передайте проверяющему приватно. Смена переменной после создания пользователя не меняет его хеш в БД.
```sh
docker compose up -d --build --wait
docker compose ps
docker compose exec api alembic current
curl -fsS http://127.0.0.1:8080/health
sudo install -m 644 deploy/booknest.conf /etc/nginx/sites-available/booknest
sudo sed -i 's/books.example.org/ВАШ-ДОМЕН/g' /etc/nginx/sites-available/booknest
sudo ln -s /etc/nginx/sites-available/booknest /etc/nginx/sites-enabled/booknest
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d books.example.org --redirect
sudo systemctl enable --now certbot.timer
sudo certbot renew --dry-run
curl -I http://books.example.org
curl -fsS https://books.example.org/health
curl -I https://books.example.org/books/1
```
Замените ВАШ-ДОМЕН до запуска команды. Certbot меняет конфигурацию системного Nginx после проверки владения доменом. Проверьте редирект 301/308, валидный сертификат и 200 для прямой ссылки. Через браузер зарегистрируйте читателя, затем под библиотекарем создайте и измените книгу. Под читателем оформите и верните её. Приложите Lighthouse и снимки после фактической проверки.

## Копия и восстановление
```sh
dump=$(sh deploy/backup.sh)
sh deploy/restore-test.sh "$dump"
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "SELECT count(*) FROM books; SELECT count(*) FROM loans;"'
```
Сравните количества и ревизию. Скрипт создаёт отдельную проверочную БД и выводит её имя. Рабочая база остаётся на месте. Для аварийного переключения остановите запись, восстановите последний проверенный дамп в новую БД в том же кластере, укажите её имя в POSTGRES_DB и пересоздайте сервисы. Проверьте миграции и выдачу. Для отката верните имя прежней БД до возобновления записи. Копии храните зашифрованными вне VPS.

## Обновление
После резервного копирования выполните `git pull --ff-only`, затем `docker compose up -d --build --wait` и `docker compose restart web` для повторного разрешения имени api. Проверьте `docker compose exec api alembic current`, /health и изменённую страницу. Журналы контейнеров ограничены тремя файлами по 10 МБ.

## Диагностика
- Нет ответа — проверьте DNS, `sudo ss -lntp`, firewall, `sudo nginx -t` и `sudo journalctl -u nginx -n 60`.
- 502 — сравните /health через домен и loopback, проверьте `docker compose ps`, `docker compose logs --tail=100 web api db`. Ищите идентификатор запроса из интерфейса.
- Ошибки БД — проверьте `df -h`, `docker compose exec db pg_isready`, ревизию и доступность тома. Не удаляйте том для исправления ошибки.
- 401 или 429 — проверьте время сервера, срок токена, частоту входов. Ограничение за прокси может быть общим для нескольких клиентов. Для полноценной эксплуатации настройте доверенные адреса прокси и общий счётчик запросов.
