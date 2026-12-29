package com.jxust.score.mapper;

import com.jxust.score.entity.Student;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface StudentMapper {

    List<Student> selectByCondition(@Param("majorId") Long majorId,
                                     @Param("classId") Long classId,
                                     @Param("keyword") String keyword);

    Student selectById(@Param("id") Long id);

    Student selectByUserId(@Param("userId") Long userId);

    int insert(Student student);

    int update(Student student);

    int deleteById(@Param("id") Long id);
}
