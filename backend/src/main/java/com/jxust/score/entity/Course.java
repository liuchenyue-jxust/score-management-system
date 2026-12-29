package com.jxust.score.entity;

import lombok.Data;

import java.math.BigDecimal;

/**
 * 课程。
 */
@Data
public class Course {

    private Long id;
    private String courseName;
    private String courseCode;
    private BigDecimal credit;
    private Integer hours;
    private Long majorId;
    private Long teacherId;
    private String semester;
    private Long classId;
    /** 联表字段 */
    private String majorName;
    private String teacherName;
    private String className;
}
