# 后端镜像：多阶段构建，Maven 编译后由 JRE 运行
FROM maven:3.9-eclipse-temurin-17 AS build
WORKDIR /build

# 使用阿里云镜像加速依赖下载（国内网络直连中央仓库过慢）
COPY settings.xml ./
COPY pom.xml ./
RUN mvn -s settings.xml -B dependency:go-offline

COPY src ./src
RUN mvn -s settings.xml -B package -DskipTests

FROM eclipse-temurin:17-jre
WORKDIR /app
COPY --from=build /build/target/*.jar app.jar
EXPOSE 8080
ENV DB_HOST=db DB_PORT=3306 DB_USER=root DB_PASSWORD=123456
ENTRYPOINT ["java", "-jar", "app.jar"]
