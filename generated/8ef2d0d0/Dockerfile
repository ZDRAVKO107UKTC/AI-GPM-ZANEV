# Изгражда се от образа на PHP
FROM php:7.4-apache

# Установява необходимите модули и зависимости
RUN docker-php-ext-install pdo_mysql mysqli

# Копира конфигурационния файл за Apache
COPY apache-config.conf /etc/apache2/sites-available/000-default.conf

# Копира проекта в директорията на Apache
COPY project-root /var/www/html/project-root

# Сетира права за папката с изображенията
RUN mkdir -p /var/www/html/project-root/assets/images \
    && chown -R www-data:www-data /var/www/html/project-root/assets/images

# Стартира Apache
CMD ["apache2-foreground"]
