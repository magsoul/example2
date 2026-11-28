[app]

# Название игры под иконкой на телефоне
title = Frog Swamp

# Имя пакета и домен (только латиница, без пробелов)
package.name = frogswamp
package.domain = org.example

# Откуда брать исходники
source.dir = .

# Какие форматы файлов упаковать внутрь APK
source.include_exts = png,jpg,kv,atlas,wav,ogg,mp3

# Версия игры
version = 0.1

# Зависимости Python (pygame или pygame-ce)
requirements = python3,pygame

# Ориентация экрана: landscape (альбомная) или portrait (портретная)
orientation = landscape

# Полноэкранный режим
fullscreen = 1

[buildozer]

# Уровень логов (2 — подробный, удобно видеть ошибки при сборке)
log_level = 2

# Предупреждение о запуске от root в контейнере (нужно для облачной сборки)
warn_on_root = 1
