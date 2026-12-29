# -*- coding: utf-8 -*-
import docx
p = r"C:\Users\刘晨玥\Doubao\chats\2026-12-24\new-chat\score-management-system\docs\report\report.docx"
doc = docx.Document(p)
repl = {
    "用户登录/注册模块": "用户登录与鉴权模块",
    "业务功能模块1": "管理员基础数据管理模块",
    "业务功能模块2": "教师成绩录入与学生查询模块",
}
for para in doc.paragraphs:
    if para.style.name.startswith("toc"):
        for run in para.runs:
            for old, new in repl.items():
                if old in run.text:
                    run.text = run.text.replace(old, new)
doc.save(p)
print("目录名称同步完成")
