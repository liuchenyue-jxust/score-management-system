package com.jxust.score.controller;

import com.jxust.score.common.BusinessException;
import com.jxust.score.common.Result;
import com.jxust.score.common.ResultCode;
import com.jxust.score.entity.Score;
import com.jxust.score.security.UserContext;
import com.jxust.score.service.StudentService;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.Map;

/**
 * 学生控制器：本人成绩查询与成绩概览。
 */
@RestController
@RequestMapping("/api/student")
public class StudentController {

    private final StudentService studentService;

    public StudentController(StudentService studentService) {
        this.studentService = studentService;
    }

    private void requireStudent() {
        if (!"STUDENT".equals(UserContext.getRole())) {
            throw new BusinessException(ResultCode.FORBIDDEN, "仅学生可执行该操作");
        }
    }

    /** 本人成绩列表。 */
    @GetMapping("/scores")
    public Result<List<Score>> myScores() {
        requireStudent();
        return Result.success(studentService.myScores(UserContext.getUserId()));
    }

    /** 本人成绩概览统计。 */
    @GetMapping("/stats")
    public Result<Map<String, Object>> myStats() {
        requireStudent();
        return Result.success(studentService.myStats(UserContext.getUserId()));
    }
}
