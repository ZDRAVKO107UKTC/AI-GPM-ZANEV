# CSS Архитектура

CSS архитектурата на проекта е организирана за да поддържа консистентност и масово използване на стилове. Следващата структура показва основните файлове и директории:

```
/project-root
  /assets
    /css
      styles.css
      components/
        buttons.css
        forms.css
        cards.css
        spacing.css
      variables.css
```

### Основни Файлове

- **styles.css**: Основен файл за стилизиране на уебсайта. Включва всички основни стилове и импортира поддиректориите.

  ```css
  @import 'components/buttons.css';
  @import 'components/forms.css';
  @import 'components/cards.css';
  @import 'components/spacing.css';
  @import 'variables.css';
  ```

- **buttons.css**: Стили за бутоните.

  ```css
  .button {
    padding: 16px;
    border-radius: 8px;
    font-size: 16px;
    cursor: pointer;
  }

  .primary-button {
    background-color: #007bff;
    color: white;
  }

  .secondary-button {
    background-color: #f8f9fa;
    color: #343a40;
  }
  ```

- **forms.css**: Стили за формите.

  ```css
  input, select, textarea {
    padding: 8px;
    border-radius: 4px;
    font-size: 16px;
  }
  ```

- **cards.css**: Стили за карти.

  ```css
  .card {
    padding: 16px;
    border: 1px solid #f8f9fa;
    border-radius: 8px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  }
  ```

- **spacing.css**: Стили за отстояния.

  ```css
  .small-spacing {
    margin: 8px;
  }

  .medium-spacing {
    margin: 16px;
  }

  .large-spacing {
    margin: 32px;
  }
  ```

- **variables.css**: Променливи за стилове.

  ```css
  :root {
    --primary-color: #007bff;
    --light-gray: #f8f9fa;
    --cyan: #17a2b8;
    --white: #ffffff;
  }
  ```

### Променливи

Променливите в CSS позволяват консистентност и легкост при промяна на стиловете. Те са дефинирани в `variables.css` и могат да бъдат използвани по всяко място в проекта.

```css
:root {
  --primary-color: #007bff;
  --light-gray: #f8f9fa;
  --cyan: #17a2b8;
  --white: #ffffff;
}
```

### Layout Подход

Layout подходът на проекта е адаптивен и базиран на Bootstrap. Следващата структура показва основните класове и компоненти:

- **Container**: Основен контейнер за цялостния дизайн.

  ```html
  <div class="container">
    <!-- Съдържание -->
  </div>
  ```

- **Row и Column**: Редове и колони за организиране на елементите.

  ```html
  <div class="row">
    <div class="col-md-6 col-lg-4">
      <!-- Съдържание -->
    </div>
  </div>
  ```

- **Media Queries**: Адаптивни медиа запитки за различни разрешения.

  ```css
  @media (max-width: 768px) {
    .card {
      padding: 12px;
    }
  }

  @media (min-width: 992px) {
    .card {
      padding: 16px;
    }
  }
  ```

### Пример за Стилизиране на Елемент

Пример за стилизиране на елемент с помощта на променливите и адаптивната структура:

```html
<div class="container">
  <div class="row">
    <div class="col-md-6 col-lg-4">
      <div class="card primary-card">
        <h2>Продукт</h2>
        <p>Описание на продукта.</p>
      </div>
    </div>
  </div>
</div>
```

```css
.primary-card {
  background-color: var(--primary-color);
  color: white;
}

@media (max-width: 768px) {
  .primary-card {
    padding: 12px;
  }
}
```

Тази структура и подход позволяват ефективно управление на стиловете в проекта, осигурявайки консистентност и легкост при промяна на дизайна.
