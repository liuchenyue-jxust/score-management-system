package com.jxust.score.service;

import com.jxust.score.mapper.CourseMapper;
import com.jxust.score.mapper.ScoreMapper;
import com.jxust.score.mapper.StudentMapper;
import com.jxust.score.mapper.TeacherMapper;
import org.springframework.stereotype.Service;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 统计分析业务层：总览指标、课程成绩统计、等级分布。
 */
@Service
public class StatsService {

    private final StudentMapper studentMapper;
    private final TeacherMapper teacherMapper;
    private final CourseMapper courseMapper;
    private final ScoreMapper scoreMapper;

    public StatsService(StudentMapper studentMapper, TeacherMapper teacherMapper,
                        CourseMapper courseMapper, ScoreMapper scoreMapper) {
        this.studentMapper = studentMapper;
        this.teacherMapper = teacherMapper;
        this.courseMapper = courseMapper;
        this.scoreMapper = scoreMapper;
    }

    /** 系统总览指标。 */
    public Map<String, Object> overview() {
        Map<String, Object> overview = new HashMap<>();
        overview.put("studentCount", studentMapper.selectByCondition(null, null, null).size());
        overview.put("teacherCount", teacherMapper.selectAll().size());
        overview.put("courseCount", courseMapper.selectByCondition(null, null, null, null).size());
        List<Map<String, Object>> courseStats = scoreMapper.selectCourseStatistics();
        long scoreCount = courseStats.stream().mapToLong(c -> ((Number) c.getOrDefault("studentCount", 0)).longValue()).sum();
        overview.put("scoreCount", scoreCount);
        return overview;
    }

    /** 各课程成绩统计。 */
    public List<Map<String, Object>> courseStatistics() {
        return scoreMapper.selectCourseStatistics();
    }

    /** 成绩等级分布。 */
    public List<Map<String, Object>> gradeDistribution() {
        return scoreMapper.selectGradeDistribution();
    }
}
