package com.jxust.score.service;

import com.jxust.score.common.BusinessException;
import com.jxust.score.common.ResultCode;
import com.jxust.score.entity.Score;
import com.jxust.score.entity.Student;
import com.jxust.score.mapper.ScoreMapper;
import com.jxust.score.mapper.StudentMapper;
import org.springframework.stereotype.Service;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 学生业务层：本人成绩查询与成绩概览统计。
 */
@Service
public class StudentService {

    private final StudentMapper studentMapper;
    private final ScoreMapper scoreMapper;

    public StudentService(StudentMapper studentMapper, ScoreMapper scoreMapper) {
        this.studentMapper = studentMapper;
        this.scoreMapper = scoreMapper;
    }

    private Student currentStudent(Long userId) {
        Student student = studentMapper.selectByUserId(userId);
        if (student == null) {
            throw new BusinessException(ResultCode.NOT_FOUND, "未找到学生档案");
        }
        return student;
    }

    /** 本人全部成绩。 */
    public List<Score> myScores(Long userId) {
        Student student = currentStudent(userId);
        return scoreMapper.selectByCondition(student.getId(), null, null);
    }

    /** 本人成绩概览：门数、平均分、最高分、最低分、不及格门数、优秀门数。 */
    public Map<String, Object> myStats(Long userId) {
        Student student = currentStudent(userId);
        List<Score> scores = scoreMapper.selectByCondition(student.getId(), null, null);
        Map<String, Object> stats = new HashMap<>();
        stats.put("studentNo", student.getStudentNo());
        stats.put("realName", student.getRealName());
        stats.put("majorName", student.getMajorName());
        stats.put("className", student.getClassName());

        int count = scores.size();
        stats.put("courseCount", count);
        if (count == 0) {
            stats.put("avgScore", null);
            stats.put("maxScore", null);
            stats.put("minScore", null);
            stats.put("failCount", 0);
            stats.put("excellentCount", 0);
            return stats;
        }

        BigDecimal sum = BigDecimal.ZERO;
        BigDecimal max = scores.get(0).getTotalScore();
        BigDecimal min = scores.get(0).getTotalScore();
        int fail = 0;
        int excellent = 0;
        for (Score s : scores) {
            BigDecimal total = s.getTotalScore();
            sum = sum.add(total);
            if (total.compareTo(max) > 0) max = total;
            if (total.compareTo(min) < 0) min = total;
            if (total.compareTo(new BigDecimal("60")) < 0) fail++;
            if (total.compareTo(new BigDecimal("90")) >= 0) excellent++;
        }
        BigDecimal avg = sum.divide(new BigDecimal(count), 1, RoundingMode.HALF_UP);
        stats.put("avgScore", avg);
        stats.put("maxScore", max);
        stats.put("minScore", min);
        stats.put("failCount", fail);
        stats.put("excellentCount", excellent);
        return stats;
    }
}
