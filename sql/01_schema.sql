-- ---------------------------------------------------------------
-- 显式声明客户端字符集：容器内 mysql 客户端默认 latin1，
-- 若不声明，本文件中的中文会被按 latin1 解释后二次编码，导致乱码。
-- ---------------------------------------------------------------
SET NAMES utf8mb4;

-- =====================================================================
-- 大学成绩管理系统  数据库建表脚本
-- 数据库：MySQL 8.0    字符集：utf8mb4    引擎：InnoDB
-- 说明：本脚本包含库表创建与主外键约束，测试数据见 data.sql
-- =====================================================================

DROP DATABASE IF EXISTS score_management;
CREATE DATABASE score_management DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE score_management;

-- ---------------------------------------------------------------------
-- 1. 用户表（管理员 / 教师 / 学生 三类角色共用）
-- ---------------------------------------------------------------------
DROP TABLE IF EXISTS sys_user;
CREATE TABLE sys_user (
    id          BIGINT       NOT NULL AUTO_INCREMENT COMMENT '用户主键',
    username    VARCHAR(50)  NOT NULL COMMENT '登录账号',
    password    VARCHAR(100) NOT NULL COMMENT '登录密码（演示环境明文，生产环境应加密存储）',
    real_name   VARCHAR(50)  NOT NULL COMMENT '真实姓名',
    role        VARCHAR(20)  NOT NULL COMMENT '角色：ADMIN-管理员 TEACHER-教师 STUDENT-学生',
    gender      VARCHAR(10)  DEFAULT NULL COMMENT '性别：男/女',
    email       VARCHAR(100) DEFAULT NULL COMMENT '电子邮箱',
    phone       VARCHAR(20)  DEFAULT NULL COMMENT '联系电话',
    status      TINYINT      NOT NULL DEFAULT 1 COMMENT '状态：1-启用 0-禁用',
    create_time DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    PRIMARY KEY (id),
    UNIQUE KEY uk_username (username)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COMMENT ='系统用户表';

-- ---------------------------------------------------------------------
-- 2. 专业表
-- ---------------------------------------------------------------------
DROP TABLE IF EXISTS major;
CREATE TABLE major (
    id          BIGINT       NOT NULL AUTO_INCREMENT COMMENT '专业主键',
    major_name  VARCHAR(50)  NOT NULL COMMENT '专业名称',
    department  VARCHAR(100) NOT NULL COMMENT '所属学院',
    description VARCHAR(255) DEFAULT NULL COMMENT '专业简介',
    PRIMARY KEY (id)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COMMENT ='专业表';

-- ---------------------------------------------------------------------
-- 3. 班级表
-- ---------------------------------------------------------------------
DROP TABLE IF EXISTS clazz;
CREATE TABLE clazz (
    id         BIGINT      NOT NULL AUTO_INCREMENT COMMENT '班级主键',
    class_name VARCHAR(50) NOT NULL COMMENT '班级名称',
    major_id   BIGINT      NOT NULL COMMENT '所属专业',
    grade      VARCHAR(10) NOT NULL COMMENT '年级，如 2024',
    advisor    VARCHAR(50) DEFAULT NULL COMMENT '班主任姓名',
    PRIMARY KEY (id),
    KEY idx_clazz_major (major_id),
    CONSTRAINT fk_clazz_major FOREIGN KEY (major_id) REFERENCES major (id)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COMMENT ='班级表';

-- ---------------------------------------------------------------------
-- 4. 教师表
-- ---------------------------------------------------------------------
DROP TABLE IF EXISTS teacher;
CREATE TABLE teacher (
    id          BIGINT      NOT NULL AUTO_INCREMENT COMMENT '教师主键',
    user_id     BIGINT      NOT NULL COMMENT '关联系统用户',
    teacher_no  VARCHAR(30) NOT NULL COMMENT '工号',
    title       VARCHAR(30) DEFAULT NULL COMMENT '职称：讲师/副教授/教授',
    department  VARCHAR(100) DEFAULT NULL COMMENT '所属学院',
    PRIMARY KEY (id),
    UNIQUE KEY uk_teacher_no (teacher_no),
    KEY idx_teacher_user (user_id),
    CONSTRAINT fk_teacher_user FOREIGN KEY (user_id) REFERENCES sys_user (id)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COMMENT ='教师信息表';

-- ---------------------------------------------------------------------
-- 5. 学生表
-- ---------------------------------------------------------------------
DROP TABLE IF EXISTS student;
CREATE TABLE student (
    id          BIGINT      NOT NULL AUTO_INCREMENT COMMENT '学生主键',
    user_id     BIGINT      NOT NULL COMMENT '关联系统用户',
    student_no  VARCHAR(30) NOT NULL COMMENT '学号',
    major_id    BIGINT      NOT NULL COMMENT '所属专业',
    class_id    BIGINT      NOT NULL COMMENT '所属班级',
    enroll_year VARCHAR(10) NOT NULL COMMENT '入学年份',
    PRIMARY KEY (id),
    UNIQUE KEY uk_student_no (student_no),
    KEY idx_student_user (user_id),
    KEY idx_student_major (major_id),
    KEY idx_student_class (class_id),
    CONSTRAINT fk_student_user  FOREIGN KEY (user_id)   REFERENCES sys_user (id),
    CONSTRAINT fk_student_major FOREIGN KEY (major_id) REFERENCES major (id),
    CONSTRAINT fk_student_class FOREIGN KEY (class_id)  REFERENCES clazz (id)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COMMENT ='学生信息表';

-- ---------------------------------------------------------------------
-- 6. 课程表
-- ---------------------------------------------------------------------
DROP TABLE IF EXISTS course;
CREATE TABLE course (
    id         BIGINT       NOT NULL AUTO_INCREMENT COMMENT '课程主键',
    course_name VARCHAR(50) NOT NULL COMMENT '课程名称',
    course_code VARCHAR(30) NOT NULL COMMENT '课程编号',
    credit     DECIMAL(3,1) NOT NULL COMMENT '学分',
    hours      INT          NOT NULL COMMENT '学时',
    major_id   BIGINT       NOT NULL COMMENT '开课专业',
    teacher_id BIGINT       NOT NULL COMMENT '授课教师',
    semester   VARCHAR(20)  NOT NULL COMMENT '开课学期，如 2026-2027-1',
    class_id   BIGINT       NOT NULL COMMENT '开班班级',
    PRIMARY KEY (id),
    UNIQUE KEY uk_course_code (course_code),
    KEY idx_course_major (major_id),
    KEY idx_course_teacher (teacher_id),
    KEY idx_course_class (class_id),
    CONSTRAINT fk_course_major   FOREIGN KEY (major_id)   REFERENCES major (id),
    CONSTRAINT fk_course_teacher FOREIGN KEY (teacher_id) REFERENCES teacher (id),
    CONSTRAINT fk_course_class  FOREIGN KEY (class_id)   REFERENCES clazz (id)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COMMENT ='课程表';

-- ---------------------------------------------------------------------
-- 7. 成绩表
--    总评成绩 = 平时成绩 * 0.3 + 期末成绩 * 0.7
--    等级：优秀 >=90；良好 80-89；中等 70-79；及格 60-69；不及格 <60
-- ---------------------------------------------------------------------
DROP TABLE IF EXISTS score;
CREATE TABLE score (
    id          BIGINT       NOT NULL AUTO_INCREMENT COMMENT '成绩主键',
    student_id  BIGINT       NOT NULL COMMENT '学生',
    course_id   BIGINT       NOT NULL COMMENT '课程',
    usual_score DECIMAL(5,1) DEFAULT NULL COMMENT '平时成绩（百分制）',
    exam_score  DECIMAL(5,1) DEFAULT NULL COMMENT '期末成绩（百分制）',
    total_score DECIMAL(5,1) DEFAULT NULL COMMENT '总评成绩',
    grade       VARCHAR(10)  DEFAULT NULL COMMENT '成绩等级',
    remark      VARCHAR(255) DEFAULT NULL COMMENT '备注',
    update_time DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    PRIMARY KEY (id),
    UNIQUE KEY uk_student_course (student_id, course_id),
    KEY idx_score_student (student_id),
    KEY idx_score_course (course_id),
    CONSTRAINT fk_score_student FOREIGN KEY (student_id) REFERENCES student (id),
    CONSTRAINT fk_score_course  FOREIGN KEY (course_id)  REFERENCES course (id)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COMMENT ='成绩表';
