package com.jxust.score.entity;

import lombok.Data;

/**
 * 班级。
 */
@Data
public class Clazz {

    private Long id;
    private String className;
    private Long majorId;
    private String grade;
    private String advisor;
    /** 关联专业名称，联表查询填充 */
    private String majorName;
}
