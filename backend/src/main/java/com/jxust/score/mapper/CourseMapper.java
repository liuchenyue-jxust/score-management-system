package com.jxust.score.mapper;

import com.jxust.score.entity.Course;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface CourseMapper {

    List<Course> selectByCondition(@Param("majorId") Long majorId,
                                   @Param("classId") Long classId,
                                   @Param("teacherId") Long teacherId,
                                   @Param("keyword") String keyword);

    Course selectById(@Param("id") Long id);

    int insert(Course course);

    int update(Course course);

    int deleteById(@Param("id") Long id);
}
