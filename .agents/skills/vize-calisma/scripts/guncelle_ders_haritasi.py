#!/usr/bin/env python3
"""
Vize Çalışma Skilli - Ders Notları ve Konu İndeksleyici
Bu script, Obsidian kasasını tarar, yeni eklenen dersleri ve notları tespit eder,
ve `references/ders_haritasi.md` dosyasını otomatik olarak günceller.
"""

import os
import re
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parents[4]
REFERENCES_DIR = Path(__file__).resolve().parents[1] / "references"
TARGET_FILE = REFERENCES_DIR / "ders_haritasi.md"

IGNORE_DIRS = {".git", ".agents", ".agent", "_agents", "_agent", ".obsidian", ".trash"}

def scan_vault():
    courses = {}
    
    for item in WORKSPACE_ROOT.iterdir():
        if item.is_dir() and item.name not in IGNORE_DIRS:
            course_name = item.name
            courses[course_name] = {
                "md_files": [],
                "pdf_files": [],
                "topics": set()
            }
            
            for root, _, files in os.walk(item):
                rel_root = Path(root).relative_to(WORKSPACE_ROOT)
                for f in sorted(files):
                    if f.endswith(".md"):
                        file_path = rel_root / f
                        courses[course_name]["md_files"].append(str(file_path))
                        # Başlıkları ve konuları ayıkla
                        full_path = WORKSPACE_ROOT / file_path
                        try:
                            with open(full_path, "r", encoding="utf-8", errors="ignore") as fp:
                                for line in fp:
                                    line = line.strip()
                                    if line.startswith("# ") or line.startswith("## "):
                                        title = re.sub(r"^#+\s*", "", line)
                                        # Temizle
                                        title = re.sub(r"\[\[.*?\|(.*?)\]\]", r"\1", title)
                                        title = re.sub(r"\[\[(.*?)\]\]", r"\1", title)
                                        if len(title) > 3 and not title.startswith("Ders"):
                                            courses[course_name]["topics"].add(title)
                        except Exception:
                            pass
                    elif f.endswith(".pdf"):
                        courses[course_name]["pdf_files"].append(str(rel_root / f))
                        
    return courses

def generate_markdown(courses):
    lines = [
        "# Dersler, Konular ve Vize Soru Haritası (Otomatik İndeks)",
        "",
        "Bu harita, kasanızdaki güncel ders notları taranarak dinamik olarak oluşturulmuştur.",
        "",
        "---",
        ""
    ]
    
    idx = 1
    for course, data in sorted(courses.items()):
        if not data["md_files"] and not data["pdf_files"]:
            continue
            
        lines.append(f"## {idx}. {course}")
        lines.append(f"* **Konum:** `{course}/`")
        
        if data["md_files"]:
            lines.append("* **Not Dosyaları:**")
            for mf in data["md_files"]:
                lines.append(f"  - `{mf}`")
                
        if data["pdf_files"]:
            lines.append("* **PDF / Kaynak Belgeler:**")
            for pf in data["pdf_files"]:
                lines.append(f"  - `{pf}`")
                
        if data["topics"]:
            lines.append("* **Tespit Edilen Önemli Başlıklar & Konular:**")
            # En belirgin ilk 10 başlığı al
            for t in sorted(data["topics"])[:10]:
                lines.append(f"  - {t}")
                
        lines.append("")
        idx += 1
        
    return "\n".join(lines)

def main():
    print(f"[*] Kasa taranıyor: {WORKSPACE_ROOT}")
    courses = scan_vault()
    content = generate_markdown(courses)
    
    REFERENCES_DIR.mkdir(parents=True, exist_ok=True)
    with open(TARGET_FILE, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"[+] Başarıyla güncellendi: {TARGET_FILE}")
    print(f"[i] Toplam {len(courses)} ders kategorisi indekslendi.")

if __name__ == "__main__":
    main()
