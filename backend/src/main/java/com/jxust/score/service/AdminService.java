package com.jxust.score.service;

import com.jxust.score.common.BusinessException;
import com.jxust.score.common.ResultCode;
import com.jxust.score.entity.*;
import com.jxust.score.mapper.*;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 管理员业务层：基础数据维护（专业、班级、教师、学生、课程、用户）。
 */
@Service
public class AdminService {

    private final MajorMapper majorMapper;
    private final ClazzMapper clazzMapper;
    private final TeacherMapper teacherMapper;
    private final StudentMapper studentMapper;
    private final CourseMapper courseMapper;
    private final UserMapper userMapper;
    private final ScoreMapper scoreMapper;

    public AdminService(MajorMapper majorMapper, ClazzMapper clazzMapper,
                        TeacherMapper teacherMapper, StudentMapper studentMapper,
                        CourseMapper courseMapper, UserMapper userMapper, ScoreMapper scoreMapper) {
        this.majorMapper = majorMapper;
        this.clazzMapper = clazzMapper;
        this.teacherMapper = teacherMapper;
        this.studentMapper = studentMapper;
        this.courseMapper = courseMapper;
        this.userMapper = userMapper;
        this.scoreMapper = scoreMapper;
    }

    public List<SysUser> listUsers(String role, String keyword) {
        return userMapper.selectByCondition(role, keyword);
    }

    public List<Major> listMajors() {
        return majorMapper.selectAll();
    }

    public void saveMajor(Major major) {
        if (major.getId() == null) {
            majorMapper.insert(major);
        } else {
            majorMapper.update(major);
        }
    }

    public void deleteMajor(Long id) {
        majorMapper.deleteById(id);
    }

    public List<Clazz> listClasses(Long majorId) {
        return clazzMapper.selectByCondition(majorId);
    }

    public void saveClass(Clazz clazz) {
        if (clazz.getId() == null) {
            clazzMapper.insert(clazz);
        } else {
            clazzMapper.update(clazz);
        }
    }

    public void deleteClass(Long id) {
        clazzMapper.deleteById(id);
    }

    public List<Teacher> listTeachers() {
        return teacherMapper.selectAll();
    }

    public List<Student> listStudents(Long majorId, Long classId, String keyword) {
        return studentMapper.selectByCondition(majorId, classId, keyword);
    }

    public List<Course> listCourses(Long majorId, Long classId, String keyword) {
        return courseMapper.selectByCondition(majorId, classId, null, keyword);
    }

    public List<Score> listScores(Long courseId, String keyword) {
        return scoreMapper.selectByCondition(null, courseId, keyword);
    }

    public void saveCourse(Course course) {
        if (course.getTeacherId() == null || course.getMajorId() == null || course.getClassId() == null) {
            throw new BusinessException(ResultCode.PARAM_ERROR, "开课专业、授课教师与开班班级不能为空");
        }
        if (course.getId() == null) {
            courseMapper.insert(course);
        } else {
            courseMapper.update(course);
        }
    }

    public void deleteCourse(Long id) {
        courseMapper.deleteById(id);
    }
}
