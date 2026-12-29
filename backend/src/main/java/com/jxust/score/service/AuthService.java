package com.jxust.score.service;

import com.jxust.score.common.BusinessException;
import com.jxust.score.common.ResultCode;
import com.jxust.score.dto.LoginUserVO;
import com.jxust.score.entity.SysUser;
import com.jxust.score.mapper.UserMapper;
import com.jxust.score.security.JwtUtil;
import org.springframework.stereotype.Service;

/**
 * 认证业务层。
 */
@Service
public class AuthService {

    private final UserMapper userMapper;
    private final JwtUtil jwtUtil;

    public AuthService(UserMapper userMapper, JwtUtil jwtUtil) {
        this.userMapper = userMapper;
        this.jwtUtil = jwtUtil;
    }

    /**
     * 账号密码登录，成功返回令牌与用户信息。
     */
    public LoginUserVO login(String username, String password) {
        SysUser user = userMapper.selectByUsername(username);
        if (user == null) {
            throw new BusinessException(ResultCode.PARAM_ERROR, "账号不存在");
        }
        if (user.getStatus() == null || user.getStatus() == 0) {
            throw new BusinessException(ResultCode.FORBIDDEN, "账号已被禁用，请联系管理员");
        }
        if (!user.getPassword().equals(password)) {
            throw new BusinessException(ResultCode.PARAM_ERROR, "密码错误");
        }
        String token = jwtUtil.generate(user.getId(), user.getUsername(), user.getRealName(), user.getRole());
        return new LoginUserVO(user.getId(), user.getUsername(), user.getRealName(), user.getRole(), token);
    }

    /**
     * 根据当前登录用户 ID 获取用户信息。
     */
    public SysUser currentUser(Long userId) {
        SysUser user = userMapper.selectById(userId);
        if (user == null) {
            throw new BusinessException(ResultCode.NOT_FOUND, "用户不存在");
        }
        user.setPassword(null);
        return user;
    }
}
