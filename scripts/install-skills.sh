#!/usr/bin/env bash
#
# install-skills.sh — подключает скиллы из universal-rules-pbn глобально в ~/.claude/skills/
# через симлинки. Запускать ОДИН РАЗ на машине (и после добавления новых скиллов).
#
# Что делает:
#   для каждой папки universal-rules-pbn/skills/<name>/  создаёт симлинк
#   ~/.claude/skills/<name>  ->  <repo>/skills/<name>
#
# Источник истины — git-репозиторий universal-rules-pbn. Симлинк = и версионирование, и
# глобальная доступность во всех проектах. Правка в репо сразу видна везде.
#
# Безопасно и идемпотентно: существующие корректные симлинки пропускаются;
# чужие файлы/папки НЕ перезаписываются без флага --force.

set -euo pipefail

# --- расположение репозитория (скрипт лежит в universal-rules-pbn/scripts/) ---
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
SRC_DIR="$REPO_DIR/skills"
DEST_DIR="$HOME/.claude/skills"

FORCE=0
[[ "${1:-}" == "--force" ]] && FORCE=1

if [[ ! -d "$SRC_DIR" ]]; then
  echo "Нет папки со скиллами: $SRC_DIR" >&2
  exit 1
fi

mkdir -p "$DEST_DIR"

echo "Источник:  $SRC_DIR"
echo "Назначение: $DEST_DIR"
echo

linked=0 skipped=0 conflicts=0

for skill_path in "$SRC_DIR"/*/; do
  [[ -d "$skill_path" ]] || continue
  name="$(basename "$skill_path")"
  target="$(cd "$skill_path" && pwd)"   # абсолютный путь источника
  link="$DEST_DIR/$name"

  if [[ -L "$link" ]]; then
    current="$(readlink "$link")"
    if [[ "$current" == "$target" ]]; then
      echo "= $name — симлинк уже верный, пропуск"
      skipped=$((skipped+1))
      continue
    fi
    if [[ $FORCE -eq 1 ]]; then
      ln -sfn "$target" "$link"
      echo "~ $name — симлинк переуказан на репо"
      linked=$((linked+1))
    else
      echo "! $name — симлинк ведёт в другое место: $current (используй --force)"
      conflicts=$((conflicts+1))
    fi
    continue
  fi

  if [[ -e "$link" ]]; then
    echo "! $name — уже существует РЕАЛЬНЫЙ файл/папка (не симлинк), не трогаю: $link"
    conflicts=$((conflicts+1))
    continue
  fi

  ln -s "$target" "$link"
  echo "+ $name — подключён"
  linked=$((linked+1))
done

echo
echo "Готово: подключено $linked, пропущено $skipped, конфликтов $conflicts."
echo
echo "Дальше:"
echo "  1. Перезапусти Claude Code (Cmd-Shift-P → Claude Code: Restart)."
echo "  2. Набери '/' — убедись, что скиллы (seo-audit и др.) в списке."
echo "  3. В любом проекте: /seo-audit <домен>"
[[ $conflicts -gt 0 ]] && echo && echo "Были конфликты — разберись с ними вручную или перезапусти с --force."
exit 0
