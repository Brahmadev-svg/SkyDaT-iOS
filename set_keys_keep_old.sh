#!/bin/bash
echo "=== ДОБАВЛЕНИЕ НОВЫХ ОСНОВНЫХ КЛЮЧЕЙ (СТАРЫЕ ОСТАНУТСЯ В РЕЗЕРВЕ) ==="
read -p "1. Вставь НОВЫЙ ключ GitHub (ghp_... или Enter, если не меняешь): " NEW_GH
read -p "2. Вставь НОВЫЙ ключ Groq (gsk_... или Enter, если не меняешь): " NEW_G1

export NEW_GH NEW_G1

{
python - << 'PYEOF'
import os, re, json

gh = os.environ.get("NEW_GH", "").strip()
g1 = os.environ.get("NEW_G1", "").strip()

def to_tuple_str(key):
    return f'("{key[:4]}", "{key[4:]}")'

files = [
    os.path.expanduser("~/storage/documents/interdat/SkyDaT_APK/main.py"),
    os.path.expanduser("~/storage/documents/interdat/SkyDaT_iOS/ios_src/main.py"),
]

for fpath in files:
    if not os.path.exists(fpath):
        continue
    code = open(fpath, encoding="utf-8").read()

    if gh and len(gh) >= 8:
        m1 = re.search(r'(KEY_1_GITHUB\s*=\s*\([^)]+\))', code)
        if m1 and "KEY_1_GITHUB_OLD" not in code:
            old_line = m1.group(1).replace("KEY_1_GITHUB", "KEY_1_GITHUB_OLD", 1)
            code = code.replace(m1.group(1), f'KEY_1_GITHUB = {to_tuple_str(gh)}\n{old_line}  # Резерв', 1)
        else:
            code = re.sub(r'KEY_1_GITHUB\s*=\s*\([^)]+\)', f'KEY_1_GITHUB = {to_tuple_str(gh)}', code, count=1)

    if g1 and len(g1) >= 8:
        m2 = re.search(r'(KEY_2_GROQ\s*=\s*\([^)]+\))', code)
        if m2 and "KEY_2_GROQ_OLD" not in code:
            old_line2 = m2.group(1).replace("KEY_2_GROQ", "KEY_2_GROQ_OLD", 1)
            code = code.replace(m2.group(1), f'KEY_2_GROQ = {to_tuple_str(g1)}\n{old_line2}  # Резерв', 1)
        else:
            code = re.sub(r'KEY_2_GROQ\s*=\s*\([^)]+\)', f'KEY_2_GROQ = {to_tuple_str(g1)}', code, count=1)

    open(fpath, "w", encoding="utf-8").write(code)
    print("[OK] Основные ключи добавлены (старые сохранены в резерв):", fpath)

cfg_path = os.path.expanduser("~/storage/documents/interdat/config.json")
if os.path.exists(cfg_path):
    try:
        cfg = json.load(open(cfg_path, encoding="utf-8"))
        uk = cfg.setdefault("user_keys", {})
        if gh: uk["github_gpt4o"] = gh
        if g1:
            uk["groq_free"] = g1
            uk["groq_vision"] = g1
        json.dump(cfg, open(cfg_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("[OK] Локальный config.json обновлён новыми основными ключами!")
    except Exception as e:
        print("[WARN] Ошибка config.json:", e)
PYEOF

for dir in ~/storage/documents/interdat/SkyDaT_APK ~/storage/documents/interdat/SkyDaT_iOS; do
    if [ -d "$dir/.git" ]; then
        echo "=== Отправка на GitHub: $dir ==="
        cd "$dir"
        rm -f diag_ai.py make_yuga.py polish_skydat.py
        git add -A
        git commit -m "Add new primary API keys (keep old as backup)"
        git push
    fi
done
echo "=== ГОТОВО! Лог в Загрузки/update_keys.log ==="
} 2>&1 | tee ~/storage/downloads/update_keys.log
