package com.jxust.score.entity;

import lombok.Data;

import java.time.LocalDateTime;

/**
 * 系统用户（管理员 / 教师 / 学生）。
 */
@Data
public class SysUser {

    private Long id;
    private String username;
    private String password;
    private String realName;
    /** ADMIN / TEACHER / STUDENT */
    private String role;
    private String gender;
    private String email;
    private String phone;
    private Integer status;
    private LocalDateTime createTime;
}
