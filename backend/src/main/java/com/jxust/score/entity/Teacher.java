package com.jxust.score.entity;

import lombok.Data;

/**
 * 教师信息。
 */
@Data
public class Teacher {

    private Long id;
    private Long userId;
    private String teacherNo;
    private String title;
    private String department;
    /** 关联用户姓名 */
    private String realName;
}
