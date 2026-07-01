# API спецификация за KinderGarden Website

## Общо описание
Този документ описва endpoints, методи, параметри и отговори за RESTful API на уебсайта KinderGarden.

## Base URL
```
https://kindergarden.com/api/v1/
```

## Endpoints

### 1. Информация за градина
**Endpoint:** `/kindergarten`
**Метод:** `GET`
**Описание:** Връща информация за детската градина.

**Отговор:**
```json
{
    "id": 1,
    "name": "KinderGarden",
    "address": "ул. Св. Иван, б. 5",
    "phone": "+359 88 123 4567",
    "email": "info@kindergarden.com"
}
```

### 2. Услуги
**Endpoint:** `/services`
**Метод:** `GET`
**Описание:** Връща всички услуги на детската градина.

**Отговор:**
```json
[
    {
        "id": 1,
        "title": "Редовни класове",
        "description": "Услуга за редовно обучение на децата.",
        "image_url": "https://kindergarden.com/images/services/class.jpg"
    },
    {
        "id": 2,
        "title": "Индивидуално обучение",
        "description": "Услуга за индивидуално развитие и обучение на децата.",
        "image_url": "https://kindergarden.com/images/services/individual.jpg"
    }
]
```

### 3. Галерия
**Endpoint:** `/gallery`
**Метод:** `GET`
**Описание:** Връща всички снимки от галерията на детската градина.

**Отговор:**
```json
[
    {
        "id": 1,
        "title": "Снимка на ученици",
        "description": "Снимка на ученици в клас.",
        "image_url": "https://kindergarden.com/images/gallery/children.jpg"
    },
    {
        "id": 2,
        "title": "Снимка на градина",
        "description": "Възможно най-съвремената снимка от детската градина.",
        "image_url": "https://kindergarden.com/images/gallery/school.jpg"
    }
]
```

### 4. Блог
**Endpoint:** `/blog`
**Метод:** `GET`
**Описание:** Връща всички публикувани статии от блога.

**Отговор:**
```json
[
    {
        "id": 1,
        "title": "Новина за седмицата",
        "content": "Съдържание на новината.",
        "author_name": "Джоан Иванова",
        "publish_date": "2023-04-15T10:00:00Z",
        "is_published": true
    },
    {
        "id": 2,
        "title": "Обновление на програмата",
        "content": "Описание на обновлението.",
        "author_name": "Анна Петрова",
        "publish_date": "2023-04-16T15:30:00Z",
        "is_published": true
    }
]
```

### 5. Коментари в блога
**Endpoint:** `/blog/{post_id}/comments`
**Метод:** `GET`
**Описание:** Връща всички коментари за дадена статия от блога.

**Параметри:**
- `{post_id}` (int): Идентификатор на статията.

**Отговор:**
```json
[
    {
        "id": 1,
        "post_id": 1,
        "user_name": "Иван Стоев",
        "comment_text": "Огромна работа!",
        "comment_date": "2023-04-15T11:00:00Z"
    },
    {
        "id": 2,
        "post_id": 1,
        "user_name": "Джеси Иванова",
        "comment_text": "Благодаря!",
        "comment_date": "2023-04-15T12:00:00Z"
    }
]
```

### 6. Запитки за записване на дете
**Endpoint:** `/enrollment`
**Метод:** `POST`
**Описание:** Създава нов запит за записване на дете.

**Телесно съдържание:**
```json
{
    "name": "Иван Иванов",
    "email": "ivan.ivanov@example.com",
    "phone": "+359 88 123 4567",
    "message": "Благодаря за услугата!"
}
```

**Отговор:**
```json
{
    "id": 1,
    "name": "Иван Иванов",
    "email": "ivan.ivanov@example.com",
    "phone": "+359 88 123 4567",
    "message": "Благодаря за услугата!",
    "query_date": "2023-04-15T10:00:00Z",
    "is_processed": false
}
```

### 7. Контакти
**Endpoint:** `/contact`
**Метод:** `POST`
**Описание:** Създава нов запис в контактите.

**Телесно съдържание:**
```json
{
    "name": "Иван Иванов",
    "email": "ivan.ivanov@example.com",
    "message": "Вашата градина е замечна!"
}
```

**Отговор:**
```json
{
    "id": 1,
    "name": "Иван Иванов",
    "email": "ivan.ivanov@example.com",
    "message": "Вашата градина е замечна!",
    "contact_date": "2023-04-15T10:00:00Z"
}
```

## Ошибки
API ще връща HTTP статус коди и JSON обекти за грешки.

**Пример на грешка:**
```json
{
    "error": "Invalid request",
    "message": "The provided data is not valid."
}
```

## Аутентификация
API не изисква аутентикация.
