package com.jxust.score.mapper;

import com.jxust.score.entity.Teacher;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface TeacherMapper {

    List<Teacher> selectAll();

    Teacher selectById(@Param("id") Long id);

    Teacher selectByUserId(@Param("userId") Long userId);

    int insert(Teacher teacher);

    int update(Teacher teacher);

    int deleteById(@Param("id") Long id);
}
