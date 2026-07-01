```markdown
# Преизползваеми UI компоненти

В проекта "What to do in a kindergarden" се използват следните преизползваеми UI компоненти:

## Бутони
- **Стили**: Освенетлен, Деактивиран, Избрани
  - Пример: `.btn-primary`, `.btn-secondary`
- **Размери**: Малък (`.btn-sm`), Среден (`.btn-md`), Голям (`.btn-lg`)
  - Пример: `<button class="btn btn-primary btn-lg">Бутон</button>`
- **Типове**: Квадратни, Ръбосъседни, Ръбосъседни с иконки
  - Пример: Квадратен бутон без икона

## Форми
- **Елементи**: Полета за текст (`.form-control`), Чек бокси (`.form-check-input`), Селекти (`.form-select`), Дати (`.form-control-range`)
  - Пример: `<input type="text" class="form-control" placeholder="Въведете име">`
- **Стили**: Освенетлено, Деактивирано
  - Пример: `.form-control:focus { outline: none; box-shadow: 0 0 5px #3498db; }`

## Картинки
- **Размери**: Малка (`.img-thumbnail`), Средна, Голяма
  - Пример: `<img src="image.jpg" class="img-fluid" alt="Детски сад">`
- **Адаптивни размери**
  - Пример: `.img-fluid { width: 100%; height: auto; }`

## Отстояния
- **Малки отстъпки**: `m-8`, `p-8`
- **Средни отстъпки**: `m-16`, `p-16`
- **Големи отстъпки**: `m-24`, `p-24`
  - Пример: `<div class="m-16">Отстъпка</div>`

## Календар
- **Календар събития**
  - Пример: `<div id="calendar"></div>`
  - Инициализация: `$('#calendar').datepicker();`

## Галерия
- **Галерия с фотографии**
  - Пример: `<div class="gallery">...</div>`
  - Инициализация: `.gallery { display: flex; flex-wrap: wrap; }`

## Модално прозорце
- **Форма за заявки**
  - Пример: `<button type="button" class="btn btn-primary" data-bs-toggle="modal" data-bs-target="#requestModal">Заявка</button>`
  - Структура: 
    ```html
    <div class="modal fade" id="requestModal" tabindex="-1" aria-labelledby="requestModalLabel" aria-hidden="true">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title" id="requestModalLabel">Форма за заявка</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Затвори"></button>
          </div>
          <div class="modal-body">
            <!-- Форма с полета и бутон -->
          </div>
        </div>
      </div>
    </div>
    ```

## Стойности
- **Съдържание**
  - Пример: `<p>Общ преглед на детският сад...</p>`
- **Правила и регламенти**
  - Пример: `<ul><li>Правило 1</li><li>Правило 2</li></ul>`

## Статус
- **Индикатори за статус (например, активен/неактивен)**
  - Пример: `<span class="badge badge-success">Активен</span>`

## Иконки
- **Удобни иконки от библиотеката Font Awesome**
  - Пример: `<i class="fas fa-info-circle"></i>`

### Адаптивност
- **Медиа селектори за адаптивен дизайн**
  - Пример:
    ```css
    @media (max-width: 768px) {
      .navbar-brand { font-size: 1.5rem; }
    }
    ```

### JavaScript и библиотеки
- **Bootstrap**
  - Пример: `<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">`
- **jQuery**
  - Пример: `<script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>`

### Интеграция и документация
- **Документация на Bootstrap**
  - Ссылка: [Bootstrap Documentation](https://getbootstrap.com/docs/5.1/components/)
- **Документация на jQuery**
  - Ссылка: [jQuery Documentation](https://api.jquery.com/)

Тези компоненти и стилове са консистентни в проекта и осигуряват еднообразен дизайн за потребителите. Те могат да бъдат адаптирани според конкретните нужди на клиента и дизайнерските предпочитания.
```
