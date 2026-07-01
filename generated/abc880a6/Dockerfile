# Основен образ с Apache и PHP
FROM php:7.4-apache

# Копиране на конфигурационния файл за Apache
COPY apache-config.conf /usr/local/apache2/conf/httpd.conf

# Установка на необходимите PHP модули
RUN docker-php-ext-install pdo_mysql mysqli

# Копиране на проекта в директорията за документи на Apache
COPY . /var/www/html

# Установка на Composer (ако е необходимо)
RUN curl -sS https://getcomposer.org/installer | php -- --install-dir=/usr/local/bin --filename=composer

# Установка на зависимости на проекта (ако има composer.json)
RUN composer install --no-dev --optimize-autoloader
