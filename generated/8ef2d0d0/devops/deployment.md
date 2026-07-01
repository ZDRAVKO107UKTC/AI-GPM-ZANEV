# Деплой стратегия и среда за изпълнение

## Среда за изпълнение

### Хостинг
Можем да използваме хостинг услуги от популярни провайдери като **DigitalOcean**, **AWS** или **Heroku**. За целта ще създадем виртуална машина (VPS) с операционна система Linux, която ще съдържа всички необходими компоненти за изпълнение на проекта.

### Операционна Система
- **Ubuntu Server 20.04 LTS** - тази версия е стабилна и поддържа всички необходими технологии като PHP, MySQL и Apache.

## Деплой стратегия

### 1. Подготовка на проекта за деплой
- **Git репозиторий**: Създайте Git репозиторий в областта на вашия хостинг.
- **Клониране на проекта**: Клонирайте проекта от локалното място в директорията на проекта на хостинга.

### 2. Конфигуриране на сервер

#### 2.1 Установяване на необходимите програми
- **Apache**: Установете Apache за поддръжка на PHP.
  ```bash
  sudo apt update
  sudo apt install apache2 libapache2-mod-php
  ```

- **MySQL**: Установете MySQL и създайте базата данни.
  ```bash
  sudo apt install mysql-server
  sudo mysql_secure_installation
  ```
  След това създайте базата данни и таблиците:
  ```sql
  CREATE DATABASE car_sale_db;
  USE car_sale_db;
  SOURCE /path/to/schema.sql;
  ```

- **PHP**: Уверете се, че всички необходими PHP модули са инсталирани.
  ```bash
  sudo apt install php libapache2-mod-php php-mysql php-gd php-curl php-mbstring
  ```

#### 2.2 Конфигуриране на Apache
- Създайте конфигурационен файл за проекта в директорията `/etc/apache2/sites-available/`.
  ```bash
  sudo nano /etc/apache2/sites-available/car_sale.conf
  ```
  Добавете следната конфигурация:
  ```apache
  <VirtualHost *:80>
      ServerAdmin webmaster@localhost
      DocumentRoot /path/to/project-root

      <Directory /path/to/project-root>
          Options Indexes FollowSymLinks
          AllowOverride All
          Require all granted
      </Directory>

      ErrorLog ${APACHE_LOG_DIR}/error.log
      CustomLog ${APACHE_LOG_DIR}/access.log combined
  </VirtualHost>
  ```
- Активирайте сайта и рестартирайте Apache:
  ```bash
  sudo a2ensite car_sale.conf
  sudo systemctl restart apache2
  ```

### 3. Автоматизация на деплой

#### 3.1 Использоване на Git Webhooks
- Възникнето на промяна в репозитория тригира автоматично деплой.
- Настройте GitHub или GitLab webhook, която да изпраща POST заявка в скрипт за деплой.

#### 3.2 Скрипт за деплой
Създайте скрипт `deploy.sh` в директорията на проекта:
```bash
#!/bin/bash

# Очистете директорията от предходният проект
rm -rf /path/to/project-root/*

# Клонирайте актуалния проект
git clone https://github.com/your-repo/your-project.git /path/to/project-root/

# Изпълнете миграции на базата данни (ако има)
php /path/to/project-root/db_connect.php migrate

# Активирайте сайта в Apache
sudo systemctl restart apache2
```
Дайте права за изпълнение на скрипта:
```bash
chmod +x deploy.sh
```

### 4. Безопасност и мониторинг
- **SSL сертификат**: Използвайте Let's Encrypt за SSL сертификат.
- **Мониторинг**: Использувайте инструменти като Nagios или Prometheus за мониторинг на хостинга.

## Заключение
Техническата визия и деплой стратегията за проекта са цялостни и включват основните функционалности, необходими за уебсайта. Съдържа използването на съвременни технологии като PHP, MySQL, HTML/CSS/JavaScript и Bootstrap, а така и механизми за автоматизиран деплой и мониторинг.
