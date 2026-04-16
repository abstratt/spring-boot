# Migration Notes

## False positives (confirmed by scanner but verified as non-Gradle types)

- `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/JavaPluginAction.java:120` — `resolveMainClassName.setClasspath(classpath)` — receiver is `ResolveMainClassName` (extends DefaultTask), which defines its own `setClasspath(Object)` method, not a Gradle API removed accessor
- `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/JavaPluginAction.java:147` — `resolveMainClassName.setClasspath(classpath)` — same as above
- `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ResolveMainClassName.java:89` — `setClasspath((Object) classpath)` — calling own method within the class
- `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootZipCopyAction.java:172` — `zipOutputStream.setEncoding(this.encoding)` — receiver is `ZipArchiveOutputStream` (Apache Commons Compress), not a Gradle type
- `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootZipCopyAction.java:590` — `entry.setComment("UNPACK")` — receiver is `ZipArchiveEntry` (Apache Commons Compress), not a Gradle type
