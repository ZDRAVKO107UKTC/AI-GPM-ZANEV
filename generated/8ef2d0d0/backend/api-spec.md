```markdown
# API Документация за Уебсайт за Продажба на Коли

## Endpoints

1. **Регистрация**
   - **URL**: `/api/register`
   - **Метод**: `POST`
   - **Параметри**:
     - `username`: string (required)
     - `email`: string (required)
     - `password`: string (required)
     - `profile_image`: file (optional)
   - **Отговор**:
     - Успешно: 
       ```json
       {
         "status": "success",
         "message": "Регистрацията е успешна."
       }
       ```
     - Освен така:
       ```json
       {
         "status": "error",
         "message": "Грешка при регистрацията."
       }
       ```

2. **Логин**
   - **URL**: `/api/login`
   - **Метод**: `POST`
   - **Параметри**:
     - `username`: string (required)
     - `password`: string (required)
   - **Отговор**:
     - Успешно: 
       ```json
       {
         "status": "success",
         "message": "Успех.",
         "token": "JWT токен"
       }
       ```
     - Освен така:
       ```json
       {
         "status": "error",
         "message": "Невалидни данни."
       }
       ```

3. **Добавяне на Продукт**
   - **URL**: `/api/add_product`
   - **Метод**: `POST`
   - **Параметри**:
     - `token`: string (required)
     - `name`: string (required)
     - `description`: string (optional)
     - `price`: decimal (required)
     - `image`: file (optional)
   - **Отговор**:
     - Успешно: 
       ```json
       {
         "status": "success",
         "message": "Продуктът е добавен успешно."
       }
       ```
     - Освен така:
       ```json
       {
         "status": "error",
         "message": "Грешка при добавянето на продукта."
       }
       ```

4. **Изтриване на Продукт**
   - **URL**: `/api/delete_product`
   - **Метод**: `POST`
   - **Параметри**:
     - `token`: string (required)
     - `product_id`: int (required)
   - **Отговор**:
     - Успешно: 
       ```json
       {
         "status": "success",
         "message": "Продуктът е изтрит успешно."
       }
       ```
     - Освен така:
       ```json
       {
         "status": "error",
         "message": "Грешка при изтриването на продукта."
       }
       ```

5. **Списък с Продукти**
   - **URL**: `/api/products`
   - **Метод**: `GET`
   - **Параметри**:
     - `token`: string (optional)
   - **Отговор**:
     - Успешно: 
       ```json
       {
         "status": "success",
         "data": [
           {
             "id": 1,
             "user_id": 1,
             "name": "Машина A",
             "description": "Описание на машина A.",
             "price": 50000.00,
             "image": "path/to/image.jpg"
           },
           ...
         ]
       }
       ```
     - Освен така:
       ```json
       {
         "status": "error",
         "message": "Грешка при извличане на продуктите."
       }
       ```

6. **Профилна Страница**
   - **URL**: `/api/profile`
   - **Метод**: `GET`
   - **Параметри**:
     - `token`: string (required)
   - **Отговор**:
     - Успешно: 
       ```json
       {
         "status": "success",
         "data": {
           "id": 1,
           "username": "user1",
           "email": "user1@example.com",
           "profile_image": "path/to/profile.jpg"
         }
       }
       ```
     - Освен така:
       ```json
       {
         "status": "error",
         "message": "Грешка при извличане на профила."
       }
       ```

## Безопасност

- Всички API ендпоинти се защитяват с токен за аутентикация.
- Паролите са хешувани при регистрацията.
- Защита от SQL инъекции и XSS атаки е реализирана.

## Пример на Използване

### Регистрация
```bash
curl -X POST http://example.com/api/register \
-F "username=user1" \
-F "email=user1@example.com" \
-F "password=pass123" \
-F "profile_image=@/path/to/image.jpg"
```

### Логин
```bash
curl -X POST http://example.com/api/login \
-F "username=user1" \
-F "password=pass123"
```

### Добавяне на Продукт
```bash
curl -X POST http://example.com/api/add_product \
-H "Authorization: Bearer JWT токен" \
-F "name=Машина A" \
-F "description=Описание на машина A." \
-F "price=50000.00" \
-F "image=@/path/to/image.jpg"
```

### Изтриване на Продукт
```bash
curl -X POST http://example.com/api/delete_product \
-H "Authorization: Bearer JWT токен" \
-F "product_id=1"
```

### Списък с Продукти
```bash
curl -X GET http://example.com/api/products \
-H "Authorization: Bearer JWT токен"
```

### Профилна Страница
```bash
curl -X GET http://example.com/api/profile \
-H "Authorization: Bearer JWT токен"
```
```
