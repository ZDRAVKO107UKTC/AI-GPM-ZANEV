# API спецификация за уебсайта "What to do in a kindergarden"

## Общо описание

API-то предоставя функционалности за взаимодействие със съдържанието на уебсайта, включително информация за детският сад, дейностите и учебни акации, правила и регламенти, контактна информация и заявки за посещение.

## Endpoints

### 1. Основни информация за детския сад
- **URL**: `/api/kindergarten`
- **Метод**: `GET`
- **Параметри**:
  - `id` (опционално): Идентификатор на детският сад.
- **Отговор**:
  ```json
  {
    "id": 1,
    "name": "Happy Kids Kindergarten",
    "address": "123 Main St, City, Country",
    "phone": "+1234567890",
    "email": "info@happykidskindergarten.com",
    "description": "Welcome to Happy Kids Kindergarten! We provide a safe and fun environment for children."
  }
  ```

### 2. Дейности и учебни акации
- **URL**: `/api/activities`
- **Метод**: `GET`
- **Параметри**:
  - `age_group` (опционално): Група по възраст.
  - `date` (опционално): Дата на дейността.
- **Отговор**:
  ```json
  [
    {
      "id": 1,
      "title": "Art and Craft",
      "age_group": "2-3 years",
      "description": "Creative activities to develop fine motor skills.",
      "date": "2023-04-15",
      "time": "10:00 AM - 11:00 AM",
      "location": "Main Hall"
    },
    {
      "id": 2,
      "title": "Music and Dance",
      "age_group": "4-5 years",
      "description": "Fun music and dance sessions.",
      "date": "2023-04-16",
      "time": "10:00 AM - 11:00 AM",
      "location": "Main Hall"
    }
  ]
  ```

### 3. Правила и регламенти
- **URL**: `/api/rules`
- **Метод**: `GET`
- **Параметри**:
  - `id` (опционално): Идентификатор на правило.
- **Отговор**:
  ```json
  [
    {
      "id": 1,
      "title": "Attendance Policy",
      "content": "Children must attend all classes unless prior permission is given."
    },
    {
      "id": 2,
      "title": "Health and Safety",
      "content": "All children are required to wear school uniforms and bring a water bottle."
    }
  ]
  ```

### 4. Контакти
- **URL**: `/api/contact`
- **Метод**: `GET`
- **Отговор**:
  ```json
  {
    "phone": "+1234567890",
    "email": "info@happykidskindergarten.com",
    "address": "123 Main St, City, Country"
  }
  ```

### 5. Заявки за посещение
- **URL**: `/api/visit_requests`
- **Метод**: `POST`
- **Параметри**:
  - `name` (объективно): Име на заявителя.
  - `email` (объективно): Електронна поща на заявителя.
  - `phone` (опционално): Телефонен номер на заявителя.
  - `message` (опционално): Съобщение от заявителя.
- **Отговор**:
  ```json
  {
    "status": "success",
    "message": "Your visit request has been submitted successfully."
  }
  ```

### 6. Календар на събития
- **URL**: `/api/event_calendar`
- **Метод**: `GET`
- **Параметри**:
  - `date` (опционално): Дата на събитие.
- **Отговор**:
  ```json
  [
    {
      "id": 1,
      "title": "Parent-Teacher Meeting",
      "description": "Annual meeting with parents to discuss child's progress.",
      "date": "2023-05-01",
      "time": "6:00 PM - 8:00 PM",
      "location": "Conference Room"
    },
    {
      "id": 2,
      "title": "Summer Camp Registration",
      "description": "Registration for summer camp.",
      "date": "2023-05-15",
      "time": "10:00 AM - 12:00 PM",
      "location": "Main Hall"
    }
  ]
  ```

### 7. Галерия с фотографии
- **URL**: `/api/gallery`
- **Метод**: `GET`
- **Параметри**:
  - `caption` (опционално): Подпис към снимката.
- **Отговор**:
  ```json
  [
    {
      "id": 1,
      "image_url": "https://example.com/images/kids.jpg",
      "caption": "Children playing in the playground.",
      "uploaded_at": "2023-04-01T10:00:00Z"
    },
    {
      "id": 2,
      "image_url": "https://example.com/images/teacher.jpg",
      "caption": "Teacher interacting with children.",
      "uploaded_at": "2023-04-02T11:00:00Z"
    }
  ]
  ```

## Общо
- Всички API ендпоинти връщат JSON формат.
- Грешки се обработват чрез HTTP статус кодове и JSON обекти с полета `status` и `message`.
- Аутентификацията и авторизациятата не са изисквани за тези API ендпоинти.
