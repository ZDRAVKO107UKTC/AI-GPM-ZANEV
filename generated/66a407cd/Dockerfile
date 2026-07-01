# Използвай базов образ за PHP и MySQL
FROM php:7.4-apache

# Копирай конфигурационния файл на Apache в контейнера
COPY apache-config.conf /usr/local/apache2/conf/httpd.conf

# Установи необходимите PHP расширения
RUN docker-php-ext-install pdo_mysql

# Скопирай проекта в директорията за документи на Apache
COPY . /var/www/html

# Установи зависимости на проекта (ако имаш composer.json)
WORKDIR /var/www/html
RUN composer install --no-dev --optimize-autoloader

# Осигури, че Apache ще стартира при стартирането на контейнера
CMD ["apache2-foreground"]
