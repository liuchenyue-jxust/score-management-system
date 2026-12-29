package com.jxust.score.mapper;

import com.jxust.score.entity.Score;
import org.apache.ibatis.annotations.Param;

import java.util.List;
import java.util.Map;

public interface ScoreMapper {

    /** 条件查询成绩（管理员 / 教师按课程、学生按本人）。 */
    List<Score> selectByCondition(@Param("studentId") Long studentId,
                                   @Param("courseId") Long courseId,
                                   @Param("keyword") String keyword);

    Score selectById(@Param("id") Long id);

    Score selectByStudentAndCourse(@Param("studentId") Long studentId, @Param("courseId") Long courseId);

    int insert(Score score);

    int update(Score score);

    int deleteById(@Param("id") Long id);

    /** 课程成绩统计：平均分、最高分、最低分、及格人数、总人数。 */
    List<Map<String, Object>> selectCourseStatistics();

    /** 成绩等级分布（优秀/良好/中等/及格/不及格）。 */
    List<Map<String, Object>> selectGradeDistribution();
}
