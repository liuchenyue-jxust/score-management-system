package com.jxust.score.entity;

import lombok.Data;

/**
 * 学生信息。
 */
@Data
public class Student {

    private Long id;
    private Long userId;
    private String studentNo;
    private Long majorId;
    private Long classId;
    private String enrollYear;
    /** 关联姓名 */
    private String realName;
    private String gender;
    private String majorName;
    private String className;
}
