import os

bases = [
    os.path.expanduser("~/storage/documents/interdat/SkyDaT_APK"),
    os.path.expanduser("~/storage/documents/interdat/SkyDaT_iOS/ios_src")
]

for base in bases:
    if not os.path.exists(base):
        print("[SKIP] Не найдена папка:", base)
        continue

    # 1. Расширяем глубину и длину ответов в offline_brain.py
    off_path = os.path.join(base, "offline_brain.py")
    if os.path.exists(off_path):
        s = open(off_path, encoding="utf-8").read()
        s = s.replace("def _extract_snippet(body, stems, max_len=650):", "def _extract_snippet(body, stems, max_len=1150):")
        s = s.replace("def search_offline(query, limit=2):", "def search_offline(query, limit=4):")
        s = s.replace("max_len=660 if not parts else 540", "max_len=1200 if not parts else 950")
        s = s.replace("scored[:limit + 2]", "scored[:limit + 4]")

        old_story = 'story = f"{intro}\\n\\n{parts[0]}\\n\\n{outro}" if len(parts) == 1 else f"{intro}\\n\\n{parts[0]}\\n\\n{random.choice(BRIDGES)}\\n{parts[1]}\\n\\n{outro}"'
        new_story = '''if len(parts) == 1:
        body_text = parts[0]
    else:
        chunks = [parts[0]]
        for p_item in parts[1:]:
            chunks.append(f"{random.choice(BRIDGES)}\\n{p_item}")
        body_text = "\\n\\n".join(chunks)
    story = f"{intro}\\n\\n{body_text}\\n\\n{outro}"'''

        if old_story in s:
            s = s.replace(old_story, new_story)

        open(off_path, "w", encoding="utf-8").write(s)
        print("[OK] Расширена глубина ответов в:", off_path)

    # 2. Ускоряем онлайн-ответы и обновляем ключи в main.py
    main_path = os.path.join(base, "main.py")
    if os.path.exists(main_path):
        m = open(main_path, encoding="utf-8").read()

        m = m.replace('"id": "india_deepseek", "name": "Индия • DeepSeek-R1", "url": _U_LLM7, "model": "deepseek-r1", "api_key": "unused", "requires_key": False, "vision": False, "timeout": 25, "priority": 0',
                      '"id": "india_deepseek", "name": "Индия • DeepSeek-R1", "url": _U_LLM7, "model": "deepseek-r1", "api_key": "unused", "requires_key": False, "vision": False, "timeout": 10, "priority": 90')

        old_cfg_load = '''            if _K1 and not cfg["user_keys"].get("github_gpt4o"):
                cfg["user_keys"]["github_gpt4o"] = _K1
            if _K2:
                if not cfg["user_keys"].get("groq_free"):
                    cfg["user_keys"]["groq_free"] = _K2
                if not cfg["user_keys"].get("groq_vision"):
                    cfg["user_keys"]["groq_vision"] = _K2'''

        new_cfg_load = '''            if _K1:
                cfg["user_keys"]["github_gpt4o"] = _K1
            if _K2:
                cfg["user_keys"]["groq_free"] = _K2
                cfg["user_keys"]["groq_vision"] = _K2'''

        if old_cfg_load in m:
            m = m.replace(old_cfg_load, new_cfg_load)

        m = m.replace(
            'if pid in ("llm7_vision", "tibet_qwen", "india_deepseek"):\n            raise RuntimeError("Шлюз отключён")',
            'if pid in ("llm7_vision", "tibet_qwen", "india_deepseek", "arctic_node", "antarctica_node", "iceland_node", "bulgaria_mistral", "peru_node", "horde_volunteers"):\n            raise RuntimeError("Шлюз отключён")'
        )

        open(main_path, "w", encoding="utf-8").write(m)
        print("[OK] Ускорены онлайн-серверы и ключи в:", main_path)
