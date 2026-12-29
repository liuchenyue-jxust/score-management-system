package com.jxust.score.service;

import com.jxust.score.common.BusinessException;
import com.jxust.score.common.ResultCode;

import java.math.BigDecimal;
import java.math.RoundingMode;

/**
 * 成绩计算工具：总评与等级规则。
 */
public final class ScoreCalculator {

    private ScoreCalculator() {
    }

    /** 平时成绩权重。 */
    public static final BigDecimal USUAL_WEIGHT = new BigDecimal("0.3");
    /** 期末成绩权重。 */
    public static final BigDecimal EXAM_WEIGHT = new BigDecimal("0.7");

    /**
     * 计算总评成绩：平时 * 0.3 + 期末 * 0.7，保留一位小数。
     */
    public static BigDecimal total(BigDecimal usual, BigDecimal exam) {
        if (usual == null || exam == null) {
            throw new BusinessException(ResultCode.PARAM_ERROR, "平时成绩与期末成绩不能为空");
        }
        if (usual.compareTo(BigDecimal.ZERO) < 0 || usual.compareTo(new BigDecimal("100")) > 0
                || exam.compareTo(BigDecimal.ZERO) < 0 || exam.compareTo(new BigDecimal("100")) > 0) {
            throw new BusinessException(ResultCode.PARAM_ERROR, "成绩须在 0 到 100 之间");
        }
        BigDecimal total = usual.multiply(USUAL_WEIGHT).add(exam.multiply(EXAM_WEIGHT));
        return total.setScale(1, RoundingMode.HALF_UP);
    }

    /**
     * 按总评成绩判定等级。
     */
    public static String gradeOf(BigDecimal total) {
        if (total == null) {
            return "未评定";
        }
        if (total.compareTo(new BigDecimal("90")) >= 0) return "优秀";
        if (total.compareTo(new BigDecimal("80")) >= 0) return "良好";
        if (total.compareTo(new BigDecimal("70")) >= 0) return "中等";
        if (total.compareTo(new BigDecimal("60")) >= 0) return "及格";
        return "不及格";
    }
}
