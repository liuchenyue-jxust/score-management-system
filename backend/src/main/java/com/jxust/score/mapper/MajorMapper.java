package com.jxust.score.mapper;

import com.jxust.score.entity.Major;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface MajorMapper {

    List<Major> selectAll();

    Major selectById(@Param("id") Long id);

    int insert(Major major);

    int update(Major major);

    int deleteById(@Param("id") Long id);
}
