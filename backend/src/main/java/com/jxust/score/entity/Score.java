package com.jxust.score.entity;

import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

/**
 * 成绩。
 */
@Data
public class Score {

    private Long id;
    private Long studentId;
    private Long courseId;
    private BigDecimal usualScore;
    private BigDecimal examScore;
    private BigDecimal totalScore;
    private String grade;
    private String remark;
    private LocalDateTime updateTime;
    /** 联表字段 */
    private String studentNo;
    private String studentName;
    private String courseName;
    private String className;
}
