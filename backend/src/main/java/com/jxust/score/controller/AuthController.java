package com.jxust.score.controller;

import com.jxust.score.common.Result;
import com.jxust.score.dto.LoginRequest;
import com.jxust.score.dto.LoginUserVO;
import com.jxust.score.entity.SysUser;
import com.jxust.score.security.UserContext;
import com.jxust.score.service.AuthService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

/**
 * 认证控制器。
 */
@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final AuthService authService;

    public AuthController(AuthService authService) {
        this.authService = authService;
    }

    /** 登录。 */
    @PostMapping("/login")
    public Result<LoginUserVO> login(@Valid @RequestBody LoginRequest request) {
        return Result.success(authService.login(request.getUsername(), request.getPassword()));
    }

    /** 获取当前登录用户信息。 */
    @GetMapping("/me")
    public Result<SysUser> me() {
        return Result.success(authService.currentUser(UserContext.getUserId()));
    }
}
