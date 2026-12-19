<h1 align="center">🛂 VFS Global Slot Monitor — готовая версия в продаже</h1>

<p align="center">
  <b>Кластерный снайпер слотов VFS Global: ловит открытие даты 24/7 и мгновенно шлёт алерт (и бронирует).</b><br>
  <sub>Мульти-нода • residential-прокси • обход Cloudflare + Turnstile • Telegram • авто-бронь</sub>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Версия-актуальная%20%E2%80%94%20все%20апдейты-6f42c1?style=for-the-badge">
  <img src="https://img.shields.io/badge/Режим-24%2F7%20systemd-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/Статус-PRODUCTION-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/Цена-по%20запросу-2ea44f?style=for-the-badge">
</p>

<p align="center">
  <b>🇷🇺 Русский</b> · <a href="#-english">🇬🇧 English</a>
</p>

<p align="center">
  <a href="mailto:git.webdev.tool@gmail.com?subject=VFS%20Global%20Monitor%20%E2%80%94%20purchase">
    <img src="https://img.shields.io/badge/%F0%9F%9B%92%20%D0%9A%D0%A3%D0%9F%D0%98%D0%A2%D0%AC%20%2F%20%D0%A6%D0%95%D0%9D%D0%90-2ea44f?style=for-the-badge">
  </a>
</p>

---

## 💎 Что это

Снайпер на слоты записи **VFS Global**. Сидит на API `lift-api.vfsglobal.com` круглосуточно, ловит момент открытия даты и мгновенно шлёт алерт — опционально сразу бронирует слот (`instant_book`, 6 шагов API VFS). Открытые даты уходят за **секунды**, руками не успеть.

> В продаже — **актуальная версия** со всеми последними апдейтами и доработками. Код в репозитории — демонстрационная OSS-база; боевая сборка идёт отдельно, настроенная под рабочую нагрузку.

---

## 🚀 Что внутри (актуальная версия)

- 🧩 **Кластер из нескольких нод** — каждая нода держит свой срез аккаунтов, свои residential-прокси, свою каденцию. Упала одна — остальные продолжают.
- 🛡️ **Обход Cloudflare + Turnstile** — `AntiCloudflareTask` → `cf_clearance` (кэш и переиспользование), `AntiTurnstileTaskProxyLess` на логине (Capsolver).
- 🔁 **Пул токенов** — холодный аккаунт по `last_login`, кулдауны на 429, авто-релогин по истечении (~6ч).
- 🌐 **Ротация residential-прокси** — страна под регион визового центра, смена sid при промахе `cf_clearance`.
- 👀 **`datewatch`** — отдельный демон читает `earliestDate` по всем категориям, дата не теряется даже при soft-block основного пула.
- 🩺 **Watchdog** — перезапуск упавшего сервиса, алерт при «ослеплении» ноды.
- 📲 **Оповещения в 3 канала** — Telegram (broadcast + бот-команды), плюс расширяемый `notifier.py`.
- 🎯 **Центральный конфиг целей** (`target.py`) — пресеты по странам/центрам, одно место для настройки.
- ⚡ **Авто-бронь** — опциональный `instant_book` ловит и бронирует пойманный слот.
- 🧑‍💻 **Лицевая проверка (liveness) — 2 режима** под разные задачи и возможности агентства: лёгкий режим под поток/минимум ресурсов и усиленный режим под строгие центры. Выбираешь под свою нагрузку.

---

## 📦 Комплектация

- ✅ Исходники (Python), чистая структура, боевая сборка
- ✅ Готовые `systemd`-юниты (poller, datewatch, watchdog)
- ✅ Конфиг под свои страны / центры / аккаунты / прокси / Telegram
- ✅ Инструкция по развёртыванию кластера
- ✅ Помощь с первым запуском
- ✅ **Актуальная версия** — все последние апдейты и доработки

---

## 🎯 Кому подойдёт

Визовым агентствам и посредникам по записи в VFS Global. Один инструмент — стабильный поток слотов по нужным центрам.

---

## 💰 Цена и связь

Цена **по запросу** — зависит от числа стран/центров и объёма. Работа через **гаранта** приветствуется.

<p align="center">
  <a href="mailto:git.webdev.tool@gmail.com?subject=VFS%20Global%20Monitor%20%E2%80%94%20purchase">
    <img src="https://img.shields.io/badge/%E2%9C%89%20%D0%9D%D0%B0%D0%BF%D0%B8%D1%81%D0%B0%D1%82%D1%8C%20%D0%BD%D0%B0%20%D0%BF%D0%BE%D1%87%D1%82%D1%83-D14836?style=for-the-badge&logo=maildotru&logoColor=white">
  </a>
</p>

<p align="center">📧 <b><code>git.webdev.tool@gmail.com</code></b></p>

---
---

<h1 align="center">🇬🇧 English</h1>

<h2 align="center">🛂 VFS Global Slot Monitor — ready-to-run version for sale</h2>

<p align="center">
  <b>Cluster-aware VFS Global slot sniper: catches a date opening 24/7 and instantly alerts (and books).</b><br>
  <sub>Multi-node • residential proxies • Cloudflare + Turnstile bypass • Telegram • auto-book</sub>
</p>

<p align="center">
  <a href="mailto:git.webdev.tool@gmail.com?subject=VFS%20Global%20Monitor%20%E2%80%94%20purchase">
    <img src="https://img.shields.io/badge/%F0%9F%9B%92%20BUY%20%2F%20PRICE-2ea44f?style=for-the-badge">
  </a>
</p>

### 💎 What it is

A sniper for **VFS Global** appointment slots. It sits on the `lift-api.vfsglobal.com` API around the clock, catches the moment a date opens and instantly alerts — optionally booking the slot right away (`instant_book`, 6 VFS API steps). Open dates are gone in **seconds**; by hand there is no chance.

> For sale — the **current version** with all the latest updates and improvements. The code in this repo is a demo OSS base; the production build ships separately, tuned for real load.

### 🚀 What's inside (current version)

- 🧩 **Multi-node cluster** — each node holds its own slice of accounts, its own residential proxies, its own cadence. One dies, the rest keep watching.
- 🛡️ **Cloudflare + Turnstile bypass** — `AntiCloudflareTask` → cached `cf_clearance`, `AntiTurnstileTaskProxyLess` on login (Capsolver).
- 🔁 **Token pool** — coldest account by `last_login`, cooldowns on 429, auto-relogin on expiry (~6h).
- 🌐 **Residential proxy rotation** — country pinned to the visa center's region, sid rotation on a `cf_clearance` miss.
- 👀 **`datewatch`** — a separate daemon reads `earliestDate` for every category, so a date is not missed even when the main pool is soft-blocked.
- 🩺 **Watchdog** — restarts a crashed service, alerts if a node goes blind.
- 📲 **3-channel notifications** — Telegram (broadcast + bot commands) plus an extensible `notifier.py`.
- 🎯 **Central target config** (`target.py`) — country/center presets, one place to tune.
- ⚡ **Auto-book** — optional `instant_book` catches and books a caught slot.
- 🧑‍💻 **Liveness / face check — 2 modes** for different tasks and agency capabilities: a light mode for throughput / minimal resources and a hardened mode for strict centers. Pick the one that fits your load.

### 📦 What's included

- ✅ Source code (Python), clean structure, production build
- ✅ Ready-to-use `systemd` units (poller, datewatch, watchdog)
- ✅ Config for your countries / centers / accounts / proxies / Telegram
- ✅ Cluster deployment guide
- ✅ First-launch support
- ✅ **Current version** — all the latest updates and improvements

### 🎯 Who it's for

Visa agencies and VFS Global appointment intermediaries. One tool — a steady stream of slots at the centers you need.

### 💰 Price & contact

Price **on request** — depends on the number of countries/centers and volume. Escrow / middleman welcome.

<p align="center">
  <a href="mailto:git.webdev.tool@gmail.com?subject=VFS%20Global%20Monitor%20%E2%80%94%20purchase">
    <img src="https://img.shields.io/badge/%E2%9C%89%20Email%20us-D14836?style=for-the-badge&logo=maildotru&logoColor=white">
  </a>
</p>

<p align="center">📧 <b><code>git.webdev.tool@gmail.com</code></b></p>

---

<sub>⚠️ Софт предоставляется для автоматизации записи на приём. Ответственность за использование несёт покупатель. — Provided for automating appointment booking; the buyer is responsible for its use.</sub>
