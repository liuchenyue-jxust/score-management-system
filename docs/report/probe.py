# -*- coding: utf-8 -*-
import docx
p = r"C:\Users\刘晨玥\Doubao\chats\2026-12-24\new-chat\score-management-system\docs\report\report.docx"
d = docx.Document(p)
for i, para in enumerate(d.paragraphs):
    t = para.text.strip()
    if t:
        print(i, "|", para.style.name, "|", repr(t[:40]))
