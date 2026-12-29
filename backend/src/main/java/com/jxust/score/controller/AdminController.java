package com.jxust.score.controller;

import com.jxust.score.common.BusinessException;
import com.jxust.score.common.Result;
import com.jxust.score.common.ResultCode;
import com.jxust.score.entity.*;
import com.jxust.score.security.UserContext;
import com.jxust.score.service.AdminService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 管理员控制器：专业、班级、教师、学生、课程等基础数据维护。
 */
@RestController
@RequestMapping("/api/admin")
public class AdminController {

    private final AdminService adminService;

    public AdminController(AdminService adminService) {
        this.adminService = adminService;
    }

    /** 校验当前是否为管理员。 */
    private void requireAdmin() {
        if (!"ADMIN".equals(UserContext.getRole())) {
            throw new BusinessException(ResultCode.FORBIDDEN, "仅管理员可执行该操作");
        }
    }

    @GetMapping("/users")
    public Result<List<SysUser>> users(@RequestParam(required = false) String role,
                                       @RequestParam(required = false) String keyword) {
        requireAdmin();
        return Result.success(adminService.listUsers(role, keyword));
    }

    @GetMapping("/majors")
    public Result<List<Major>> majors() {
        requireAdmin();
        return Result.success(adminService.listMajors());
    }

    @PostMapping("/majors")
    public Result<Void> saveMajor(@RequestBody Major major) {
        requireAdmin();
        adminService.saveMajor(major);
        return Result.success();
    }

    @PutMapping("/majors/{id}")
    public Result<Void> updateMajor(@PathVariable Long id, @RequestBody Major major) {
        requireAdmin();
        major.setId(id);
        adminService.saveMajor(major);
        return Result.success();
    }

    @DeleteMapping("/majors/{id}")
    public Result<Void> deleteMajor(@PathVariable Long id) {
        requireAdmin();
        adminService.deleteMajor(id);
        return Result.success();
    }

    @GetMapping("/classes")
    public Result<List<Clazz>> classes(@RequestParam(required = false) Long majorId) {
        requireAdmin();
        return Result.success(adminService.listClasses(majorId));
    }

    @PostMapping("/classes")
    public Result<Void> saveClass(@RequestBody Clazz clazz) {
        requireAdmin();
        adminService.saveClass(clazz);
        return Result.success();
    }

    @PutMapping("/classes/{id}")
    public Result<Void> updateClass(@PathVariable Long id, @RequestBody Clazz clazz) {
        requireAdmin();
        clazz.setId(id);
        adminService.saveClass(clazz);
        return Result.success();
    }

    @DeleteMapping("/classes/{id}")
    public Result<Void> deleteClass(@PathVariable Long id) {
        requireAdmin();
        adminService.deleteClass(id);
        return Result.success();
    }

    @GetMapping("/teachers")
    public Result<List<Teacher>> teachers() {
        requireAdmin();
        return Result.success(adminService.listTeachers());
    }

    @GetMapping("/students")
    public Result<List<Student>> students(@RequestParam(required = false) Long majorId,
                                          @RequestParam(required = false) Long classId,
                                          @RequestParam(required = false) String keyword) {
        requireAdmin();
        return Result.success(adminService.listStudents(majorId, classId, keyword));
    }

    @GetMapping("/courses")
    public Result<List<Course>> courses(@RequestParam(required = false) Long majorId,
                                        @RequestParam(required = false) Long classId,
                                        @RequestParam(required = false) String keyword) {
        requireAdmin();
        return Result.success(adminService.listCourses(majorId, classId, keyword));
    }

    @GetMapping("/scores")
    public Result<List<Score>> scores(@RequestParam(required = false) Long courseId,
                                      @RequestParam(required = false) String keyword) {
        requireAdmin();
        return Result.success(adminService.listScores(courseId, keyword));
    }

    @PostMapping("/courses")
    public Result<Void> saveCourse(@RequestBody Course course) {
        requireAdmin();
        adminService.saveCourse(course);
        return Result.success();
    }

    @PutMapping("/courses/{id}")
    public Result<Void> updateCourse(@PathVariable Long id, @RequestBody Course course) {
        requireAdmin();
        course.setId(id);
        adminService.saveCourse(course);
        return Result.success();
    }

    @DeleteMapping("/courses/{id}")
    public Result<Void> deleteCourse(@PathVariable Long id) {
        requireAdmin();
        adminService.deleteCourse(id);
        return Result.success();
    }
}
