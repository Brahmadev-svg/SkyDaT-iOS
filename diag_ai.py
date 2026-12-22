import os

out = []
skydat = os.path.expanduser("~/storage/documents/interdat/SkyDaT_APK")

p_off = os.path.join(skydat, "offline_brain.py")
if os.path.exists(p_off):
    out.append("=== offline_brain.py ===")
    out.append(open(p_off, encoding="utf-8", errors="ignore").read()[:8000])

p_main = os.path.join(skydat, "main.py")
if os.path.exists(p_main):
    out.append("\n=== main.py (первые 8000 символов) ===")
    out.append(open(p_main, encoding="utf-8", errors="ignore").read()[:8000])

res = os.path.expanduser("~/storage/downloads/diag_ai.txt")
open(res, "w", encoding="utf-8").write("\n".join(out))
print("Готово! Прикрепи файл:", res)
