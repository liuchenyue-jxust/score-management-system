package com.jxust.score.mapper;

import com.jxust.score.entity.SysUser;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 用户 Mapper。
 */
public interface UserMapper {

    /** 按账号查询用户（登录用）。 */
    SysUser selectByUsername(@Param("username") String username);

    /** 按主键查询用户。 */
    SysUser selectById(@Param("id") Long id);

    /** 按角色与关键字分页查询用户。 */
    List<SysUser> selectByCondition(@Param("role") String role, @Param("keyword") String keyword);
}
