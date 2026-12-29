package com.jxust.score.mapper;

import com.jxust.score.entity.Clazz;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface ClazzMapper {

    List<Clazz> selectByCondition(@Param("majorId") Long majorId);

    Clazz selectById(@Param("id") Long id);

    int insert(Clazz clazz);

    int update(Clazz clazz);

    int deleteById(@Param("id") Long id);
}
