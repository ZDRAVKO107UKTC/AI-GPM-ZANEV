# Изтегля локалните модели за „Wild" режима на Дипломната Софтуерна Компания.
#
#   .\pull-models.ps1 -Tier balanced   # разумно за 16-24GB VRAM (по подразбиране)
#   .\pull-models.ps1 -Tier max         # най-дивото: 70B/32B (24GB+ VRAM)
#   .\pull-models.ps1 -Tier light        # за слаб хардуер / без GPU
#
# AUTO_BEST режимът използва само това, което е инсталирано — пускаш каквото
# издържа машината ти, останалото пада към модела по подразбиране.

param(
  [ValidateSet("light", "balanced", "max")]
  [string]$Tier = "balanced"
)

$sets = @{
  light = @(
    "qwen2.5-coder:7b",      # код (Frontend/Backend/QA/DevOps/DB)
    "qwen2.5:7b",            # многоезичен текст (БГ docs/локализация)
    "deepseek-r1:8b",        # разсъждение (ръководство/сигурност)
    "gemma2:9b"              # дизайн/копирайтинг
  )
  balanced = @(
    "qwen2.5-coder:14b",     # основен кодов модел
    "deepseek-coder-v2:16b", # втори кодов модел (Backend + ансамбъл)
    "qwen2.5:14b",           # многоезичен текст
    "deepseek-r1:14b",       # разсъждение
    "gemma2:27b"             # дизайн
  )
  max = @(
    "qwen2.5-coder:32b",     # топ кодов модел
    "deepseek-coder-v2:16b", # втори кодов модел
    "codestral:22b",         # трети кодов модел (за ансамбъл)
    "deepseek-r1:32b",       # топ разсъждение (ръководство/сигурност/съдия)
    "qwen2.5:32b",           # силен многоезичен (docs/локализация)
    "llama3.3:70b",          # топ писател (право/маркетинг/продукт)
    "gemma2:27b"             # дизайн
  )
}

$models = $sets[$Tier]
Write-Host "Tier '$Tier' -> $($models.Count) модела" -ForegroundColor Cyan
foreach ($m in $models) {
  Write-Host "`n>>> ollama pull $m" -ForegroundColor Yellow
  ollama pull $m
}
Write-Host "`nDone. Start with: python server.py (or use the Wild preset in the table)" -ForegroundColor Green
