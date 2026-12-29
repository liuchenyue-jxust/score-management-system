package com.jxust.score.service;

import com.jxust.score.common.BusinessException;
import com.jxust.score.common.ResultCode;
import com.jxust.score.entity.Course;
import com.jxust.score.entity.Score;
import com.jxust.score.entity.Student;
import com.jxust.score.entity.Teacher;
import com.jxust.score.mapper.CourseMapper;
import com.jxust.score.mapper.ScoreMapper;
import com.jxust.score.mapper.StudentMapper;
import com.jxust.score.mapper.TeacherMapper;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.util.List;

/**
 * 教师业务层：授课课程、成绩录入与修改。
 *
 * <p>除角色校验外，这里再校验一次「课程归属」，防止教师拿到别人的 courseId 越权读写。</p>
 */
@Service
public class TeacherService {

    private final TeacherMapper teacherMapper;
    private final CourseMapper courseMapper;
    private final ScoreMapper scoreMapper;
    private final StudentMapper studentMapper;

    public TeacherService(TeacherMapper teacherMapper, CourseMapper courseMapper,
                          ScoreMapper scoreMapper, StudentMapper studentMapper) {
        this.teacherMapper = teacherMapper;
        this.courseMapper = courseMapper;
        this.scoreMapper = scoreMapper;
        this.studentMapper = studentMapper;
    }

    /** 按登录用户 ID 取教师档案。 */
    private Teacher currentTeacher(Long teacherUserId) {
        Teacher teacher = teacherMapper.selectByUserId(teacherUserId);
        if (teacher == null) {
            throw new BusinessException(ResultCode.NOT_FOUND, "未找到教师档案");
        }
        return teacher;
    }

    /** 校验课程确实属于当前教师，否则 403。 */
    private Course ownedCourse(Long courseId, Long teacherUserId) {
        if (courseId == null) {
            throw new BusinessException(ResultCode.PARAM_ERROR, "课程不能为空");
        }
        Course course = courseMapper.selectById(courseId);
        if (course == null) {
            throw new BusinessException(ResultCode.NOT_FOUND, "课程不存在");
        }
        Teacher teacher = currentTeacher(teacherUserId);
        if (!teacher.getId().equals(course.getTeacherId())) {
            throw new BusinessException(ResultCode.FORBIDDEN, "只能操作本人任教的课程");
        }
        return course;
    }

    /** 当前教师所授课程。 */
    public List<Course> myCourses(Long teacherUserId) {
        Teacher teacher = currentTeacher(teacherUserId);
        return courseMapper.selectByCondition(null, null, teacher.getId(), null);
    }

    /** 某门课程开班班级的学生名单。 */
    public List<Student> courseStudents(Long courseId, Long teacherUserId) {
        Course course = ownedCourse(courseId, teacherUserId);
        return studentMapper.selectByCondition(null, course.getClassId(), null);
    }

    /** 某门课程的学生成绩名单。 */
    public List<Score> courseScores(Long courseId, String keyword, Long teacherUserId) {
        ownedCourse(courseId, teacherUserId);
        return scoreMapper.selectByCondition(null, courseId, keyword);
    }

    /** 录入或更新成绩，自动计算总评与等级。 */
    @Transactional
    public void saveScore(Score score, Long teacherUserId) {
        if (score.getStudentId() == null) {
            throw new BusinessException(ResultCode.PARAM_ERROR, "学生不能为空");
        }
        ownedCourse(score.getCourseId(), teacherUserId);
        BigDecimal total = ScoreCalculator.total(score.getUsualScore(), score.getExamScore());
        score.setTotalScore(total);
        score.setGrade(ScoreCalculator.gradeOf(total));
        Score exist = scoreMapper.selectByStudentAndCourse(score.getStudentId(), score.getCourseId());
        if (exist == null) {
            try {
                scoreMapper.insert(score);
                return;
            } catch (DuplicateKeyException e) {
                // 并发下唯一键兜底：对方已插入，转为更新
                exist = scoreMapper.selectByStudentAndCourse(score.getStudentId(), score.getCourseId());
            }
        }
        score.setId(exist.getId());
        scoreMapper.update(score);
    }

    /** 修改成绩。 */
    @Transactional
    public void updateScore(Long id, Score score, Long teacherUserId) {
        Score exist = scoreMapper.selectById(id);
        if (exist == null) {
            throw new BusinessException(ResultCode.NOT_FOUND, "成绩记录不存在");
        }
        ownedCourse(exist.getCourseId(), teacherUserId);
        BigDecimal total = ScoreCalculator.total(score.getUsualScore(), score.getExamScore());
        exist.setUsualScore(score.getUsualScore());
        exist.setExamScore(score.getExamScore());
        exist.setTotalScore(total);
        exist.setGrade(ScoreCalculator.gradeOf(total));
        exist.setRemark(score.getRemark());
        scoreMapper.update(exist);
    }
}
