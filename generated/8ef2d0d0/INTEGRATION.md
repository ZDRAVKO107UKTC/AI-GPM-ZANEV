## Съдържание

### Введение
Техническата визия за проекта е цялостна и включва основните функционалности, необходими за уебсайта. Съдържа използването на съвременни технологии като PHP, MySQL, HTML/CSS/JavaScript и Bootstrap, за да се гарантира ефективно и безопасно разработка.

### Основни функционалности
- **Начална страница**
  - Съдържа основните линкове и информация за уебсайта.
  
- **Регистрация**
  - Потребител може да се регистрира, въведейки потребителско име, имейл, парола и изгружаща снимка.
  - Снимката е обработена и запазена в базата данни.

- **Логин**
  - Потребител може да се удостовери с помощта на потребителското име и хешуваната парола.

- **Списък с продукти**
  - Съдържа всички продукти, добавени от потребителите.
  - Потребителят може да изгледа детайлите за всеки продукт.

- **Добавяне и изтриване на продуктите**
  - Потребител може да добавя нов продукт или да изтрива съществуващ продукт.
  - Операциите с продукти са реализирани чрез форма и обработка на данните в PHP.

- **Профилна страница**
  - Потребителят може да види и редактира своите лични данни.

### Технически решения
#### Инструменти
- **PHP** за бекенд разработка.
- **MySQL** за базата данни.
- **HTML/CSS/JavaScript** за фронтенд разработка.
- **Bootstrap** за стилизация и адаптивен дизайн.
- **Git** за управление на версийите.

#### Структура на проекта
```
/project-root
  /assets
    /css
    /js
    /images
  /includes
    header.php
    footer.php
  /pages
    index.php
    register.php
    login.php
    products.php
    add_product.php
    delete_product.php
    profile.php
  config.php
  db_connect.php
  functions.php
```

#### База данни
- Таблица `users` за потребителите (id, username, email, password_hash, profile_image)
- Таблица `products` за продуктите (id, user_id, name, description, price, image)

### Функционалности

1. **Регистрация**
   - Използване на HTML за формата.
   - PHP код за обработка на данните и записване в базата данни.

2. **Логин**
   - Использоване на HTML за формата.
   - PHP код за проверка на потребителското име и парола, използвайки хеш.

3. **Списък с продукти**
   - Използване на SQL заявки за извличане на данните от базата данни.
   - PHP код за обработка на заявките и генериране на HTML контент.

4. **Добавяне и изтриване на продуктите**
   - Форми за добавяне и изтриване на продукти.
   - PHP код за обработка на данните и актуализация на базата данни.

5. **Профилна страница**
   - Използване на HTML за формата.
   - PHP код за отрязване и отобразяване на потребителските данни.

### Безопасност
- Хешуване на паролите при регистрацията.
- Защита от SQL инъекции.
- Защита от XSS атаки.

### Изглед и адаптивен дизайн
- Использоване на Bootstrap за стилизация и адаптивен дизайн.

### Тестувание
- Модулно тестуване на всички функционалности.
- Интеграционно тестуване на системата.

## Заключение
Техническата визия за проекта е цялостна и включва основните функционалности, необходими за уебсайта. Съдържа използването на съвременни технологии като PHP, MySQL, HTML/CSS/JavaScript и Bootstrap, за да се гарантира ефективно и безопасно разработка.

---

### Налични файлове в проекта:
- `.github/workflows/ci.yml`
- `Dockerfile`
- `backend/api-spec.md`
- `backend/auth.md`
- `backend/business-logic.md`
- `backend/integrations.md`
- `backend/validation.md`
- `design/accessibility.md`
- `design/design-system.md`
- `design/ui-style.md`
- `design/ux-flows.md`
- `devops/deployment.md`
- `docker-compose.yml`
- `docs/00-uvod.md`
- `docs/10-teoria.md`
- `docs/20-tehnicheska.md`
- `docs/30-rakovodstvo.md`
- `frontend/components.md`
- `frontend/interactivity.md`
- `frontend/responsive.md`
- `frontend/structure.md`
- `frontend/style-guide.md`
- `planning/01-vision.md`
- `planning/02-plan.md`
- `planning/03-architecture.md`
- `planning/04-product.md`
- `planning/05-analysis.md`
- `planning/06-personas.md`
- `project-root/config.php`
- `project-root/db_connect.php`
- `project-root/functions.php`
- `project-root/includes/footer.php`
- `project-root/includes/header.php`
- `project-root/pages/add_product.php`
- `project-root/pages/add_product_process.php`
- `project-root/pages/delete_product.php`
- `project-root/pages/edit_product.php`
- `project-root/pages/edit_product_process.php`
- `project-root/pages/index.php`
- `project-root/pages/login.php`
- `project-root/pages/login_process.php`
- `project-root/pages/products.php`
- `project-root/pages/register.php`
- `project-root/pages/register_process.php`
- `project-root/queries.sql`
- `project-root/schema.sql`
- `project-root/seed.sql`
- `qa/functional-tests.md`
- `qa/security-tests.md`
- `qa/test-strategy.md`
- `raw/frontend_lead.txt`
- `security/code-review.md`
- `security/threat-model.md`
- `tests/test_app.py`

### Текущ код на проекта:
```sql
--- schema.sql ---
CREATE DATABASE car_sale_db;

USE car_sale_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash CHAR(255) NOT NULL,
    profile_image VARCHAR(255)
);

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    image VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

---

Този документ описва техническата визия за проекта и съдържа информацията за структурата на проекта, функционалностите, технологиите и безопасността.
