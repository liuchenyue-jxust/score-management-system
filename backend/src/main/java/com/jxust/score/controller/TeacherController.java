package com.jxust.score.controller;

import com.jxust.score.common.BusinessException;
import com.jxust.score.common.Result;
import com.jxust.score.common.ResultCode;
import com.jxust.score.entity.Course;
import com.jxust.score.entity.Score;
import com.jxust.score.entity.Student;
import com.jxust.score.security.UserContext;
import com.jxust.score.service.TeacherService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 教师控制器：授课课程查询、成绩录入与修改。
 */
@RestController
@RequestMapping("/api/teacher")
public class TeacherController {

    private final TeacherService teacherService;

    public TeacherController(TeacherService teacherService) {
        this.teacherService = teacherService;
    }

    private void requireTeacher() {
        if (!"TEACHER".equals(UserContext.getRole())) {
            throw new BusinessException(ResultCode.FORBIDDEN, "仅教师可执行该操作");
        }
    }

    /** 当前教师所授课程。 */
    @GetMapping("/courses")
    public Result<List<Course>> myCourses() {
        requireTeacher();
        return Result.success(teacherService.myCourses(UserContext.getUserId()));
    }

    /** 课程学生名单。 */
    @GetMapping("/course-students")
    public Result<List<Student>> courseStudents(@RequestParam Long courseId) {
        requireTeacher();
        return Result.success(teacherService.courseStudents(courseId, UserContext.getUserId()));
    }

    /** 课程学生成绩名单。 */
    @GetMapping("/scores")
    public Result<List<Score>> courseScores(@RequestParam Long courseId,
                                          @RequestParam(required = false) String keyword) {
        requireTeacher();
        return Result.success(teacherService.courseScores(courseId, keyword, UserContext.getUserId()));
    }

    /** 录入成绩。 */
    @PostMapping("/scores")
    public Result<Void> saveScore(@RequestBody Score score) {
        requireTeacher();
        teacherService.saveScore(score, UserContext.getUserId());
        return Result.success();
    }

    /** 修改成绩。 */
    @PutMapping("/scores/{id}")
    public Result<Void> updateScore(@PathVariable Long id, @RequestBody Score score) {
        requireTeacher();
        teacherService.updateScore(id, score, UserContext.getUserId());
        return Result.success();
    }
}
