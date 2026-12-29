package com.jxust.score.controller;

import com.jxust.score.common.Result;
import com.jxust.score.service.StatsService;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.Map;

/**
 * 统计分析控制器：总览、课程成绩统计、等级分布。
 */
@RestController
@RequestMapping("/api/stats")
public class StatsController {

    private final StatsService statsService;

    public StatsController(StatsService statsService) {
        this.statsService = statsService;
    }

    @GetMapping("/overview")
    public Result<Map<String, Object>> overview() {
        return Result.success(statsService.overview());
    }

    @GetMapping("/course-statistics")
    public Result<List<Map<String, Object>>> courseStatistics() {
        return Result.success(statsService.courseStatistics());
    }

    @GetMapping("/grade-distribution")
    public Result<List<Map<String, Object>>> gradeDistribution() {
        return Result.success(statsService.gradeDistribution());
    }
}
