package com.jxust.score.dto;

import lombok.Data;

/**
 * 登录成功返回的用户信息。
 */
@Data
public class LoginUserVO {

    private Long userId;
    private String username;
    private String realName;
    private String role;
    private String token;

    public LoginUserVO(Long userId, String username, String realName, String role, String token) {
        this.userId = userId;
        this.username = username;
        this.realName = realName;
        this.role = role;
        this.token = token;
    }
}
