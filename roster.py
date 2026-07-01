# -*- coding: utf-8 -*-
"""Щатът на компанията — 40 агента.

Всеки агент е запис с:
  name, dept, role, task     -> кой е и какво прави
  produces: "files" | "doc"  -> връща файлове (в строг формат) или Markdown документ
  out                        -> път на документа (за produces="doc")
  needs                      -> кои контексти му трябват:
        "spec","design_brief","data_model","codebase","inventory"  (агрегати)
        "out:<id>"  -> суровият изход на конкретен предходен агент
  temp                       -> температура (по желание)

PHASES задава реда и паралелността. Агентите в една фаза работят
едновременно (до MAX_PARALLEL). Зависимости винаги сочат към ПРЕДХОДНА фаза
(или към предходен агент в същата последователна фаза).
"""

DEPT_EMOJI = {
    "Ръководство": "\U0001F9ED",      # 🧭
    "Продукт": "\U0001F4CB",          # 📋
    "Дизайн": "\U0001F3A8",           # 🎨
    "Frontend": "\U0001F5A5",         # 🖥
    "Backend": "\u2699\uFE0F",        # ⚙️
    "База данни": "\U0001F5C4",        # 🗄
    "QA": "\U0001F50D",               # 🔍
    "Сигурност": "\U0001F6E1",        # 🛡
    "DevOps": "\U0001F680",           # 🚀
    "Локализация": "\U0001F310",      # 🌐
    "Производителност": "⚡",      # ⚡
    "Маркетинг": "\U0001F4C8",        # 📈
    "Анализ на данни": "\U0001F4CA",  # 📊
    "Право": "⚖️",          # ⚖️
    "Документация": "\U0001F4DD",     # 📝
    "Релийз": "\U0001F4E6",           # 📦
}

# Ред на отделите за визуализацията.
DEPT_ORDER = [
    "Ръководство", "Продукт", "Дизайн", "База данни", "Frontend",
    "Backend", "QA", "Сигурност", "DevOps",
    "Локализация", "Производителност", "Маркетинг", "Анализ на данни", "Право",
    "Документация", "Релийз",
]

# ---------------------------------------------------------------------------
# „Wild" пресет — най-добрият локален модел за всеки отдел
# ---------------------------------------------------------------------------
# За всеки отдел държим СПИСЪК от модели по предпочитание (най-силен → по-лек).
# Резолюцията избира първия, който е РЕАЛНО инсталиран в Ollama; ако нищо от
# списъка не е налично — пада към config.MODEL. Така setup-ът е „див", когато
# имаш големите модели, и безопасен, когато нямаш. Виж pull-models.ps1.
_CODER = ["qwen2.5-coder:32b", "deepseek-coder-v2:16b", "codestral:22b",
          "qwen2.5-coder:14b", "qwen2.5-coder:7b", "qwen2.5-coder"]
_BACKEND = ["deepseek-coder-v2:16b", "qwen2.5-coder:32b", "codestral:22b",
            "qwen2.5-coder:14b", "qwen2.5-coder"]
_REASON = ["deepseek-r1:32b", "qwq:32b", "deepseek-r1:14b", "phi4:14b",
           "deepseek-r1:8b", "qwen2.5:14b"]
_WRITER = ["llama3.3:70b", "qwen2.5:32b", "gemma2:27b", "qwen2.5:14b", "llama3.1:8b"]
_MULTI = ["qwen2.5:32b", "aya-expanse:32b", "qwen2.5:14b", "gemma2:27b", "qwen2.5:7b"]
_DESIGN = ["gemma2:27b", "qwen2.5:32b", "mistral-small:24b", "qwen2.5:14b", "llama3.1:8b"]

SUGGESTED_DEPT_MODELS = {
    "Ръководство":       _REASON,   # 🧭 визия/архитектура → разсъждаващ модел
    "Продукт":           _WRITER,   # 📋 анализ/изисквания
    "Дизайн":            _DESIGN,   # 🎨 креативност
    "База данни":        _CODER,    # 🗄 SQL/схеми
    "Frontend":          _CODER,    # 🖥 HTML/CSS/JS
    "Backend":           _BACKEND,  # ⚙️ Flask/Python
    "QA":                _CODER,    # 🔍 pytest
    "Сигурност":         _REASON,   # 🛡 заплахи → разсъждение
    "DevOps":            _CODER,    # 🚀 Docker/CI
    "Локализация":       _MULTI,    # 🌐 многоезичен (вкл. БГ)
    "Производителност":  _REASON,   # ⚡ профилиране → разсъждение
    "Маркетинг":         _WRITER,   # 📈 копирайтинг
    "Анализ на данни":   _CODER,    # 📊 SQL анализи
    "Право":             _WRITER,   # ⚖️ внимателен дълъг текст
    "Документация":      _MULTI,    # 📝 академичен БГ текст
    "Релийз":            _CODER,    # 📦 README/сглобяване
}

# Препоръчителен ансамбъл за кодовите лийдове (3 различни кодови модела + съдия).
SUGGESTED_ENSEMBLE = ["qwen2.5-coder:32b", "deepseek-coder-v2:16b", "codestral:22b"]
SUGGESTED_JUDGE = ["deepseek-r1:32b", "qwen2.5-coder:32b", "qwq:32b", "qwen2.5:14b"]


def pick_installed(candidates, available):
    """Връща първия инсталиран модел от списъка с предпочитания.

    Първо търси точно съвпадение на тага; ако го няма — съвпадение по
    „семейство" (същата основа преди ':'), за да ползваме каквато версия
    е налична. Връща None, ако нищо не пасва.
    """
    if not candidates or not available:
        return None
    avail = list(available)
    for c in candidates:                       # 1) точен таг
        if c in available:
            return c
    for c in candidates:                       # 2) същото семейство, друг размер
        base = c.split(":")[0]
        for m in avail:
            if m.split(":")[0] == base:
                return m
    return None

FILE_FORMAT = (
    "\n\nВАЖНО — формат на изхода: връщай САМО файлове, всеки в този ТОЧЕН вид:\n"
    "###FILE: път/име.ext###\n<пълно съдържание, без markdown ограждения>\n###END###\n"
    "Кодът трябва да е реален и пълен, без TODO. Коментарите са на български."
)

AGENTS = {
    # ---------------- Фаза 1: Ръководство (последователно) ----------------
    "cto": dict(name="Калоян", dept="Ръководство", role="CTO / Технически директор",
        task="Дефинирай технологичната визия и ключовите технически решения за проекта. Кратко и категорично.",
        produces="doc", out="planning/01-vision.md", needs=[]),
    "pm": dict(name="Невена", dept="Ръководство", role="Проджект мениджър",
        task="Изготви плана по фази и обхвата (scope). Разпредели отговорностите по екипи.",
        produces="doc", out="planning/02-plan.md", needs=["out:cto"]),
    "architect": dict(name="Бойко", dept="Ръководство", role="Главен архитект",
        task="Опиши цялостната архитектура: компоненти, слоеве, технологичен стек и как частите си говорят.",
        produces="doc", out="planning/03-architecture.md", needs=["out:cto", "out:pm"]),

    # ---------------- Фаза 2: Продукт + Дизайн (паралелно) ----------------
    "product_manager": dict(name="Десислава", dept="Продукт", role="Продуктов мениджър",
        task="Напиши продуктовите изисквания: ключови функционалности, приоритети и критерии за готовност.",
        produces="doc", out="planning/04-product.md", needs=["spec"]),
    "business_analyst": dict(name="Тодор", dept="Продукт", role="Бизнес анализатор",
        task="Анализирай проблемната област на темата: контекст, заинтересовани страни, ограничения.",
        produces="doc", out="planning/05-analysis.md", needs=["spec"]),
    "user_research": dict(name="Антоанета", dept="Продукт", role="Потребителски проучвания",
        task="Опиши целевите потребители: персони и потребителски истории (user stories).",
        produces="doc", out="planning/06-personas.md", needs=["spec"]),

    "ux_lead": dict(name="Виктор", dept="Дизайн", role="UX лийд",
        task="Опиши потребителските потоци и информационната архитектура: екрани, навигация, основни сценарии.",
        produces="doc", out="design/ux-flows.md", needs=["spec"]),
    "ui_designer": dict(name="Радина", dept="Дизайн", role="UI дизайнер",
        task="Дефинирай визуалния език: цветова палитра (конкретни hex), типография и тон.",
        produces="doc", out="design/ui-style.md", needs=["spec"]),
    "design_system": dict(name="Мартин", dept="Дизайн", role="Дизайн систем инженер",
        task="Опиши компонентите и дизайн-токените (бутони, форми, карти, отстояния) за консистентен UI.",
        produces="doc", out="design/design-system.md", needs=["spec"]),
    "a11y": dict(name="Йоана", dept="Дизайн", role="Достъпност (a11y) специалист",
        task="Дай конкретни правила за достъпност: контраст, клавиатура, ARIA, четимост.",
        produces="doc", out="design/accessibility.md", needs=["spec"]),

    # ---------------- Фаза 3: База данни (паралелно) ----------------
    "db_architect": dict(name="Стоян", dept="База данни", role="Database архитект",
        task="Проектирай модела на данните и създай schema.sql с таблиците, връзките и индексите.",
        produces="files", needs=["spec"], temp=0.3, refine=True),
    "schema_dev": dict(name="Габриела", dept="База данни", role="Schema/миграции",
        task="Създай migrations.sql със стъпки за създаване на схемата за този тип приложение.",
        produces="files", needs=["spec"], temp=0.3),
    "query_dev": dict(name="Илиян", dept="База данни", role="Заявки и данни",
        task="Създай seed.sql с примерни данни и queries.sql с типичните заявки.",
        produces="files", needs=["spec"], temp=0.3),

    # ---------------- Фаза 4: Разработка (паралелно) ----------------
    "frontend_lead": dict(name="Александър", dept="Frontend", role="Frontend лийд",
        task="Изгради реалния фронтенд: семантичен index.html, modern responsive style.css и script.js. Пълен работещ код.",
        produces="files", needs=["spec", "design_brief"], temp=0.35, refine=True, ensemble=True),
    "html_dev": dict(name="Кристина", dept="Frontend", role="HTML / структура",
        task="Опиши семантичната HTML структура и markup конвенциите за всички страници.",
        produces="doc", out="frontend/structure.md", needs=["spec", "design_brief"]),
    "css_dev": dict(name="Димитър", dept="Frontend", role="CSS / стилизиране",
        task="Напиши ръководство за стила: CSS архитектура, променливи, layout подход.",
        produces="doc", out="frontend/style-guide.md", needs=["spec", "design_brief"]),
    "js_dev": dict(name="Елена", dept="Frontend", role="JavaScript / логика",
        task="Опиши интерактивните поведения и логиката във фронтенда (събития, валидация на формите).",
        produces="doc", out="frontend/interactivity.md", needs=["spec", "design_brief"]),
    "component_dev": dict(name="Огнян", dept="Frontend", role="Компоненти",
        task="Опиши преизползваемите UI компоненти и как се сглобяват страниците от тях.",
        produces="doc", out="frontend/components.md", needs=["spec", "design_brief"]),
    "responsive_dev": dict(name="Симона", dept="Frontend", role="Responsive / мобилно",
        task="Опиши responsive стратегията: breakpoints, мобилно поведение, тестове на устройства.",
        produces="doc", out="frontend/responsive.md", needs=["spec", "design_brief"]),

    "backend_lead": dict(name="Венелин", dept="Backend", role="Backend лийд",
        task="Изгради Flask бекенда: app.py с маршрутите и requirements.txt. Тръгва с 'python app.py'. Пълен код.",
        produces="files", needs=["spec", "data_model"], temp=0.35, refine=True, ensemble=True),
    "api_dev": dict(name="Лора", dept="Backend", role="API разработчик",
        task="Специфицирай API: endpoints, методи, параметри и отговори.",
        produces="doc", out="backend/api-spec.md", needs=["spec", "data_model"]),
    "logic_dev": dict(name="Никола", dept="Backend", role="Бизнес логика",
        task="Опиши бизнес логиката и правилата на приложението.",
        produces="doc", out="backend/business-logic.md", needs=["spec", "data_model"]),
    "auth_dev": dict(name="Михаела", dept="Backend", role="Автентикация",
        task="Проектирай автентикацията и контрола на достъпа (вход, сесии, роли).",
        produces="doc", out="backend/auth.md", needs=["spec", "data_model"]),
    "integration_dev": dict(name="Борис", dept="Backend", role="Интеграции",
        task="Опиши интеграциите с външни услуги/данни и как се конфигурират.",
        produces="doc", out="backend/integrations.md", needs=["spec", "data_model"]),
    "validation_dev": dict(name="Велизара", dept="Backend", role="Валидация на данни",
        task="Опиши валидацията и обработката на входните данни и грешките.",
        produces="doc", out="backend/validation.md", needs=["spec", "data_model"]),

    # ---------------- Фаза 5: QA + Сигурност + DevOps (паралелно) ----------------
    "qa_lead": dict(name="Емил", dept="QA", role="QA лийд",
        task="Дефинирай тест стратегията: какво, как и с какви критерии се тества.",
        produces="doc", out="qa/test-strategy.md", needs=["spec", "codebase"]),
    "functional_tester": dict(name="Ралица", dept="QA", role="Функционален тестер",
        task="Напиши функционални тест случаи (стъпки и очакван резултат) за основните сценарии.",
        produces="doc", out="qa/functional-tests.md", needs=["spec", "codebase"]),
    "unit_test_dev": dict(name="Пламен", dept="QA", role="Unit тестове",
        task="Напиши unit тестове на Python (pytest) за бекенда в tests/test_app.py.",
        produces="files", needs=["spec", "codebase"], temp=0.3),
    "security_tester": dict(name="Цветелина", dept="QA", role="Тестове на сигурността",
        task="Опиши тестовете за сигурност: какви рискове проверяваме и как.",
        produces="doc", out="qa/security-tests.md", needs=["spec", "codebase"]),

    "security_lead": dict(name="Здравко", dept="Сигурност", role="Сигурност лийд",
        task="Направи threat model: основни заплахи, рискове и мерки за проекта.",
        produces="doc", out="security/threat-model.md", needs=["spec", "codebase"]),
    "security_reviewer": dict(name="Аделина", dept="Сигурност", role="Code reviewer (сигурност)",
        task="Направи code review по сигурност: чести уязвимости и конкретни препоръки.",
        produces="doc", out="security/code-review.md", needs=["spec", "codebase"]),

    "devops_lead": dict(name="Иван", dept="DevOps", role="DevOps лийд",
        task="Опиши деплой стратегията и средата за изпълнение на проекта.",
        produces="doc", out="devops/deployment.md", needs=["spec", "codebase"]),
    "docker_dev": dict(name="Магдалена", dept="DevOps", role="Контейнеризация",
        task="Създай Dockerfile и docker-compose.yml за пускане на приложението в контейнери. Използвай само относителни COPY пътища спрямо build context и, ако е нужен Apache config, добави и самия apache-config.conf файл в проекта.",
        produces="files", needs=["spec", "codebase"], temp=0.3),
    "ci_dev": dict(name="Радослав", dept="DevOps", role="CI / автоматизация",
        task="Създай GitHub Actions workflow за CI в .github/workflows/ci.yml.",
        produces="files", needs=["spec", "codebase"], temp=0.3),

    # ---------------- Фаза 6: Документация на дипломната (паралелно) ----------------
    "docs_lead": dict(name="Силвия", dept="Документация", role="Документация лийд",
        task="Напиши съдържанието (структурата) на дипломната работа и Увода.",
        produces="doc", out="docs/00-uvod.md", needs=["spec", "inventory"]),
    "academic_writer": dict(name="Георги", dept="Документация", role="Академичен писател",
        task="Напиши теоретичната част: анализ на проблема, преглед на подходи и обосновка на избора. Академичен стил.",
        produces="doc", out="docs/10-teoria.md", needs=["spec", "codebase"]),
    "tech_writer": dict(name="Петя", dept="Документация", role="Технически писател",
        task="Напиши техническата част: архитектура, използвани технологии, описание на функционалностите и структура на проекта.",
        produces="doc", out="docs/20-tehnicheska.md", needs=["spec", "codebase", "inventory"]),
    "guide_writer": dict(name="Васил", dept="Документация", role="Писател ръководства",
        task="Напиши ръководствата: инсталация, стартиране, употреба и тестване.",
        produces="doc", out="docs/30-rakovodstvo.md", needs=["spec", "inventory"]),

    # ---------------- Фаза 7: Интеграция и релийз (последователно) ----------------
    "integration_engineer": dict(name="Теодор", dept="Релийз", role="Интеграционен инженер",
        task="Прегледай произведените файлове, провери съгласуваността между фронтенд, бекенд и база и опиши как се сглобява крайният продукт.",
        produces="doc", out="INTEGRATION.md", needs=["spec", "inventory", "codebase"]),
    "release_manager": dict(name="Жаклин", dept="Релийз", role="Релийз мениджър",
        task="Напиши финалния README.md: какво е проектът, структура на файловете, как се стартира и кратко резюме на свършеното.",
        produces="files", needs=["spec", "inventory"], temp=0.3),

    # ============================================================
    # Разширение: нови отдели (растеж, локализация, съответствие)
    # Работят след Разработка, защото им трябва codebase/inventory.
    # ============================================================

    # ---------------- Локализация (i18n) ----------------
    "i18n_lead": dict(name="Калина", dept="Локализация", role="Локализация лийд",
        task="Извлечи всички видими текстове от приложението и създай реални преводни файлове "
             "locales/bg.json и locales/en.json (плоски ключ→стойност JSON обекти). Покрий заглавия, "
             "бутони, форми, съобщения за грешки.",
        produces="files", needs=["spec", "codebase"], temp=0.3, refine=True),
    "translator": dict(name="Найден", dept="Локализация", role="Преводач / редактор",
        task="Напиши ръководство за локализация: как се добавя нов език, конвенции за ключове, "
             "форматиране на дати/числа/валути за български и английски.",
        produces="doc", out="i18n/localization-guide.md", needs=["spec"]),

    # ---------------- Производителност (Performance) ----------------
    "perf_lead": dict(name="Захари", dept="Производителност", role="Performance лийд",
        task="Анализирай производителността: критичен път на зареждане, тесни места, конкретни "
             "оптимизации (lazy loading, кеширане, минификация, индекси в базата).",
        produces="doc", out="performance/strategy.md", needs=["spec", "codebase"]),
    "perf_budget": dict(name="Лъчезар", dept="Производителност", role="Performance инженер",
        task="Създай реален performance budget като performance/budget.json (метрики като "
             "max bundle size, LCP, TTI, брой заявки с конкретни числови прагове).",
        produces="files", needs=["spec", "codebase"], temp=0.3),

    # ---------------- Маркетинг / SEO ----------------
    "seo_lead": dict(name="Деян", dept="Маркетинг", role="SEO лийд",
        task="Създай реалните SEO файлове: robots.txt и sitemap.xml за сайта, плюс препоръчителни "
             "<meta> тагове (title, description, Open Graph) в SEO бележка.",
        produces="files", needs=["spec", "inventory"], temp=0.3),
    "content_strategist": dict(name="Светла", dept="Маркетинг", role="Контент стратег",
        task="Напиши маркетингова стратегия и текст за заглавната страница (value proposition, "
             "ключови съобщения, призиви за действие).",
        produces="doc", out="marketing/content-strategy.md", needs=["spec"]),

    # ---------------- Анализ на данни (Analytics) ----------------
    "data_analyst": dict(name="Мирослава", dept="Анализ на данни", role="Анализатор на данни",
        task="Дефинирай ключовите метрики и KPI на продукта: какво се измерва, как, и какви "
             "решения подкрепя всяка метрика.",
        produces="doc", out="analytics/metrics.md", needs=["spec"]),
    "reporting_dev": dict(name="Велин", dept="Анализ на данни", role="Reporting разработчик",
        task="Създай reports/analytics-queries.sql с реални SQL заявки за анализ върху модела на "
             "данните (активни потребители, най-търсено съдържание, обобщения по период).",
        produces="files", needs=["spec", "data_model"], temp=0.3),

    # ---------------- Право / Съответствие (Legal) ----------------
    "legal_lead": dict(name="Радка", dept="Право", role="Юрист / съответствие",
        task="Създай реалните правни документи за сайта: PRIVACY.md (политика за поверителност) и "
             "TERMS.md (условия за ползване), съобразени с GDPR и с темата на проекта.",
        produces="files", needs=["spec"], temp=0.3),
    "compliance_officer": dict(name="Огнян Г.", dept="Право", role="GDPR съответствие",
        task="Опиши GDPR съответствието: какви лични данни се обработват, основания, права на "
             "субектите, мерки за защита и срокове на съхранение.",
        produces="doc", out="legal/gdpr-compliance.md", needs=["spec", "data_model"]),
}

# (име_на_фаза, max_workers_за_фазата, [agent_ids])  — max_workers=1 => последователно
PHASES = [
    ("Ръководство", 1, ["cto", "pm", "architect"]),
    ("Анализ и дизайн", None, ["product_manager", "business_analyst", "user_research",
                                "ux_lead", "ui_designer", "design_system", "a11y"]),
    ("Модел на данните", None, ["db_architect", "schema_dev", "query_dev"]),
    ("Разработка", None, ["frontend_lead", "html_dev", "css_dev", "js_dev",
                           "component_dev", "responsive_dev",
                           "backend_lead", "api_dev", "logic_dev", "auth_dev",
                           "integration_dev", "validation_dev"]),
    ("Качество, сигурност, инфраструктура", None,
        ["qa_lead", "functional_tester", "unit_test_dev", "security_tester",
         "security_lead", "security_reviewer",
         "devops_lead", "docker_dev", "ci_dev"]),
    ("Растеж, локализация и съответствие", None,
        ["i18n_lead", "translator", "perf_lead", "perf_budget",
         "seo_lead", "content_strategist",
         "data_analyst", "reporting_dev", "legal_lead", "compliance_officer"]),
    ("Документация", None, ["docs_lead", "academic_writer", "tech_writer", "guide_writer"]),
    ("Интеграция и релийз", 1, ["integration_engineer", "release_manager"]),
]

TOTAL_AGENTS = len(AGENTS)
TOTAL_DEPTS = len({a["dept"] for a in AGENTS.values()})


# ---------------------------------------------------------------------------
# Избор на модел за агент
# ---------------------------------------------------------------------------
def resolve_model(agent_id, agent, overrides=None, default_model=None, available=None):
    """Кой LLM да ползва даден агент.

    Приоритет (от най-висок към най-нисък):
      1. overrides["agents"][agent_id]      — изрично от UI/заявката за този агент
      2. overrides["depts"][dept]           — изрично от UI/заявката за отдела
      3. agent["model"]                      — статично закачен модел в roster
      4. overrides["default"] / default_model — избран по подразбиране в UI
      5. config.DEPT_MODELS[dept]            — env OLLAMA_DEPT_MODELS
      6. „Wild" пресет: най-силният ИНСТАЛИРАН модел за отдела (ако AUTO_BEST)
      7. config.MODEL                        — глобалният по подразбиране

    Стъпки 1–5 са изрични желания и се връщат както са. Стъпка 6 е адаптивна —
    избира само модел, който реално е наличен в Ollama (`available`).
    """
    import config
    overrides = overrides or {}
    dept = agent.get("dept", "")
    agent_ov = overrides.get("agents") or {}
    dept_ov = overrides.get("depts") or {}
    for m in (agent_ov.get(agent_id), dept_ov.get(dept), agent.get("model"),
              overrides.get("default") or default_model, config.DEPT_MODELS.get(dept)):
        if m and str(m).strip():
            return str(m).strip()
    if config.AUTO_BEST:
        pick = pick_installed(SUGGESTED_DEPT_MODELS.get(dept, []), available)
        if pick:
            return pick
    return config.MODEL
