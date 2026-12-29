package com.jxust.score.entity;

import lombok.Data;

/**
 * 专业。
 */
@Data
public class Major {

    private Long id;
    private String majorName;
    private String department;
    private String description;
}
