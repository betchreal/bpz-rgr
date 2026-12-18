# РГР «Безпека програмного забезпечення» — аудит застосунку «Документообіг»

Матвійчук М. В., ІП-34 · варіант 10 · профіль «ін'єкції та XSS».
Ціль аудиту — навчальний вразливий застосунок лабораторної роботи 5 (`target/`).

> Застосунок навмисно вразливий. Запускати лише в цьому стенді. Порт публікується
> тільки на 127.0.0.1, сам застосунок не має виходу в зовнішню мережу.
> Застосування до сторонніх систем заборонено (ст. 361–363-1 КК України).
> Усі дані синтетичні.

## Склад

| Шлях | Призначення |
|---|---|
| `target/` | ціль аудиту; на етапі 4 тут вносяться виправлення |
| `proxy/` | nginx, єдина точка доступу до стенда з хоста |
| `docker-compose.yml` | стенд: `proxy`, `vulnapp`, `internal`; сервіс `audit` |
| `audit/` | образ зі сканерами, правила Semgrep, скрипт прогону |
| `reports/before`, `reports/after` | звіти сканерів до і після виправлень |
| `tests/` | регресійні тести проти працюючого стенда |
| `threat_model/`, `cvss.py` | шаблони моделі загроз і калькулятор CVSS |

Мережа `isolated` має `internal: true`: `vulnapp` і `internal` не мають маршруту назовні.
Хост бачить застосунок лише через `proxy`, що підключений до обох мереж.

## Стенд

```bash
cp .env.example .env
docker compose up -d --build
docker compose ps
curl -s http://127.0.0.1:8080/ | head
docker compose down -v
```

## Автоматизований аналіз

```bash
docker compose run --rm audit before
docker compose run --rm audit after
```

SAST — Bandit і Semgrep (`audit/rules`), SCA — pip-audit і SBOM CycloneDX
по `target/requirements.txt`, секрети — gitleaks. Звіти пишуться в `reports/<стан>/`.

## Регресійні тести

```bash
pip install requests pytest
pytest tests/ -v
```
