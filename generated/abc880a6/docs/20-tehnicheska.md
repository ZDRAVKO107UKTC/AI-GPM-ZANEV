### Архитектура на проекта за уебсайт "What to do in a kindergarden"

## Компоненти

1. **HTML/CSS**: Основният структуриран и дизайнерски елемент на сайта.
2. **JavaScript**: Добавя интерактивни функционалности и взаимодействие с потребителите.
3. **Bootstrap**: Облегчава отговорното и адаптивно дизайнване за различни устройства.
4. **CMS (Content Management System)**: Joomla или WordPress за удобен управляване на съдържанието.
5. **SEO-оптимизиране**: Меканизми за по-висок ранг в търсачките резултати.

### Схема на базата данни

```sql
CREATE DATABASE kindergarden_website;

USE kindergarden_website;

-- Таблица за информацията на детския сад
CREATE TABLE kindergarten (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    address VARCHAR(255) NOT NULL,
    phone VARCHAR(15),
    email VARCHAR(100),
    description TEXT
);

-- Таблица за дейностите и учебни акации
CREATE TABLE activities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    age_group VARCHAR(50),
    description TEXT,
    date DATE,
    time TIME,
    location VARCHAR(255)
);

-- Таблица за правила и регламенти
CREATE TABLE rules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT
);

-- Таблица за контактна информация
CREATE TABLE contact_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    phone VARCHAR(15),
    email VARCHAR(100),
    address VARCHAR(255)
);

-- Таблица за заявки за посещение
CREATE TABLE visit_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    message TEXT,
    date_time DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Таблица за календар на събития
CREATE TABLE event_calendar (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    date DATE,
    time TIME,
    location VARCHAR(255)
);

-- Таблица за галерия с фотографии
CREATE TABLE gallery (
    id INT AUTO_INCREMENT PRIMARY KEY,
    image_url VARCHAR(255) NOT NULL,
    caption TEXT,
    uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Индекси
CREATE INDEX idx_activity_age_group ON activities(age_group);
CREATE INDEX idx_event_date ON event_calendar(date);
CREATE INDEX idx_gallery_caption ON gallery(caption);
```

### Файлове и директории

- **.github/workflows/ci.yml**: Конфигурация на CI/CD процеса.
- **Dockerfile**: Директрия за Docker конфигурации.
- **apache-config.conf**: Конфигурационен файл за Apache сервер.
- **app.py**: Основният файл на приложението.
- **backend/api-spec.md**: Спецификация на API-то.
- **backend/auth.md**: Документация за аутентификация и авторизация.
- **backend/business-logic.md**: Документация за бизнес логиката.
- **backend/integrations.md**: Интеграции и зависимости.
- **backend/validation.md**: Валидации на данните.
- **design/accessibility.md**: Достъпност на дизайна.
- **design/design-system.md**: Система за дизайн.
- **design/ui-style.md**: Стил на потребителски интерфейс.
- **design/ux-flows.md**: Протоколи за потребителско опит.
- **devops/deployment.md**: Документация за деплоя.
- **docker-compose.yml**: Конфигурация на Docker Compose.
- **frontend/components.md**: Компоненти на потребителски интерфейс.
- **frontend/interactivity.md**: Интерактивни елементи.
- **frontend/responsive.md**: Адаптивен дизайн.
- **frontend/structure.md**: Структура на потребителски интерфейс.
- **frontend/style-guide.md**: Групировка и стилове за CSS.
- **index.html**: Основният файл на проекта.
- **migrations.sql**: Миграции на базата данни.
- **planning/01-vision.md**: Визия на проекта.
- **planning/02-plan.md**: Планиране и обхват (scope) на проекта.
- **planning/03-architecture.md**: Архитектура на проекта.
- **planning/04-product.md**: Описание на продукта.
- **planning/05-analysis.md**: Анализ на потребности.
- **planning/06-personas.md**: Потребители (personas).
- **qa/functional-tests.md**: Функционални тестове.
- **qa/security-tests.md**: Тестове за сигурност.
- **qa/test-strategy.md**: Стратегия за тестуване.
- **queries.sql**: SQL заявки.
- **requirements.txt**: Заявки на dependencies.
- **schema.sql**: Схема на базата данни.
- **security/code-review.md**: Рецензия на код за сигурност.
- **security/threat-model.md**: Модел на угрози.
- **seed.sql**: Инициализация на базата данни.
- **tests/test_app.py**: Тестове за приложението.

### Документация и ресурси

- **app.py**: Основният файл на приложението, който съдържа логиката на азбучените функционалности.
- **backend/**: Структура за задължителното API и бизнес логика.
- **design/**: Документация за дизайн и потребителски опит.
- **devops/**: Конфигурации за деплоя и CI/CD.
- **frontend/**: Файлове за потребителски интерфейс, включително компоненти, стили и скриптове за взаимодействие.
- **planning/**: Документация за планиране и обхвата на проекта.
- **qa/**: Тестове и документация за качеството на продукта.
- **schema.sql**: Схема на базата данни с таблиците за различните модули на приложението.

### Интеграции и зависимости

- **CMS (Content Management System)**: Joomla или WordPress за удобен управляване на съдържанието.
- **Docker**: За контейнеризиране на приложението и базата данни.
- **CI/CD**: GitHub Actions за автоматизацията на процесите на непрекъснатото интегриране и доставяне.

### Тестове и качество

- **Функционални тестове**: Проверка на функционалността на приложението.
- **Тестове за сигурност**: Обеспечение на сигурната работа на системата.
- **Стратегия за тестуване**: Описание на процеса и стратегията за тестуване.

### Допълнителни ресурси

- **planning/06-personas.md**: Потребители (personas) - документация за потребителите, които ще ползват продукта.
- **design/accessibility.md**: Достъпност на дизайна - документация за разработката на достъпни и ефективни UI/UX елементи.

Тази структура предоставя подробно описание и документация за всички аспекти на проекта, включително дизайн, бизнес логика, тестове и интеграции.
