# -*- coding: utf-8 -*-
"""生成 score_management 测试数据 data.sql（固定随机种子，可复现）。

学院：工业软件学院；7 个专业、7 个班级，各班 56~62 人，合计四百余名学生。
课程分专业核心课（修读本班学生）与全院公共课（跨专业随机抽取学生），
各课程选课人数互不相同且符合实际规模。
"""
import random

random.seed(20261224)

COLLEGE = "工业软件学院"

# (专业名称, 班级名称, 班级人数, 专业简介)
majors = [
    ("软件开发", "软开241", 60, "培养具备软件开发、测试与工程化交付能力的应用型软件人才。"),
    ("软件智造", "智造241", 58, "培养面向智能制造场景，掌握工业软件应用与集成的复合型人才。"),
    ("软件土木", "软土241", 62, "培养掌握土木工程信息化与专业软件应用的土木信息技术人才。"),
    ("物联网", "物联241", 56, "培养掌握传感网络、嵌入式与物联网系统开发的应用人才。"),
    ("虚拟现实", "VR241", 59, "培养具备三维建模、交互设计与虚拟现实内容制作的技术人才。"),
    ("智能建造", "智建241", 57, "培养面向建筑工业化与数字化施工的智能建造技术人才。"),
    ("机器人", "机器人241", 58, "培养掌握机器人结构、控制与系统集成的工程应用人才。"),
]

# 每专业两门专业核心课
core_courses = [
    ["Java Web应用开发", "数据结构与算法"],
    ["智能制造导论", "工业软件集成应用"],
    ["BIM技术应用", "土木工程软件基础"],
    ["物联网通信技术", "传感器原理及应用"],
    ["VR建模与交互设计", "虚拟现实技术基础"],
    ["智能建造导论", "工程软件应用"],
    ["机器人原理与技术", "机器人控制基础"],
]

# 全院公共课（跨专业选修）
public_courses = ["大学英语", "马克思主义基本原理", "体育", "形势与政策"]

surnames = list("王李张刘陈杨黄赵周吴徐孙马朱胡郭何林罗高郑梁谢宋唐许韩冯邓曹彭")
given = ["伟", "芳", "娜", "敏", "静", "磊", "军", "洋", "勇", "艳", "杰", "娟", "涛", "明", "超", "秀英", "雪", "晨", "宇", "欣", "子涵", "雨桐", "思远", "嘉懿", "浩然", "欣怡"]


def name():
    return random.choice(surnames) + random.choice(given)


def grade_of(total):
    if total >= 90:
        return "优秀"
    if total >= 80:
        return "良好"
    if total >= 70:
        return "中等"
    if total >= 60:
        return "及格"
    return "不及格"


lines = []
lines.append("-- =====================================================================")
lines.append("-- 大学成绩管理系统  测试数据脚本（MySQL 8.0 / utf8mb4）")
lines.append("-- 学院：工业软件学院；1 名管理员、10 名教师、7 个专业、7 个班级")
lines.append("-- 口令：管理员 admin/admin123；教师 teach123；学生 stu123（演示环境明文）")
lines.append("-- =====================================================================")
lines.append("USE score_management;")
lines.append("")

# 专业
lines.append("-- 专业数据（工业软件学院）")
for i, (m, _, _, desc) in enumerate(majors, start=1):
    lines.append(f"INSERT INTO major (id, major_name, department, description) VALUES "
                 f"({i}, '{m}', '{COLLEGE}', '{desc}');")
lines.append("")

# 班级
class_ids = {}
cid = 1
lines.append("-- 班级数据")
for mi, (_, cn, cnt, _) in enumerate(majors, start=1):
    lines.append(f"INSERT INTO clazz (id, class_name, major_id, grade, advisor) VALUES "
                 f"({cid}, '{cn}', {mi}, '2024', '{name()}');")
    class_ids[mi] = cid
    cid += 1
lines.append("")

# 管理员
lines.append("-- 管理员账号")
lines.append("INSERT INTO sys_user (id, username, password, real_name, role, gender, email, phone, status) VALUES "
             "(1, 'admin', 'admin123', '系统管理员', 'ADMIN', '男', 'admin@jxust.edu.cn', '13800000001', 1);")
lines.append("")

# 教师（10 人，teacher1 为指导教师刘廷苍）
lines.append("-- 教师账号与教师信息")
teacher_ids = []
for i in range(1, 11):
    uid = i + 1
    tno = f"T2024{i:03d}"
    tname = "刘廷苍" if i == 1 else name()
    gender = random.choice(["男", "女"])
    email = f"teacher{i}@jxust.edu.cn"
    phone = f"139{random.randint(10000000, 99999999)}"
    title = random.choice(["讲师", "讲师", "副教授", "教授"])
    lines.append(f"INSERT INTO sys_user (id, username, password, real_name, role, gender, email, phone, status) VALUES "
                 f"({uid}, 'teacher{i}', 'teach123', '{tname}', 'TEACHER', '{gender}', '{email}', '{phone}', 1);")
    lines.append(f"INSERT INTO teacher (id, user_id, teacher_no, title, department) VALUES "
                 f"({i}, {uid}, '{tno}', '{title}', '{COLLEGE}');")
    teacher_ids.append(i)
lines.append("")

# 学生（按班级人数生成）
lines.append("-- 学生账号与学生信息")
student_rows = []  # (student_id, major_id, class_id)
sid = 1
uid = 12
student_no_index = 1
for mi, (_, _, cnt, _) in enumerate(majors, start=1):
    clz = class_ids[mi]
    for _ in range(cnt):
        sno = f"112024{student_no_index:04d}"
        sname = name()
        gender = random.choice(["男", "女"])
        email = f"s{sid}@student.jxust.edu.cn"
        phone = f"137{random.randint(10000000, 99999999)}"
        lines.append(f"INSERT INTO sys_user (id, username, password, real_name, role, gender, email, phone, status) VALUES "
                     f"({uid}, 'student{sid}', 'stu123', '{sname}', 'STUDENT', '{gender}', '{email}', '{phone}', 1);")
        lines.append(f"INSERT INTO student (id, user_id, student_no, major_id, class_id, enroll_year) VALUES "
                     f"({sid}, {uid}, '{sno}', {mi}, {clz}, '2024');")
        student_rows.append((sid, mi, clz))
        sid += 1
        uid += 1
        student_no_index += 1
lines.append("")

# 课程：专业核心课 + 全院公共课
lines.append("-- 课程数据")
course_rows = []  # (course_id, major_id, class_id, is_public)
course_code = 1

# 核心课绑定本专业班级
for mi, cnames in enumerate(core_courses, start=1):
    clz = class_ids[mi]
    for cn in cnames:
        credit = random.choice([2.0, 2.5, 3.0, 3.5])
        hours = int(credit * 16)
        teacher_id = teacher_ids[(course_code - 1) % len(teacher_ids)]
        code = f"C2026{course_code:03d}"
        lines.append(f"INSERT INTO course (id, course_name, course_code, credit, hours, major_id, teacher_id, semester, class_id) VALUES "
                     f"({course_code}, '{cn}', '{code}', {credit}, {hours}, {mi}, {teacher_id}, '2026-2027-1', {clz});")
        course_rows.append((course_code, mi, clz, False))
        course_code += 1

# 公共课绑定第一个班级，成绩跨专业抽取
default_clz = class_ids[1]
for cn in public_courses:
    credit = random.choice([1.5, 2.0, 2.0])
    hours = int(credit * 16)
    teacher_id = teacher_ids[(course_code - 1) % len(teacher_ids)]
    code = f"C2026{course_code:03d}"
    lines.append(f"INSERT INTO course (id, course_name, course_code, credit, hours, major_id, teacher_id, semester, class_id) VALUES "
                 f"({course_code}, '{cn}', '{code}', {credit}, {hours}, 1, {teacher_id}, '2026-2027-1', {default_clz});")
    course_rows.append((course_code, 1, default_clz, True))
    course_code += 1
lines.append("")

# 成绩：核心课修读本班学生；公共课从全体学生中随机抽取
lines.append("-- 成绩数据（总评 = 平时*0.3 + 期末*0.7）")
score_id = 1
all_student_ids = [st for st, _, _ in student_rows]

for co, cmi, cclz, is_public in course_rows:
    if is_public:
        # 公共课跨专业抽选，人数在 180~260 之间，各门课不同
        pick_n = random.randint(180, min(260, len(all_student_ids)))
        students = random.sample(all_student_ids, pick_n)
    else:
        # 核心课为本班全体学生
        students = [st for st, mi, _ in student_rows if mi == cmi]
    for st in students:
        usual = round(random.uniform(60, 98), 1)
        exam = round(random.uniform(52, 97), 1)
        total = round(usual * 0.3 + exam * 0.7, 1)
        g = grade_of(total)
        remark = "成绩优良" if total >= 80 else ("有待提高" if total < 60 else "")
        lines.append(f"INSERT INTO score (id, student_id, course_id, usual_score, exam_score, total_score, grade, remark) VALUES "
                     f"({score_id}, {st}, {co}, {usual}, {exam}, {total}, '{g}', '{remark.strip()}');")
        score_id += 1
lines.append("")

with open(r"C:\Users\刘晨玥\Doubao\chats\2026-12-24\new-chat\score-management-system\sql\data.sql",
          "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("students:", sid - 1, "courses:", course_code - 1, "scores:", score_id - 1)
