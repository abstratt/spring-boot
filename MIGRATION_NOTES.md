# Migration Notes

Every hit below was reviewed per-file against the actual static receiver type and usage at each call site, and found to need **no rewrite**. The name-based scanner flags any getter whose name matches a migrated property, but at these sites the receiver is a non-migrated type (`Project`, `Configuration`, `SourceSet`, a container, a JDK type, or a Spring Boot domain class) or the value is already consumed lazily / as a `FileCollection`. Real migrations were applied directly to the source files.

## Reviewed false positives

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/dsl/SpringBootExtension.java`
- line 93 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — reviewed at SpringBootExtension.java:93: `getProperties()` on `buildInfo` needs no rewrite (receiver is not `tasks.WriteProperties`, or the value is already consumed lazily/as a FileCollection); not the migrated `tasks.WriteProperties.properties`
  - source: `			bootBuildInfo.configure((buildInfo) -> buildInfo.getProperties()`
- line 98 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at SpringBootExtension.java:98: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `				.getSourceSets()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ApplicationPluginAction.java`
- line 77 [Cat-B]: `getApplicationDefaultJvmArgs` on `org.gradle.api.plugins.JavaApplication.applicationDefaultJvmArgs` — reviewed at ApplicationPluginAction.java:77: `getApplicationDefaultJvmArgs()` on `javaApplication` needs no rewrite (receiver is not `plugins.JavaApplication`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JavaApplication.applicationDefaultJvmArgs`
  - source: `					(bootRun) -> bootRun.getJvmArguments().convention(javaApplication.getApplicationDefaultJvmArgs()));`
- line 88 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at ApplicationPluginAction.java:88: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		project.getConfigurations().all((configuration) -> {`
- line 89 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ApplicationPluginAction.java:89: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			if ("bootArchives".equals(configuration.getName())) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/CyclonedxPluginAction.java`
- line 73 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at CyclonedxPluginAction.java:73: `getSourceSets()` on `javaPluginExtension` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			SourceSet main = javaPluginExtension.getSourceSets().getByName(SourceSet.MAIN_SOURCE_SET_NAME);`
- line 77 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CyclonedxPluginAction.java:77: `getName()` on `file.getAsFile()` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						(cycloneDxTask) -> cycloneDxTask.getJsonOutput().map((file) -> file.getAsFile().getName()));`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CyclonedxPluginAction.java:79: `getName()` on `element` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						(spec) -> spec.include((element) -> element.getName().equals(sbomFileName.get()))`
- line 114 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CyclonedxPluginAction.java:114: `getName()` on `...get().getAsFile()` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.map((cycloneDxTask) -> "META-INF/sbom/" + cycloneDxTask.getJsonOutput().get().getAsFile().getName());`
- line 124 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CyclonedxPluginAction.java:124: `getName()` on `task` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			if (task.getName().equals(name)) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/JavaPluginAction.java`
- line 119 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at JavaPluginAction.java:119: `getOutput()` on `this` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `							.getOutput();`
- line 131 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — reviewed at JavaPluginAction.java:131: `getOutputFile()` on `resolveMainClassName` needs no rewrite (receiver is not `diagnostics.ConventionReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.ConventionReportTask.outputFile`
  - source: `						resolveMainClassName.getOutputFile()`
- line 144 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at JavaPluginAction.java:144: `getOutput()` on `sourceSets.getByName(SourceSet.TEST_SOURCE_SET_NAME)` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `							return project.files(sourceSets.getByName(SourceSet.TEST_SOURCE_SET_NAME).getOutput(),`
- line 145 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at JavaPluginAction.java:145: `getOutput()` on `sourceSets.getByName(SourceSet.MAIN_SOURCE_SET_NAME)` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `									sourceSets.getByName(SourceSet.MAIN_SOURCE_SET_NAME).getOutput());`
- line 148 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — reviewed at JavaPluginAction.java:148: `getOutputFile()` on `resolveMainClassName` needs no rewrite (receiver is not `diagnostics.ConventionReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.ConventionReportTask.outputFile`
  - source: `						resolveMainClassName.getOutputFile()`
- line 163 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at JavaPluginAction.java:163: `getSourceSets()` on `javaPluginExtension(project)` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `		SourceSet mainSourceSet = javaPluginExtension(project).getSourceSets()`
- line 165 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:165: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 167 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:167: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 169 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:169: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 171 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:171: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 184 [Cat-B]: `getMainClass` on `org.gradle.process.JavaExecSpec.mainClass` — reviewed at JavaPluginAction.java:184: `getMainClass()` on `bootJar` needs no rewrite (receiver is not `process.JavaExecSpec`, or the value is already consumed lazily/as a FileCollection); not the migrated `process.JavaExecSpec.mainClass`
  - source: `			bootJar.getMainClass()`
- line 207 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at JavaPluginAction.java:207: `getSourceSets()` on `javaPluginExtension(project)` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			SourceSet mainSourceSet = javaPluginExtension(project).getSourceSets()`
- line 223 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at JavaPluginAction.java:223: `getSourceSets()` on `javaPluginExtension(project)` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			SourceSet testSourceSet = javaPluginExtension(project).getSourceSets()`
- line 261 [Cat-B]: `getCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — reviewed at JavaPluginAction.java:261: `getCompilerArgs()` on `compile.getOptions()` needs no rewrite (receiver is not `compile.CompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.CompileOptions.compilerArgs`
  - source: `			ListProperty<String> compilerArgs = compile.getOptions().getCompilerArgs();`
- line 278 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at JavaPluginAction.java:278: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			.getSourceSets();`
- line 280 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaPluginAction.java:280: `getName()` on `compile` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.filter((candidate) -> candidate.getCompileJavaTaskName().equals(compile.getName()))`
- line 288 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:288: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 290 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:290: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 307 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:307: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 311 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:311: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 318 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:318: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 322 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:322: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 325 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaPluginAction.java:325: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration testImplementation = project.getConfigurations()`
- line 363 [Cat-B]: `getAnnotationProcessorPath` on `org.gradle.api.tasks.compile.CompileOptions.annotationProcessorPath` — reviewed at JavaPluginAction.java:363: `getAnnotationProcessorPath()` on `compile.getOptions()` needs no rewrite (receiver is not `compile.CompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.CompileOptions.annotationProcessorPath`
  - source: `			Set<File> files = (compile.getOptions().getAnnotationProcessorPath() != null)`
- line 364 [Cat-B]: `getAnnotationProcessorPath` on `org.gradle.api.tasks.compile.CompileOptions.annotationProcessorPath` — reviewed at JavaPluginAction.java:364: `getAnnotationProcessorPath()` on `compile.getOptions()` needs no rewrite (receiver is not `compile.CompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.CompileOptions.annotationProcessorPath`
  - source: `					? compile.getOptions().getAnnotationProcessorPath().getFiles() : compile.getClasspath().getFiles();`
- line 364 [Cat-B]: `getClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — reviewed at JavaPluginAction.java:364: `getClasspath()` on `compile` needs no rewrite (receiver is not `quality.Checkstyle`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.Checkstyle.classpath`
  - source: `					? compile.getOptions().getAnnotationProcessorPath().getFiles() : compile.getClasspath().getFiles();`
- line 372 [Cat-B]: `getCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — reviewed at JavaPluginAction.java:372: `getCompilerArgs()` on `this` needs no rewrite (receiver is not `compile.CompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.CompileOptions.compilerArgs`
  - source: `				.getCompilerArgs()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/NativeImagePluginAction.java`
- line 56 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at NativeImagePluginAction.java:56: `getSourceSets()` on `javaPluginExtension` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 70 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at NativeImagePluginAction.java:70: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration nativeImageClasspath = project.getConfigurations().getByName("nativeImageClasspath");`
- line 81 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at NativeImagePluginAction.java:81: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		return !SpringBootPlugin.DEVELOPMENT_ONLY_CONFIGURATION_NAME.equals(configuration.getName())`
- line 82 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at NativeImagePluginAction.java:82: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				&& !SpringBootPlugin.TEST_AND_DEVELOPMENT_ONLY_CONFIGURATION_NAME.equals(configuration.getName());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ProtobufPluginAction.java`
- line 67 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at ProtobufPluginAction.java:67: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		project.getConfigurations()`
- line 106 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at ProtobufPluginAction.java:106: `getVersion()` on `details.getRequested()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		if ("null".equals(details.getRequested().getVersion())) {`
- line 136 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ProtobufPluginAction.java:136: `getName()` on `requested` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			return target().group().equals(requested.getGroup()) && target().module().equals(requested.getName());`
- line 140 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at ProtobufPluginAction.java:140: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			return project.getConfigurations()`
- line 150 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at ProtobufPluginAction.java:150: `getModule()` on `id` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `				.filter((id) -> id.getGroup().equals(source.group()) && id.getModule().equals(source.module()))`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SinglePublishedArtifact.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SinglePublishedArtifact.java:64: `getName()` on `this.configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		this.currentArtifact = this.handler.add(this.configuration.getName(), artifact);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SpringBootAotPlugin.java`
- line 82 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at SpringBootAotPlugin.java:82: `getSourceSets()` on `javaPluginExtension` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 96 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at SpringBootAotPlugin.java:96: `getSourceSets()` on `javaPluginExtension` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `		SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 98 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at SpringBootAotPlugin.java:98: `getOutput()` on `sourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `			existingSourceSet.setRuntimeClasspath(existingSourceSet.getRuntimeClasspath().plus(sourceSet.getOutput()));`
- line 99 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at SpringBootAotPlugin.java:99: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			project.getConfigurations()`
- line 125 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SpringBootAotPlugin.java:125: `getName()` on `aotClasspath` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 125 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at SpringBootAotPlugin.java:125: `getOutput()` on `mainSourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 126 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at SpringBootAotPlugin.java:126: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration compileClasspath = project.getConfigurations()`
- line 131 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SpringBootAotPlugin.java:131: `getName()` on `aotSourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.dir("generated/" + aotSourceSet.getName() + "Resources");`
- line 150 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SpringBootAotPlugin.java:150: `getName()` on `sourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.set(project.getLayout().getBuildDirectory().dir("generated/" + sourceSet.getName() + "Sources"));`
- line 153 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SpringBootAotPlugin.java:153: `getName()` on `sourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.set(project.getLayout().getBuildDirectory().dir("generated/" + sourceSet.getName() + "Classes"));`
- line 168 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at SpringBootAotPlugin.java:168: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration base = project.getConfigurations()`
- line 170 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at SpringBootAotPlugin.java:170: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		return project.getConfigurations().create(taskName + "Classpath", (classpath) -> {`
- line 193 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SpringBootAotPlugin.java:193: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.filter((configuration) -> !developmentOnlyConfigurationNames.contains(configuration.getName()));`
- line 208 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at SpringBootAotPlugin.java:208: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration compileClasspath = project.getConfigurations()`
- line 213 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SpringBootAotPlugin.java:213: `getName()` on `aotTestSourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.dir("generated/" + aotTestSourceSet.getName() + "Resources");`
- line 218 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at SpringBootAotPlugin.java:218: `getOutput()` on `testSourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `				task.setClasspathRoots(testSourceSet.getOutput());`
- line 222 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SpringBootAotPlugin.java:222: `getName()` on `aotClasspath` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 222 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at SpringBootAotPlugin.java:222: `getOutput()` on `mainSourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 223 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SpringBootAotPlugin.java:223: `getName()` on `aotClasspath` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(testSourceSet.getOutput()));`
- line 223 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at SpringBootAotPlugin.java:223: `getOutput()` on `testSourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(testSourceSet.getOutput()));`
- line 249 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at SpringBootAotPlugin.java:249: `getSourceSets()` on `javaPluginExtension` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `		SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 250 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at SpringBootAotPlugin.java:250: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration compileClasspath = project.getConfigurations()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SpringBootPlugin.java`
- line 139 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at SpringBootPlugin.java:139: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration bootArchives = project.getConfigurations().create(BOOT_ARCHIVES_CONFIGURATION_NAME);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/WarPluginAction.java`
- line 73 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at WarPluginAction.java:73: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 75 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at WarPluginAction.java:75: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 77 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at WarPluginAction.java:77: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 82 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at WarPluginAction.java:82: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 102 [Cat-B]: `getMainClass` on `org.gradle.process.JavaExecSpec.mainClass` — reviewed at WarPluginAction.java:102: `getMainClass()` on `bootWar` needs no rewrite (receiver is not `process.JavaExecSpec`, or the value is already consumed lazily/as a FileCollection); not the migrated `process.JavaExecSpec.mainClass`
  - source: `				bootWar.getMainClass()`
- line 113 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at WarPluginAction.java:113: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/buildinfo/BuildInfo.java`
- line 52 [Cat-B]: `getExcludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.excludes` — reviewed at BuildInfo.java:52: `getExcludes()` on `this` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.excludes`
  - source: `		this.properties = getProject().getObjects().newInstance(BuildInfoProperties.class, getExcludes());`
- line 53 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BuildInfo.java:53: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		getDestinationDir().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/buildinfo/BuildInfoProperties.java`
- line 57 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BuildInfoProperties.java:57: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		getVersion().convention(project.provider(() -> project.getVersion().toString()));`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootArchiveSupport.java`
- line 191 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at BootArchiveSupport.java:191: `getFile()` on `details` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `		if (!isZip(details.getFile())) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootBuildImage.java`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BootBuildImage.java:87: `getName()` on `getProject()` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		this.projectName = getProject().getName();`
- line 91 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BootBuildImage.java:91: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			.convention(project.provider(() -> project.getVersion().toString()));`
- line 109 [Cat-B]: `getEnvironment` on `org.gradle.process.ProcessForkOptions.environment` — reviewed at BootBuildImage.java:109: `getEnvironment()` on `this` needs no rewrite (receiver is not `process.ProcessForkOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `process.ProcessForkOptions.environment`
  - source: `		getEffectiveEnvironment().putAll(getEnvironment());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootZipCopyAction.java`
- line 327 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BootZipCopyAction.java:327: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			String name = location + library.getName();`
- line 346 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at BootZipCopyAction.java:346: `getFile()` on `writtenLibrary` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `				if (FileUtils.isSignedJarFile(writtenLibrary.getFile())) {`
- line 369 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at BootZipCopyAction.java:369: `getFile()` on `entry.getValue()` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `					.find(entry.getValue().getFile());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/DockerSpec.java`
- line 221 [Cat-B]: `getUrl` on `org.gradle.api.artifacts.repositories.UrlArtifactRepository.url` — reviewed at DockerSpec.java:221: `getUrl()` on `this` needs no rewrite (receiver is not `repositories.UrlArtifactRepository`, or the value is already consumed lazily/as a FileCollection); not the migrated `repositories.UrlArtifactRepository.url`
  - source: `			return nonePresent(getUsername(), getPassword(), getUrl(), getEmail(), getToken());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LayerResolver.java`
- line 80 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at LayerResolver.java:80: `getFile()` on `details` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `		File file = details.getFile();`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LayeredSpec.java`
- line 303 [Cat-B]: `getIncludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.includes` — reviewed at LayeredSpec.java:303: `getIncludes()` on `this` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.includes`
  - source: `			List<ContentFilter<Library>> includeFilters = getIncludes().stream()`
- line 309 [Cat-B]: `getExcludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.excludes` — reviewed at LayeredSpec.java:309: `getExcludes()` on `this` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.excludes`
  - source: `			List<ContentFilter<Library>> excludeFilters = getExcludes().stream()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LoaderZipEntries.java`
- line 62 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at LoaderZipEntries.java:62: `getName()` on `entry` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				if (entry.isDirectory() && !entry.getName().equals("META-INF/")) {`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at LoaderZipEntries.java:66: `getName()` on `entry` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				else if (entry.getName().endsWith(".class") || entry.getName().startsWith("META-INF/services/")) {`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at LoaderZipEntries.java:66: `getName()` on `entry` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				else if (entry.getName().endsWith(".class") || entry.getName().startsWith("META-INF/services/")) {`
- line 116 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at LoaderZipEntries.java:116: `getName()` on `entry` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			this.directories.add(entry.getName());`
- line 120 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at LoaderZipEntries.java:120: `getName()` on `entry` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			this.files.add(entry.getName());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/ResolvedDependencies.java`
- line 73 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ResolvedDependencies.java:73: `getName()` on `project` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		return LibraryCoordinates.of(Objects.toString(project.getGroup()), project.getName(),`
- line 74 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at ResolvedDependencies.java:74: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				Objects.toString(project.getVersion()));`
- line 102 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at ResolvedDependencies.java:102: `getModule()` on `moduleId` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `					LibraryCoordinates.of(moduleId.getGroup(), moduleId.getModule(), moduleId.getVersion()), false);`
- line 102 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at ResolvedDependencies.java:102: `getVersion()` on `moduleId` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					LibraryCoordinates.of(moduleId.getGroup(), moduleId.getModule(), moduleId.getVersion()), false);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/run/BootRun.java`
- line 60 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at BootRun.java:60: `getOutput()` on `sourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `		File resourcesDir = sourceSet.getOutput().getResourcesDir();`
- line 62 [Cat-B]: `getClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — reviewed at BootRun.java:62: `getClasspath()` on `this` needs no rewrite (receiver is not `quality.Checkstyle`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.Checkstyle.classpath`
  - source: `		setClasspath(getProject().files(srcDirs, getClasspath()).filter((file) -> !file.equals(resourcesDir)));`

### `buildSrc/src/main/java/org/springframework/boot/build/AntoraConventions.java`
- line 83 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at AntoraConventions.java:83: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration resolvedBom = project.getConfigurations().create("resolveBom");`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at AntoraConventions.java:85: `getName()` on `resolvedBom` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.add(resolvedBom.getName(), project.getDependencies()`
- line 105 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at AntoraConventions.java:105: `getName()` on `task` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					task.getOutputDirectory().set(project.getLayout().getBuildDirectory().dir(task.getName()));`
- line 110 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at AntoraConventions.java:110: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `				.getSourceSets()`
- line 113 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at AntoraConventions.java:113: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			Configuration javadocMacros = project.getConfigurations().create("javadocMacros", (configuration) -> {`
- line 114 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at AntoraConventions.java:114: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `				configuration.extendsFrom(project.getConfigurations().getByName(runtimeClasspathConfigurationName));`
- line 128 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — reviewed at AntoraConventions.java:128: `getOutputFile()` on `generateAntoraPlaybookTask` needs no rewrite (receiver is not `diagnostics.ConventionReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.ConventionReportTask.outputFile`
  - source: `		generateAntoraPlaybookTask.getOutputFile()`

### `buildSrc/src/main/java/org/springframework/boot/build/DeployedPlugin.java`
- line 48 [Cat-A]: `isEnabled` on `org.gradle.caching.configuration.BuildCache.enabled` — reviewed at DeployedPlugin.java:48: `isEnabled()` on `...getByName(JavaPlugin.JAR_TASK_NAME))` needs no rewrite (receiver is not `configuration.BuildCache`, or the value is already consumed lazily/as a FileCollection); not the migrated `configuration.BuildCache.enabled`
  - source: `			if (((Jar) project.getTasks().getByName(JavaPlugin.JAR_TASK_NAME)).isEnabled()) {`
- line 50 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at DeployedPlugin.java:50: `getName()` on `component` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					.matching((component) -> component.getName().equals("java"))`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at DeployedPlugin.java:57: `getName()` on `component` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.matching((component) -> component.getName().equals("javaPlatform"))`

### `buildSrc/src/main/java/org/springframework/boot/build/EclipseConventions.java`
- line 106 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at EclipseConventions.java:106: `getVersion()` on `this.systemRequirements.getJava()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			model.getJdt().setJavaRuntimeName("JavaSE-" + this.systemRequirements.getJava().getVersion());`
- line 111 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — reviewed at EclipseConventions.java:111: `getPath()` on `library` needs no rewrite (receiver is not `descriptor.EarModule`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.EarModule.path`
  - source: `		return (entry instanceof Library library) && isKotlinPluginContributedBuildDirectory(library.getPath())`

### `buildSrc/src/main/java/org/springframework/boot/build/ExtractResources.java`
- line 71 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — reviewed at ExtractResources.java:71: `getDestinationDirectory()` on `this` needs no rewrite (receiver is not `compile.AbstractCompile`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.AbstractCompile.destinationDirectory`
  - source: `					new FileWriter(getDestinationDirectory().file(resourceName).get().getAsFile()));`

### `buildSrc/src/main/java/org/springframework/boot/build/JavaConventions.java`
- line 171 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at JavaConventions.java:171: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				task.getProperties().put("version", project.getVersion().toString());`
- line 184 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:184: `getName()` on `project` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				attributes.put("Automatic-Module-Name", project.getName().replace("-", "."));`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at JavaConventions.java:186: `getVersion()` on `this.systemRequirements.getJava()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				attributes.put("Build-Jdk-Spec", this.systemRequirements.getJava().getVersion());`
- line 190 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at JavaConventions.java:190: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				attributes.put("Implementation-Version", project.getVersion());`
- line 198 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:198: `getName()` on `jar` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		if (sourceJarTaskNames.contains(jar.getName())) {`
- line 199 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:199: `getName()` on `project` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			return "Source for " + project.getName();`
- line 201 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:201: `getName()` on `jar` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		if (javadocJarTaskNames.contains(jar.getName())) {`
- line 202 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:202: `getName()` on `project` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			return "Javadoc for " + project.getName();`
- line 204 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — reviewed at JavaConventions.java:204: `getDescription()` on `project` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.description`
  - source: `		return project.getDescription();`
- line 253 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:253: `getName()` on `javadoc` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			if (!javadoc.getName().contains("aggregated")) {`
- line 299 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaConventions.java:299: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		DependencySet checkstyleDependencies = project.getConfigurations().getByName("checkstyle").getDependencies();`
- line 315 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at JavaConventions.java:315: `getFile()` on `candidate` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `		String path = StringUtils.cleanPath(candidate.getFile().getPath());`
- line 315 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — reviewed at JavaConventions.java:315: `getPath()` on `candidate.getFile()` needs no rewrite (receiver is not `descriptor.EarModule`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.EarModule.path`
  - source: `		String path = StringUtils.cleanPath(candidate.getFile().getPath());`
- line 320 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaConventions.java:320: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`
- line 327 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:327: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.matching((configuration) -> (configuration.getName().endsWith("Classpath")`
- line 328 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:328: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					|| JavaPlugin.ANNOTATION_PROCESSOR_CONFIGURATION_NAME.equals(configuration.getName()))`
- line 329 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:329: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					&& (!configuration.getName().contains("dokka")))`
- line 353 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at JavaConventions.java:353: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`
- line 363 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:363: `getName()` on `classpath` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForProhibitedDependencies"),`
- line 369 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at JavaConventions.java:369: `getSourceSets()` on `...getByType(JavaPluginExtension.class)` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `		SourceSetContainer sourceSets = project.getExtensions().getByType(JavaPluginExtension.class).getSourceSets();`
- line 370 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at JavaConventions.java:370: `getName()` on `sourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		sourceSets.matching((sourceSet) -> SourceSet.MAIN_SOURCE_SET_NAME.equals(sourceSet.getName()))`
- line 376 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at JavaConventions.java:376: `getOutput()` on `main` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`
- line 383 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at JavaConventions.java:383: `getOutput()` on `main` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`

### `buildSrc/src/main/java/org/springframework/boot/build/KotlinConventions.java`
- line 80 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at KotlinConventions.java:80: `getName()` on `sourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			if (SourceSet.MAIN_SOURCE_SET_NAME.equals(sourceSet.getName())) {`
- line 82 [Cat-B]: `getClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — reviewed at KotlinConventions.java:82: `getClasspath()` on `sourceSet` needs no rewrite (receiver is not `quality.Checkstyle`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.Checkstyle.classpath`
  - source: `				sourceSet.getClasspath()`
- line 86 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at KotlinConventions.java:86: `getOutput()` on `this` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `						.getOutput());`
- line 111 [Cat-B]: `getTarget` on `org.gradle.api.tasks.ant.AntTarget.target` — reviewed at KotlinConventions.java:111: `getTarget()` on `JVM_TARGET` needs no rewrite (receiver is not `ant.AntTarget`, or the value is already consumed lazily/as a FileCollection); not the migrated `ant.AntTarget.target`
  - source: `			.configureEach((task) -> task.getJvmTarget().set(JVM_TARGET.getTarget()));`

### `buildSrc/src/main/java/org/springframework/boot/build/MavenPublishingConventions.java`
- line 158 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenPublishingConventions.java:158: `getName()` on `project` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		return "spring-boot-starter-parent".equals(project.getName())`
- line 159 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenPublishingConventions.java:159: `getName()` on `project` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				|| "spring-boot-dependencies".equals(project.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/MavenRepositoryPlugin.java`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenRepositoryPlugin.java:68: `getName()` on `task` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.matching((task) -> task.getName().equals(PUBLISH_TO_PROJECT_REPOSITORY_TASK_NAME))`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenRepositoryPlugin.java:71: `getName()` on `task` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.matching((task) -> task.getName().equals("publishPluginMavenPublicationToProjectRepository"))`
- line 77 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenRepositoryPlugin.java:77: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration projectRepository = project.getConfigurations().create(MAVEN_REPOSITORY_CONFIGURATION_NAME);`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenRepositoryPlugin.java:79: `getName()` on `projectRepository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.add(projectRepository.getName(), repositoryLocation, (artifact) -> artifact.builtBy(publishTask));`
- line 97 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenRepositoryPlugin.java:97: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		project.getConfigurations()`
- line 112 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenRepositoryPlugin.java:112: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		project.getConfigurations()`
- line 118 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenRepositoryPlugin.java:118: `getName()` on `category` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				return Category.REGULAR_PLATFORM.equals(category.getName());`
- line 122 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenRepositoryPlugin.java:122: `getName()` on `dependency` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					.create(dependency.getGroup() + ":" + dependency.getName() + ":" + dependency.getVersion());`
- line 122 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MavenRepositoryPlugin.java:122: `getVersion()` on `dependency` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					.create(dependency.getGroup() + ":" + dependency.getName() + ":" + dependency.getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/NoHttpConventions.java`
- line 42 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — reviewed at NoHttpConventions.java:42: `getSource()` on `extension` needs no rewrite (receiver is not `javadoc.MinimalJavadocOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.MinimalJavadocOptions.source`
  - source: `		ConfigurableFileTree source = extension.getSource();`

### `buildSrc/src/main/java/org/springframework/boot/build/RepositoryTransformersExtension.java`
- line 60 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at RepositoryTransformersExtension.java:60: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				String name = repository.getName();`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at RepositoryTransformersExtension.java:68: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				if (repository.getName().startsWith("spring-commercial-")) {`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at RepositoryTransformersExtension.java:87: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		boolean snapshots = repository.getName().endsWith("-snapshot");`
- line 90 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at RepositoryTransformersExtension.java:90: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		xml.append("%s\t<id>%s</id>%n".formatted(indent, repository.getName()));`
- line 125 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at RepositoryTransformersExtension.java:125: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		Function<MavenArtifactRepository, Boolean> bySnapshots = (repository) -> repository.getName()`
- line 133 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at RepositoryTransformersExtension.java:133: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		return (repository.getName().startsWith("spring-"));`

### `buildSrc/src/main/java/org/springframework/boot/build/SyncAppSource.java`
- line 42 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at SyncAppSource.java:42: `getVersion()` on `getProject()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		getPluginVersion().convention(getProject().provider(() -> getProject().getVersion().toString()));`
- line 59 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — reviewed at SyncAppSource.java:59: `getDestinationDirectory()` on `this` needs no rewrite (receiver is not `compile.AbstractCompile`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.AbstractCompile.destinationDirectory`
  - source: `			copySpec.into(getDestinationDirectory());`

### `buildSrc/src/main/java/org/springframework/boot/build/TestFixturesConventions.java`
- line 41 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at TestFixturesConventions.java:41: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`

### `buildSrc/src/main/java/org/springframework/boot/build/aggregation/AggregatorPlugin.java`
- line 42 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at AggregatorPlugin.java:42: `getConfigurations()` on `target` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			NamedDomainObjectProvider<DependencyScopeConfiguration> dependencies = target.getConfigurations()`
- line 43 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at AggregatorPlugin.java:43: `getName()` on `aggregate` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.dependencyScope(aggregate.getName() + "Dependencies");`
- line 44 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at AggregatorPlugin.java:44: `getConfigurations()` on `target` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			NamedDomainObjectProvider<ResolvableConfiguration> aggregated = target.getConfigurations()`
- line 45 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at AggregatorPlugin.java:45: `getName()` on `aggregate` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.resolvable(aggregate.getName(), (configuration) -> {`
- line 50 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at AggregatorPlugin.java:50: `getName()` on `dependencies` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.allprojects((project) -> target.getDependencies().add(dependencies.getName(), project));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/AntoraAsciidocAttributes.java`
- line 69 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at AntoraAsciidocAttributes.java:69: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		this.version = String.valueOf(project.getVersion());`
- line 75 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — reviewed at AntoraAsciidocAttributes.java:75: `getProperties()` on `project` needs no rewrite (receiver is not `tasks.WriteProperties`, or the value is already consumed lazily/as a FileCollection); not the migrated `tasks.WriteProperties.properties`
  - source: `		this.projectProperties = project.getProperties();`
- line 159 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at AntoraAsciidocAttributes.java:159: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			String value = library.getVersion().toString();`
- line 212 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at AntoraAsciidocAttributes.java:212: `getType()` on `this.artifactRelease` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `		attributes.put("artifact-release-type", this.artifactRelease.getType());`
- line 214 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at AntoraAsciidocAttributes.java:214: `getType()` on `this.artifactRelease` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `				this.buildType.toIdentifier() + "-" + this.artifactRelease.getType());`
- line 232 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — reviewed at AntoraAsciidocAttributes.java:232: `getLinks()` on `library` needs no rewrite (receiver is not `javadoc.Groovydoc`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.Groovydoc.links`
  - source: `			library.getLinks().forEach((name, links) -> links.forEach((link) -> {`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/CheckJavadocMacros.java`
- line 74 [Cat-B]: `getRootDir` on `org.gradle.vcs.VersionControlRepository.rootDir` — reviewed at CheckJavadocMacros.java:74: `getRootDir()` on `getProject()` needs no rewrite (receiver is not `vcs.VersionControlRepository`, or the value is already consumed lazily/as a FileCollection); not the migrated `vcs.VersionControlRepository.rootDir`
  - source: `		this.projectRoot = getProject().getRootDir().toPath();`
- line 104 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckJavadocMacros.java:104: `getName()` on `file` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.filter((file) -> file.getName().endsWith(".adoc"))`
- line 106 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — reviewed at CheckJavadocMacros.java:106: `getOutputDirectory()` on `this` needs no rewrite (receiver is not `antlr.AntlrTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `antlr.AntlrTask.outputDirectory`
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/ConsumableContentContribution.java`
- line 53 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:53: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		Configuration configuration = createConfiguration(getName(),`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:57: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		getProject().getArtifacts().add(configuration.getName(), producer);`
- line 61 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:61: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		Configuration configuration = createConfiguration(getName(), "Configuration for %s Antora %s content.");`
- line 65 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:65: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		dependencies.add(configuration.getName(),`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:66: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				getProject().provider(() -> projectDependency(path, configuration.getName())));`
- line 67 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:67: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		Provider<Directory> outputDirectory = outputDirectory("content", getName());`
- line 69 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:69: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		TaskProvider<?> copyAntoraContent = tasks.register(taskName("copy", "%s", configuration.getName()),`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:71: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		configureAntora(addInputFrom(copyAntoraContent, configuration.getName()));`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:87: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				"Syncs the %s Antora %s content from %s.".formatted(getName(), toDescription(getType()), path));`
- line 87 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at ConsumableContentContribution.java:87: `getType()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `				"Syncs the %s Antora %s content from %s.".formatted(getName(), toDescription(getType()), path));`
- line 93 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:93: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		task.getAntoraExtensions().getZipContentsCollector().getDependencies().add(getName());`
- line 97 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:97: `getName()` on `mavenPublication` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		if ("maven".equals(mavenPublication.getName())) {`
- line 98 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:98: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			String classifier = "%s-%s-content".formatted(getName(), getType());`
- line 98 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at ConsumableContentContribution.java:98: `getType()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `			String classifier = "%s-%s-content".formatted(getName(), getType());`
- line 104 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at ConsumableContentContribution.java:104: `getVersion()` on `getProject()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		Object version = getProject().getVersion();`
- line 105 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:105: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		return dir.file("spring-boot-docs-%s-%s-%s-content.zip".formatted(version, getName(), getType()));`
- line 105 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at ConsumableContentContribution.java:105: `getType()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `		return dir.file("spring-boot-docs-%s-%s-%s-content.zip".formatted(version, getName(), getType()));`
- line 114 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at ConsumableContentContribution.java:114: `getType()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `			.create(configurationName(name, "Antora%sContent", getType()),`
- line 115 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ConsumableContentContribution.java:115: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					(configuration) -> configuration.setDescription(description.formatted(getName(), getType())));`
- line 115 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at ConsumableContentContribution.java:115: `getType()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `					(configuration) -> configuration.setDescription(description.formatted(getName(), getType())));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/ContentContribution.java`
- line 48 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ContentContribution.java:48: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		TaskProvider<Zip> zipContent = tasks.register(taskName("zip", "%sAntora%sContent", getName(), this.type),`
- line 50 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — reviewed at ContentContribution.java:50: `getDestinationDirectory()` on `zip` needs no rewrite (receiver is not `compile.AbstractCompile`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.AbstractCompile.destinationDirectory`
  - source: `					zip.getDestinationDirectory()`
- line 52 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ContentContribution.java:52: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					zip.getArchiveClassifier().set("%s-%s-content".formatted(getName(), this.type));`
- line 54 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ContentContribution.java:54: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					zip.setDescription("Creates a zip archive of the %s Antora %s content.".formatted(getName(),`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ContentContribution.java:57: `getName()` on `zipContent` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		configureAntora(addInputFrom(zipContent, zipContent.getName()));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/CopyAntoraContent.java`
- line 61 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — reviewed at CopyAntoraContent.java:61: `getOutputFile()` on `this` needs no rewrite (receiver is not `diagnostics.ConventionReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.ConventionReportTask.outputFile`
  - source: `		Path target = getOutputFile().getAsFile().get().toPath();`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/GenerateAntoraPlaybook.java`
- line 79 [Cat-B]: `getRootDir` on `org.gradle.vcs.VersionControlRepository.rootDir` — reviewed at GenerateAntoraPlaybook.java:79: `getRootDir()` on `getProject()` needs no rewrite (receiver is not `vcs.VersionControlRepository`, or the value is already consumed lazily/as a FileCollection); not the migrated `vcs.VersionControlRepository.rootDir`
  - source: `		this.root = toRealPath(getProject().getRootDir().toPath());`
- line 82 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at GenerateAntoraPlaybook.java:82: `getVersion()` on `getProject()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		this.version = getProject().getVersion().toString();`
- line 261 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at GenerateAntoraPlaybook.java:261: `getName()` on `project` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				String locationName = project.getName() + "-${version}-${name}-${classifier}.zip";`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/LocalAggregateContentContribution.java`
- line 45 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at LocalAggregateContentContribution.java:45: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.add(new AlwaysInclude(getName(), "local-aggregate-content"));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/SourceContribution.java`
- line 44 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at SourceContribution.java:44: `getConfigurations()` on `getProject()` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration antoraSource = getProject().getConfigurations().create(CONFIGURATION_NAME);`
- line 51 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SourceContribution.java:51: `getName()` on `antoraSource` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		getProject().getArtifacts().add(antoraSource.getName(), antoraSourceZip);`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SourceContribution.java:55: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		Configuration configuration = createConfiguration(getName());`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SourceContribution.java:57: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		dependencies.add(configuration.getName(),`
- line 59 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SourceContribution.java:59: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		Provider<Directory> outputDirectory = outputDirectory("source", getName());`
- line 61 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SourceContribution.java:61: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		TaskProvider<SyncAntoraSource> syncSource = tasks.register(taskName("sync", "%s", configuration.getName()),`
- line 63 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SourceContribution.java:63: `getName()` on `configuration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		configureAntora(addInputFrom(syncSource, configuration.getName()));`
- line 70 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at SourceContribution.java:70: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		task.setDescription("Syncs the %s Antora source from %s.".formatted(getName(), path));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/SyncAntoraSource.java`
- line 68 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — reviewed at SyncAntoraSource.java:68: `getOutputDirectory()` on `this` needs no rewrite (receiver is not `antlr.AntlrTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `antlr.AntlrTask.outputDirectory`
  - source: `		sync.into(getOutputDirectory());`

### `buildSrc/src/main/java/org/springframework/boot/build/architecture/ArchitectureCheck.java`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ArchitectureCheck.java:79: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 124 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — reviewed at ArchitectureCheck.java:124: `getOutputDirectory()` on `this` needs no rewrite (receiver is not `antlr.AntlrTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `antlr.AntlrTask.outputDirectory`
  - source: `			File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/architecture/ArchitecturePlugin.java`
- line 45 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at ArchitecturePlugin.java:45: `getSourceSets()` on `javaPluginExtension` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `		for (SourceSet sourceSet : javaPluginExtension.getSourceSets()) {`
- line 49 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — reviewed at ArchitecturePlugin.java:49: `getDestinationDirectory()` on `compile` needs no rewrite (receiver is not `compile.AbstractCompile`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.AbstractCompile.destinationDirectory`
  - source: `					.flatMap((compile) -> compile.getDestinationDirectory()))));`
- line 55 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — reviewed at ArchitecturePlugin.java:55: `getDestinationDirectory()` on `compile` needs no rewrite (receiver is not `compile.AbstractCompile`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.AbstractCompile.destinationDirectory`
  - source: `								.flatMap((compile) -> compile.getDestinationDirectory())))));`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ArchitecturePlugin.java:64: `getName()` on `sourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `							+ StringUtils.capitalize(sourceSet.getName() + StringUtils.capitalize(language)),`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ArchitecturePlugin.java:66: `getName()` on `sourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						task.getSourceSet().set(sourceSet.getName());`
- line 68 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at ArchitecturePlugin.java:68: `getOutput()` on `sourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `						task.getResourcesDirectory().set(sourceSet.getOutput().getResourcesDir());`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at ArchitecturePlugin.java:71: `getName()` on `sourceSet` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `								+ sourceSet.getName() + " source set.");`

### `buildSrc/src/main/java/org/springframework/boot/build/artifacts/ArtifactRelease.java`
- line 54 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at ArtifactRelease.java:54: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return forVersion(project.getVersion().toString());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationImportsTask.java`
- line 60 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — reviewed at AutoConfigurationImportsTask.java:60: `getSource()` on `this` needs no rewrite (receiver is not `javadoc.MinimalJavadocOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.MinimalJavadocOptions.source`
  - source: `		File importsFile = getSource().getSingleFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationMetadata.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at AutoConfigurationMetadata.java:64: `getName()` on `getProject()` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		this.moduleName = getProject().getName();`
- line 68 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at AutoConfigurationMetadata.java:68: `getOutput()` on `sourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `		getAutoConfigurationImports().set(new File(sourceSet.getOutput().getResourcesDir(),`
- line 70 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at AutoConfigurationMetadata.java:70: `getOutput()` on `sourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `		this.classesDirectories = sourceSet.getOutput().getClassesDirs();`
- line 71 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at AutoConfigurationMetadata.java:71: `getOutput()` on `sourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `		dependsOn(sourceSet.getOutput());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationPlugin.java`
- line 76 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at AutoConfigurationPlugin.java:76: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `				.getSourceSets()`
- line 83 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at AutoConfigurationPlugin.java:83: `getConfigurations()` on `this.project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			ConfigurationContainer configurations = this.project.getConfigurations();`
- line 114 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at AutoConfigurationPlugin.java:114: `getConfigurations()` on `this.project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			this.project.getConfigurations()`
- line 124 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — reviewed at AutoConfigurationPlugin.java:124: `getOutputFile()` on `task` needs no rewrite (receiver is not `diagnostics.ConventionReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.ConventionReportTask.outputFile`
  - source: `			task.getOutputFile()`
- line 127 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — reviewed at AutoConfigurationPlugin.java:127: `getOutputFile()` on `task` needs no rewrite (receiver is not `diagnostics.ConventionReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.ConventionReportTask.outputFile`
  - source: `				.add(AutoConfigurationPlugin.AUTO_CONFIGURATION_METADATA_CONFIGURATION_NAME, task.getOutputFile(),`
- line 133 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at AutoConfigurationPlugin.java:133: `getOutput()` on `this.main` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`
- line 141 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at AutoConfigurationPlugin.java:141: `getOutput()` on `this.main` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/CheckAutoConfigurationClasses.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckAutoConfigurationClasses.java:64: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 133 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — reviewed at CheckAutoConfigurationClasses.java:133: `getOutputDirectory()` on `this` needs no rewrite (receiver is not `antlr.AntlrTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `antlr.AntlrTask.outputDirectory`
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/CheckAutoConfigurationImports.java`
- line 48 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckAutoConfigurationImports.java:48: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 66 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — reviewed at CheckAutoConfigurationImports.java:66: `getSource()` on `this` needs no rewrite (receiver is not `javadoc.MinimalJavadocOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.MinimalJavadocOptions.source`
  - source: `		File importsFile = getSource().getSingleFile();`
- line 85 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — reviewed at CheckAutoConfigurationImports.java:85: `getOutputDirectory()` on `this` needs no rewrite (receiver is not `antlr.AntlrTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `antlr.AntlrTask.outputDirectory`
  - source: `			File sortedOutputFile = getOutputDirectory().file("sorted-" + importsFile.getName()).get().getAsFile();`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckAutoConfigurationImports.java:85: `getName()` on `importsFile` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			File sortedOutputFile = getOutputDirectory().file("sorted-" + importsFile.getName()).get().getAsFile();`
- line 91 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — reviewed at CheckAutoConfigurationImports.java:91: `getOutputDirectory()` on `this` needs no rewrite (receiver is not `antlr.AntlrTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `antlr.AntlrTask.outputDirectory`
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomExtension.java`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomExtension.java:85: `getName()` on `project` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		this.id = "%s:%s:%s".formatted(project.getGroup(), project.getName(), project.getVersion());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomExtension.java:85: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		this.id = "%s:%s:%s".formatted(project.getGroup(), project.getName(), project.getVersion());`
- line 98 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomExtension.java:98: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.filter((library) -> library.getName().equals(name))`
- line 175 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomExtension.java:175: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			this.properties.put(versionProperty, library.getVersion().getVersion());`
- line 175 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomExtension.java:175: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			this.properties.put(versionProperty, library.getVersion().getVersion());`
- line 177 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at BomExtension.java:177: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `		for (Group group : library.getGroups()) {`
- line 178 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — reviewed at BomExtension.java:178: `getModules()` on `group` needs no rewrite (receiver is not `descriptor.DeploymentDescriptor`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.DeploymentDescriptor.modules`
  - source: `			for (Module module : group.getModules()) {`
- line 189 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomExtension.java:189: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 189 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomExtension.java:189: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 189 [Cat-B]: `getClassifier` on `org.gradle.api.publish.ivy.IvyArtifact.classifier` — reviewed at BomExtension.java:189: `getClassifier()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.classifier`
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 190 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomExtension.java:190: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `		String constraint = createDependencyNotation(group.getId(), module.getName(),`
- line 190 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomExtension.java:190: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		String constraint = createDependencyNotation(group.getId(), module.getName(),`
- line 191 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomExtension.java:191: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				library.getVersion().getVersion());`
- line 191 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomExtension.java:191: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				library.getVersion().getVersion());`
- line 197 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomExtension.java:197: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `		putArtifactVersionProperty(group.getId(), bomImport, versionProperty);`
- line 198 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomExtension.java:198: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`
- line 198 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomExtension.java:198: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`
- line 198 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomExtension.java:198: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomPlugin.java`
- line 72 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at BomPlugin.java:72: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration resolvedBomConfiguration = project.getConfigurations().create("resolvedBom");`
- line 74 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomPlugin.java:74: `getName()` on `resolvedBomConfiguration` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.add(resolvedBomConfiguration.getName(), createResolvedBom.map(CreateResolvedBom::getOutputFile),`
- line 80 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at BomPlugin.java:80: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration apiEnforced = project.getConfigurations()`
- line 86 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at BomPlugin.java:86: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		project.getConfigurations()`
- line 89 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at BomPlugin.java:89: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		project.getConfigurations()`
- line 119 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — reviewed at BomPlugin.java:119: `getProperties()` on `this.bom` needs no rewrite (receiver is not `tasks.WriteProperties`, or the value is already consumed lazily/as a FileCollection); not the migrated `tasks.WriteProperties.properties`
  - source: `				this.bom.getProperties().forEach(properties::appendNode);`
- line 169 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at BomPlugin.java:169: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 170 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomPlugin.java:170: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 171 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — reviewed at BomPlugin.java:171: `getModules()` on `group` needs no rewrite (receiver is not `descriptor.DeploymentDescriptor`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.DeploymentDescriptor.modules`
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 172 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomPlugin.java:172: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 177 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — reviewed at BomPlugin.java:177: `getGroupId()` on `exclusion` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.groupId`
  - source: `							node.appendNode("groupId", exclusion.getGroupId());`
- line 178 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — reviewed at BomPlugin.java:178: `getArtifactId()` on `exclusion` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.artifactId`
  - source: `							node.appendNode("artifactId", exclusion.getArtifactId());`
- line 192 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at BomPlugin.java:192: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 193 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomPlugin.java:193: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 194 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — reviewed at BomPlugin.java:194: `getModules()` on `group` needs no rewrite (receiver is not `descriptor.DeploymentDescriptor`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.DeploymentDescriptor.modules`
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 195 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomPlugin.java:195: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 221 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at BomPlugin.java:221: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 222 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomPlugin.java:222: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 223 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — reviewed at BomPlugin.java:223: `getModules()` on `group` needs no rewrite (receiver is not `descriptor.DeploymentDescriptor`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.DeploymentDescriptor.modules`
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 224 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomPlugin.java:224: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 249 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at BomPlugin.java:249: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `				for (Group group : library.getGroups()) {`
- line 253 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomPlugin.java:253: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						plugin.appendNode("groupId", group.getId());`
- line 257 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomPlugin.java:257: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `								: library.getVersion().getVersion().toString();`
- line 257 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomPlugin.java:257: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `								: library.getVersion().getVersion().toString();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomResolver.java`
- line 83 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at BomResolver.java:83: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `			for (Group group : library.getGroups()) {`
- line 84 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — reviewed at BomResolver.java:84: `getModules()` on `group` needs no rewrite (receiver is not `descriptor.DeploymentDescriptor`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.DeploymentDescriptor.modules`
  - source: `				for (Module module : group.getModules()) {`
- line 85 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomResolver.java:85: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomResolver.java:85: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomResolver.java:85: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomResolver.java:85: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 90 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomResolver.java:90: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 90 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomResolver.java:90: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 90 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomResolver.java:90: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 97 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BomResolver.java:97: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			ResolvedLibrary resolvedLibrary = new ResolvedLibrary(library.getName(),`
- line 98 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomResolver.java:98: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					library.getVersion().getVersion().toString(), library.getVersionProperty(), managedDependencies,`
- line 98 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at BomResolver.java:98: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					library.getVersion().getVersion().toString(), library.getVersionProperty(), managedDependencies,`
- line 102 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at BomResolver.java:102: `getId()` on `bomExtension` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `		String[] idComponents = bomExtension.getId().split(":");`
- line 124 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at BomResolver.java:124: `getFile()` on `artifacts.iterator().next()` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `		return artifacts.iterator().next().getFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CheckBom.java`
- line 75 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at CheckBom.java:75: `getConfigurations()` on `getProject()` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		ConfigurationContainer configurations = getProject().getConfigurations();`
- line 108 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckBom.java:108: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			errors.add(library.getName());`
- line 136 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at CheckBom.java:136: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `			for (Group group : library.getGroups()) {`
- line 137 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — reviewed at CheckBom.java:137: `getModules()` on `group` needs no rewrite (receiver is not `descriptor.DeploymentDescriptor`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.DeploymentDescriptor.modules`
  - source: `				for (Module module : group.getModules()) {`
- line 139 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at CheckBom.java:139: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 139 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:139: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 139 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:139: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 148 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckBom.java:148: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.detachedConfiguration(this.dependencies.create(groupId + ":" + module.getName() + ":" + version))`
- line 152 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at CheckBom.java:152: `getId()` on `artifact.getModuleVersion()` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `				.map((artifact) -> artifact.getModuleVersion().getId())`
- line 153 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at CheckBom.java:153: `getModule()` on `id` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `				.map((id) -> id.getGroup() + ":" + id.getModule().getName())`
- line 153 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckBom.java:153: `getName()` on `id.getModule()` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.map((id) -> id.getGroup() + ":" + id.getModule().getName())`
- line 157 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — reviewed at CheckBom.java:157: `getGroupId()` on `exclusion` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.groupId`
  - source: `				.map((exclusion) -> exclusion.getGroupId() + ":" + exclusion.getArtifactId())`
- line 157 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — reviewed at CheckBom.java:157: `getArtifactId()` on `exclusion` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.artifactId`
  - source: `				.map((exclusion) -> exclusion.getGroupId() + ":" + exclusion.getArtifactId())`
- line 175 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckBom.java:175: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				errors.add("Unnecessary exclusions on " + groupId + ":" + module.getName() + ": " + exclusions);`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:186: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			ArtifactVersion currentVersion = new DefaultArtifactVersion(library.getVersion().getVersion().toString());`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:186: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			ArtifactVersion currentVersion = new DefaultArtifactVersion(library.getVersion().getVersion().toString());`
- line 188 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:188: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				if (prohibited.isProhibited(library.getVersion().getVersion().toString())) {`
- line 188 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:188: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				if (prohibited.isProhibited(library.getVersion().getVersion().toString())) {`
- line 235 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:235: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				if (!alignedVersion.equals(library.getVersion().getVersion().toString())) {`
- line 235 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:235: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				if (!alignedVersion.equals(library.getVersion().getVersion().toString())) {`
- line 236 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:236: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					errors.add("Version " + library.getVersion().getVersion() + " is misaligned. It should be "`
- line 236 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:236: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					errors.add("Version " + library.getVersion().getVersion() + " is misaligned. It should be "`
- line 273 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckBom.java:273: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.filter((candidate) -> candidate.name().equals(library.getName()))`
- line 276 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckBom.java:276: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				throw new RuntimeException("Library '%s' not found in resolved bom".formatted(library.getName()));`
- line 299 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:299: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					.resolveMavenBom(alignsWithBom.getCoordinates() + ":" + library.getVersion().getVersion());`
- line 299 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at CheckBom.java:299: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					.resolveMavenBom(alignsWithBom.getCoordinates() + ":" + library.getVersion().getVersion());`
- line 393 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at CheckBom.java:393: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `			for (Group group : library.getGroups()) {`
- line 395 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at CheckBom.java:395: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `					if (importedBom.name().equals(bom.id().artifactId()) && group.getId().equals(bom.id().groupId())) {`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CheckLinks.java`
- line 60 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — reviewed at CheckLinks.java:60: `getLinks()` on `library` needs no rewrite (receiver is not `javadoc.Groovydoc`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.Groovydoc.links`
  - source: `			library.getLinks().forEach((name, links) -> links.forEach((link) -> {`
- line 65 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckLinks.java:65: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					System.out.printf("[%3d] %s - %s (%s)%n", response.getStatusCode().value(), library.getName(), name,`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CreateResolvedBom.java`
- line 45 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at CreateResolvedBom.java:45: `getConfigurations()` on `getProject()` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		this.bomResolver = new BomResolver(getProject().getConfigurations(), getProject().getDependencies());`
- line 46 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CreateResolvedBom.java:46: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		getOutputFile().convention(getProject().getLayout().getBuildDirectory().file(getName() + "/resolved-bom.json"));`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/Library.java`
- line 172 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — reviewed at Library.java:172: `getLinks()` on `this` needs no rewrite (receiver is not `javadoc.Groovydoc`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.Groovydoc.links`
  - source: `	public Map<String, List<Link>> getLinks() {`
- line 182 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at Library.java:182: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			throw new IllegalStateException("Expected a single '%s' link for %s".formatted(name, getName()));`
- line 435 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at Library.java:435: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			Configuration alignmentConfiguration = project.getConfigurations()`
- line 506 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — reviewed at Library.java:506: `getModules()` on `group` needs no rewrite (receiver is not `descriptor.DeploymentDescriptor`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.DeploymentDescriptor.modules`
  - source: `					for (Module module : group.getModules()) {`
- line 507 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at Library.java:507: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						String version = versions.get(group.getId() + ":" + module.getName());`
- line 507 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at Library.java:507: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						String version = versions.get(group.getId() + ":" + module.getName());`
- line 513 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at Library.java:513: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						String version = versions.get(group.getId() + ":" + plugin);`
- line 530 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at Library.java:530: `getModule()` on `dependency.getFrom()` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `				versions.put(dependency.getFrom().getModuleVersion().getModule().toString(),`
- line 531 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at Library.java:531: `getVersion()` on `dependency.getFrom().getModuleVersion()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						dependency.getFrom().getModuleVersion().getVersion());`
- line 540 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at Library.java:540: `getVersion()` on `fromLibrary` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					.of(this.project.getDependencies().create(this.from + ":" + fromLibrary.getVersion().getVersion()));`
- line 540 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at Library.java:540: `getVersion()` on `fromLibrary` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `					.of(this.project.getDependencies().create(this.from + ":" + fromLibrary.getVersion().getVersion()));`
- line 554 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at Library.java:554: `getGroups()` on `library` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `				for (Group group : library.getGroups()) {`
- line 555 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — reviewed at Library.java:555: `getModules()` on `group` needs no rewrite (receiver is not `descriptor.DeploymentDescriptor`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.DeploymentDescriptor.modules`
  - source: `					for (Module module : group.getModules()) {`
- line 556 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at Library.java:556: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						if (this.from.equals(group.getId() + ":" + module.getName())) {`
- line 556 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at Library.java:556: `getName()` on `module` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						if (this.from.equals(group.getId() + ":" + module.getName())) {`
- line 570 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at Library.java:570: `getName()` on `candidate` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.filter((candidate) -> this.managedBy.equals(candidate.getName()))`
- line 579 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at Library.java:579: `getGroups()` on `manager` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `			return manager.getGroups()`
- line 584 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at Library.java:584: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 584 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at Library.java:584: `getVersion()` on `manager` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 584 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at Library.java:584: `getVersion()` on `manager` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 662 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at Library.java:662: `getName()` on `candidate` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.filter((candidate) -> this.managedBy.equals(candidate.getName()))`
- line 668 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — reviewed at Library.java:668: `getGroups()` on `manager` needs no rewrite (receiver is not `javadoc.StandardJavadocDocletOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.StandardJavadocDocletOptions.groups`
  - source: `			return manager.getGroups()`
- line 673 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at Library.java:673: `getId()` on `group` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 673 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at Library.java:673: `getVersion()` on `manager` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 673 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at Library.java:673: `getVersion()` on `manager` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 723 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at Library.java:723: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			return url(library.getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/InteractiveUpgradeResolver.java`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at InteractiveUpgradeResolver.java:55: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			librariesByName.put(library.getName(), library);`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at InteractiveUpgradeResolver.java:85: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			if (alignedVersion.equals(library.getVersion().getVersion())) {`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at InteractiveUpgradeResolver.java:85: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			if (alignedVersion.equals(library.getVersion().getVersion())) {`
- line 89 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at InteractiveUpgradeResolver.java:89: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return new VersionOption(library.getVersion().getVersion());`
- line 89 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at InteractiveUpgradeResolver.java:89: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return new VersionOption(library.getVersion().getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/MavenMetadataVersionResolver.java`
- line 136 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenMetadataVersionResolver.java:136: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				.formatted(repository.getName(), repository.getUrl().get(), credentials));`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/MoveToSnapshots.java`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MoveToSnapshots.java:55: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			String name = repository.getName();`
- line 97 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MoveToSnapshots.java:97: `getVersion()` on `release` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						.filter((release) -> dependencyVersion.isSnapshotFor(release.getVersion()))`
- line 100 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MoveToSnapshots.java:100: `getVersion()` on `versionOption` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						return new VersionOption.SnapshotVersionOption(versionOption.getVersion(),`
- line 101 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MoveToSnapshots.java:101: `getVersion()` on `matches.get(0)` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `								matches.get(0).getVersion());`
- line 106 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MoveToSnapshots.java:106: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `							library.getName(), milestone.getDueOn());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/UpgradeBom.java`
- line 52 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at UpgradeBom.java:52: `getName()` on `repository` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			String name = repository.getName();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/UpgradeDependencies.java`
- line 185 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — reviewed at UpgradeDependencies.java:185: `getTitle()` on `existingUpgradeIssue` needs no rewrite (receiver is not `javadoc.Javadoc`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.Javadoc.title`
  - source: `		return " (supersedes #" + existingUpgradeIssue.getNumber() + " " + existingUpgradeIssue.getTitle() + ")";`
- line 217 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at UpgradeDependencies.java:217: `getName()` on `milestone` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.filter((milestone) -> milestone.getName().equals(getMilestone().get()))`
- line 226 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at UpgradeDependencies.java:226: `getName()` on `upgrade.toRelease()` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		String toMatch = "Upgrade to " + upgrade.toRelease().getName();`
- line 228 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — reviewed at UpgradeDependencies.java:228: `getTitle()` on `existingUpgradeIssue` needs no rewrite (receiver is not `javadoc.Javadoc`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.Javadoc.title`
  - source: `			String title = existingUpgradeIssue.getTitle();`
- line 284 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at UpgradeDependencies.java:284: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return upgradePolicy.test(candidate, library.getVersion().getVersion());`
- line 284 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at UpgradeDependencies.java:284: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return upgradePolicy.test(candidate, library.getVersion().getVersion());`
- line 288 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at UpgradeDependencies.java:288: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return library.getVersion().getVersion().isUpgrade(candidate, this.movingToSnapshots);`
- line 288 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at UpgradeDependencies.java:288: `getVersion()` on `library` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return library.getVersion().getVersion().isUpgrade(candidate, this.movingToSnapshots);`
- line 311 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at UpgradeDependencies.java:311: `getName()` on `library` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		return libraryPredicate.test(library.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForConflicts.java`
- line 81 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckClasspathForConflicts.java:81: `getName()` on `entry` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `							classpathContents.add(entry.getName(), file.getAbsolutePath());`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForProhibitedDependencies.java`
- line 69 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at CheckClasspathForProhibitedDependencies.java:69: `getId()` on `artifact.getModuleVersion()` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `			.map((artifact) -> artifact.getModuleVersion().getId())`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckClasspathForProhibitedDependencies.java:71: `getName()` on `id` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.map((id) -> id.getGroup() + ":" + id.getName())`
- line 88 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckClasspathForProhibitedDependencies.java:88: `getName()` on `id` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		return id.getGroup().equals("org.slf4j") && id.getName().equals("jcl-over-slf4j");`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForUnconstrainedDirectDependencies.java`
- line 62 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at CheckClasspathForUnconstrainedDirectDependencies.java:62: `getModule()` on `selector` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `			.map((selector) -> selector.getGroup() + ":" + selector.getModule())`
- line 70 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at CheckClasspathForUnconstrainedDirectDependencies.java:70: `getModule()` on `selector` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `			.map((selector) -> selector.getGroup() + ":" + selector.getModule())`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForUnnecessaryExclusions.java`
- line 72 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at CheckClasspathForUnnecessaryExclusions.java:72: `getConfigurations()` on `getProject()` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		this.configurations = getProject().getConfigurations();`
- line 159 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckClasspathForUnnecessaryExclusions.java:159: `getName()` on `dependency` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		return dependency.getGroup() + ":" + dependency.getName();`
- line 163 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at CheckClasspathForUnnecessaryExclusions.java:163: `getModule()` on `rule` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `		return rule.getGroup() + ":" + rule.getModule();`
- line 167 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at CheckClasspathForUnnecessaryExclusions.java:167: `getModule()` on `identifier` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `		return identifier.getGroup() + ":" + identifier.getModule();`

### `buildSrc/src/main/java/org/springframework/boot/build/cli/HomebrewFormula.java`
- line 63 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — reviewed at HomebrewFormula.java:63: `getProperties()` on `this` needs no rewrite (receiver is not `tasks.WriteProperties`, or the value is already consumed lazily/as a FileCollection); not the migrated `tasks.WriteProperties.properties`
  - source: `		MapProperty<String, Object> properties = getProperties();`
- line 66 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at HomebrewFormula.java:66: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		getProperties().put("version", project.getVersion().toString());`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/CheckAdditionalSpringConfigurationMetadata.java`
- line 54 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — reviewed at CheckAdditionalSpringConfigurationMetadata.java:54: `getSource()` on `super` needs no rewrite (receiver is not `javadoc.MinimalJavadocOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.MinimalJavadocOptions.source`
  - source: `		return super.getSource();`
- line 59 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — reviewed at CheckAdditionalSpringConfigurationMetadata.java:59: `getSource()` on `this` needs no rewrite (receiver is not `javadoc.MinimalJavadocOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.MinimalJavadocOptions.source`
  - source: `		ConfigurationPropertiesAnalyzer analyzer = new ConfigurationPropertiesAnalyzer(getSource().getFiles());`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/CheckAggregatedSpringConfigurationMetadata.java`
- line 82 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — reviewed at CheckAggregatedSpringConfigurationMetadata.java:82: `getDeprecation()` on `deprecated` needs no rewrite (receiver is not `compile.CompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.CompileOptions.deprecation`
  - source: `				String replacement = deprecated.getDeprecation().replacement();`
- line 111 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckAggregatedSpringConfigurationMetadata.java:111: `getName()` on `property` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					.map((property) -> "\t" + property.getName() + " (replacement "`
- line 112 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — reviewed at CheckAggregatedSpringConfigurationMetadata.java:112: `getDeprecation()` on `property` needs no rewrite (receiver is not `compile.CompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.CompileOptions.deprecation`
  - source: `							+ property.getDeprecation().replacement() + ")")`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/ConfigurationMetadataPlugin.java`
- line 61 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at ConfigurationMetadataPlugin.java:61: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			.getSourceSets()`
- line 81 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at ConfigurationMetadataPlugin.java:81: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		project.getConfigurations()`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/ConfigurationPropertiesPlugin.java`
- line 85 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at ConfigurationPropertiesPlugin.java:85: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration annotationProcessors = project.getConfigurations()`
- line 95 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at ConfigurationPropertiesPlugin.java:95: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			.getSourceSets()`
- line 105 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at ConfigurationPropertiesPlugin.java:105: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			.getSourceSets()`
- line 107 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at ConfigurationPropertiesPlugin.java:107: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		project.getConfigurations()`
- line 119 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — reviewed at ConfigurationPropertiesPlugin.java:119: `getDestinationDirectory()` on `this` needs no rewrite (receiver is not `compile.AbstractCompile`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.AbstractCompile.destinationDirectory`
  - source: `						.getDestinationDirectory()`
- line 135 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at ConfigurationPropertiesPlugin.java:135: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `			.getSourceSets()`
- line 138 [Cat-B]: `getCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — reviewed at ConfigurationPropertiesPlugin.java:138: `getCompilerArgs()` on `this` needs no rewrite (receiver is not `compile.CompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.CompileOptions.compilerArgs`
  - source: `			.getCompilerArgs()`
- line 155 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at ConfigurationPropertiesPlugin.java:155: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `				.getSourceSets()`
- line 175 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at ConfigurationPropertiesPlugin.java:175: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `				.getSourceSets()`
- line 179 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — reviewed at ConfigurationPropertiesPlugin.java:179: `getDestinationDirectory()` on `javaCompile` needs no rewrite (receiver is not `compile.AbstractCompile`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.AbstractCompile.destinationDirectory`
  - source: `				.flatMap((javaCompile) -> javaCompile.getDestinationDirectory()`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/Snippets.java`
- line 127 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — reviewed at Snippets.java:127: `getDeprecation()` on `property` needs no rewrite (receiver is not `compile.CompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.CompileOptions.deprecation`
  - source: `		Deprecation deprecation = property.getDeprecation();`
- line 137 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — reviewed at Snippets.java:137: `getTitle()` on `snippet` needs no rewrite (receiver is not `javadoc.Javadoc`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.Javadoc.title`
  - source: `			asciidoc.appendln("== ", ((this.deprecated) ? "Deprecated " : "") + snippet.getTitle());`

### `buildSrc/src/main/java/org/springframework/boot/build/devtools/DocumentDevtoolsPropertyDefaults.java`
- line 99 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — reviewed at DocumentDevtoolsPropertyDefaults.java:99: `getOutputFile()` on `this` needs no rewrite (receiver is not `diagnostics.ConventionReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.ConventionReportTask.outputFile`
  - source: `		try (PrintWriter writer = new PrintWriter(new FileWriter(getOutputFile().getAsFile().get()))) {`

### `buildSrc/src/main/java/org/springframework/boot/build/docs/ApplicationRunner.java`
- line 107 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at ApplicationRunner.java:107: `getOutput()` on `this` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `		File outputFile = getOutput().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/docs/DocumentVersionProperties.java`
- line 68 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — reviewed at DocumentVersionProperties.java:68: `getOutputFile()` on `this` needs no rewrite (receiver is not `diagnostics.ConventionReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.ConventionReportTask.outputFile`
  - source: `		File outputFile = getOutputFile().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/DocumentPluginGoals.java`
- line 75 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — reviewed at DocumentPluginGoals.java:75: `getDescription()` on `mojo` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.description`
  - source: `				writer.printf("| %s%n", mojo.getDescription());`
- line 88 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — reviewed at DocumentPluginGoals.java:88: `getGroupId()` on `plugin` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.groupId`
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 88 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — reviewed at DocumentPluginGoals.java:88: `getArtifactId()` on `plugin` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.artifactId`
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 88 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at DocumentPluginGoals.java:88: `getVersion()` on `plugin` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 90 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — reviewed at DocumentPluginGoals.java:90: `getDescription()` on `mojo` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.description`
  - source: `			writer.println(mojo.getDescription());`
- line 91 [Cat-B]: `getParameters` on `org.gradle.api.tasks.compile.GroovyCompileOptions.parameters` — reviewed at DocumentPluginGoals.java:91: `getParameters()` on `mojo` needs no rewrite (receiver is not `compile.GroovyCompileOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `compile.GroovyCompileOptions.parameters`
  - source: `			List<Parameter> parameters = mojo.getParameters().stream().filter(Parameter::isEditable).toList();`
- line 140 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at DocumentPluginGoals.java:140: `getName()` on `parameter` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			String name = parameter.getName();`
- line 142 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at DocumentPluginGoals.java:142: `getType()` on `parameter` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `			writer.printf("| `%s`%n", typeNameToJavadocLink(shortTypeName(parameter.getType()), parameter.getType()));`
- line 142 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at DocumentPluginGoals.java:142: `getType()` on `parameter` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `			writer.printf("| `%s`%n", typeNameToJavadocLink(shortTypeName(parameter.getType()), parameter.getType()));`
- line 157 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at DocumentPluginGoals.java:157: `getName()` on `parameter` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			String name = parameter.getName();`
- line 162 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — reviewed at DocumentPluginGoals.java:162: `getDescription()` on `parameter` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.description`
  - source: `			writer.println(parameter.getDescription());`
- line 168 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — reviewed at DocumentPluginGoals.java:168: `getType()` on `parameter` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.type`
  - source: `			writeDetail(writer, "Type", typeNameToJavadocLink(parameter.getType()));`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/MavenExec.java`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenExec.java:68: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			Path logFile = Files.createTempFile(getName(), ".log");`
- line 88 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenExec.java:88: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration existing = project.getConfigurations().findByName("maven");`
- line 92 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenExec.java:92: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		return project.getConfigurations().create("maven", (maven) -> {`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/MavenPluginPlugin.java`
- line 135 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenPluginPlugin.java:135: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `						project.getConfigurations().getByName(OptionalDependenciesPlugin.OPTIONAL_CONFIGURATION_NAME),`
- line 165 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenPluginPlugin.java:165: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration repositoryContents = project.getConfigurations().create("repositoryContents");`
- line 167 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenPluginPlugin.java:167: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `				project.getConfigurations().getByName(JavaPlugin.RUNTIME_CLASSPATH_CONFIGURATION_NAME),`
- line 168 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenPluginPlugin.java:168: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `				project.getConfigurations().getByName("mavenRepository"));`
- line 200 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenPluginPlugin.java:200: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		copySpec.from(project.getConfigurations().getByName(MavenRepositoryPlugin.MAVEN_REPOSITORY_CONFIGURATION_NAME));`
- line 270 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at MavenPluginPlugin.java:270: `getSourceSets()` on `...getByType(JavaPluginExtension.class)` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `		SourceSetContainer sourceSets = project.getExtensions().getByType(JavaPluginExtension.class).getSourceSets();`
- line 293 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at MavenPluginPlugin.java:293: `getOutput()` on `sourceSet` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `			task.from(sourceSet.getOutput().getClassesDirs(), (sync) -> sync.into("target/classes"));`
- line 295 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MavenPluginPlugin.java:295: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			task.getInputs().property("version", project.getVersion());`
- line 337 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MavenPluginPlugin.java:337: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return input.replace("{{version}}", project.getVersion().toString());`
- line 342 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at MavenPluginPlugin.java:342: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `			task.setResolvedBoms(project.getConfigurations().create("versionProperties"));`
- line 382 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at MavenPluginPlugin.java:382: `getFile()` on `edit` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `			Path relativePath = output.toPath().relativize(edit.getFile().toPath());`
- line 435 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at MavenPluginPlugin.java:435: `getId()` on `context.getDetails()` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `				ModuleVersionIdentifier id = context.getDetails().getId();`
- line 436 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenPluginPlugin.java:436: `getName()` on `id` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				files.addFile(id.getName() + "-" + id.getVersion() + ".pom");`
- line 436 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MavenPluginPlugin.java:436: `getVersion()` on `id` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `				files.addFile(id.getName() + "-" + id.getVersion() + ".pom");`
- line 461 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — reviewed at MavenPluginPlugin.java:461: `getId()` on `result` needs no rewrite (receiver is not `devel.PluginDeclaration`, or the value is already consumed lazily/as a FileCollection); not the migrated `devel.PluginDeclaration.id`
  - source: `				if (result.getId().getComponentIdentifier() instanceof ModuleComponentIdentifier identifier) {`
- line 462 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at MavenPluginPlugin.java:462: `getFile()` on `result` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `					String fileName = result.getFile()`
- line 463 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at MavenPluginPlugin.java:463: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `						.getName()`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MavenPluginPlugin.java:464: `getVersion()` on `identifier` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MavenPluginPlugin.java:464: `getVersion()` on `identifier` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MavenPluginPlugin.java:464: `getVersion()` on `identifier` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 466 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — reviewed at MavenPluginPlugin.java:466: `getModule()` on `identifier` needs no rewrite (receiver is not `ivy.IvyPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyPublication.module`
  - source: `						.dir(identifier.getGroup().replace('.', '/') + "/" + identifier.getModule() + "/"`
- line 467 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at MavenPluginPlugin.java:467: `getVersion()` on `identifier` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `								+ identifier.getVersion() + "/" + fileName)`
- line 472 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — reviewed at MavenPluginPlugin.java:472: `getFile()` on `result` needs no rewrite (receiver is not `publish.PublicationArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `publish.PublicationArtifact.file`
  - source: `						Files.copy(result.getFile().toPath(), repositoryLocation.toPath(),`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/PrepareMavenBinaries.java`
- line 53 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at PrepareMavenBinaries.java:53: `getConfigurations()` on `getProject()` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		ConfigurationContainer configurations = getProject().getConfigurations();`

### `buildSrc/src/main/java/org/springframework/boot/build/optional/OptionalDependenciesPlugin.java`
- line 43 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at OptionalDependenciesPlugin.java:43: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		Configuration optional = project.getConfigurations().create("optional");`
- line 49 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — reviewed at OptionalDependenciesPlugin.java:49: `getSourceSets()` on `this` needs no rewrite (receiver is not `quality.CodeQualityExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `quality.CodeQualityExtension.sourceSets`
  - source: `				.getSourceSets();`
- line 51 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at OptionalDependenciesPlugin.java:51: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `				project.getConfigurations()`
- line 54 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at OptionalDependenciesPlugin.java:54: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `				project.getConfigurations()`

### `buildSrc/src/main/java/org/springframework/boot/build/properties/BuildProperties.java`
- line 30 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at BuildProperties.java:30: `getName()` on `BuildProperties.class` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `	private static final String PROPERTY_NAME = BuildProperties.class.getName();`

### `buildSrc/src/main/java/org/springframework/boot/build/springframework/CheckFactoriesFile.java`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at CheckFactoriesFile.java:66: `getName()` on `this` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 95 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — reviewed at CheckFactoriesFile.java:95: `getSource()` on `this` needs no rewrite (receiver is not `javadoc.MinimalJavadocOptions`, or the value is already consumed lazily/as a FileCollection); not the migrated `javadoc.MinimalJavadocOptions.source`
  - source: `		getSource().forEach(this::check);`
- line 112 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — reviewed at CheckFactoriesFile.java:112: `getOutputDirectory()` on `this` needs no rewrite (receiver is not `antlr.AntlrTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `antlr.AntlrTask.outputDirectory`
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/starters/DocumentStarters.java`
- line 56 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at DocumentStarters.java:56: `getConfigurations()` on `getProject()` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		this.starters = getProject().getConfigurations().create("starters");`
- line 61 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — reviewed at DocumentStarters.java:61: `getPath()` on `project` needs no rewrite (receiver is not `descriptor.EarModule`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.EarModule.path`
  - source: `					dependency.put("path", project.getPath());`

### `buildSrc/src/main/java/org/springframework/boot/build/starters/StarterPlugin.java`
- line 57 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — reviewed at StarterPlugin.java:57: `getConfigurations()` on `project` needs no rewrite (receiver is not `diagnostics.AbstractDependencyReportTask`, or the value is already consumed lazily/as a FileCollection); not the migrated `diagnostics.AbstractDependencyReportTask.configurations`
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at StarterPlugin.java:79: `getName()` on `classpath` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForConflicts"),`
- line 86 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at StarterPlugin.java:86: `getName()` on `classpath` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForUnnecessaryExclusions"),`
- line 94 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at StarterPlugin.java:94: `getName()` on `classpath` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForUnconstrainedDirectDependencies"),`

### `buildSrc/src/main/java/org/springframework/boot/build/testing/TestResultsOverview.java`
- line 67 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — reviewed at TestResultsOverview.java:67: `getPath()` on `task` needs no rewrite (receiver is not `descriptor.EarModule`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.EarModule.path`
  - source: `				System.err.println(task.getPath());`
- line 69 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at TestResultsOverview.java:69: `getName()` on `failure.descriptor` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `					.println("    " + failure.descriptor.getClassName() + " > " + failure.descriptor.getName()));`
- line 86 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at TestResultsOverview.java:86: `getName()` on `this.descriptor` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				comparison = this.descriptor.getName().compareTo(other.descriptor.getName());`
- line 86 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — reviewed at TestResultsOverview.java:86: `getName()` on `this.descriptor` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.name`
  - source: `				comparison = this.descriptor.getName().compareTo(other.descriptor.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/toolchain/ToolchainExtension.java`
- line 41 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at ToolchainExtension.java:41: `getVersion()` on `systemRequirements.getJava()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			.convention(project.provider(() -> JavaLanguageVersion.of(systemRequirements.getJava().getVersion())));`

### `buildSrc/src/main/java/org/springframework/boot/build/toolchain/ToolchainPlugin.java`
- line 40 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — reviewed at ToolchainPlugin.java:40: `getJavaVersion()` on `toolchain` needs no rewrite (receiver is not `tasks.JavaExec`, or the value is already consumed lazily/as a FileCollection); not the migrated `tasks.JavaExec.javaVersion`
  - source: `		JavaLanguageVersion toolchainVersion = toolchain.getJavaVersion();`
- line 47 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — reviewed at ToolchainPlugin.java:47: `getJavaVersion()` on `toolchain` needs no rewrite (receiver is not `tasks.JavaExec`, or the value is already consumed lazily/as a FileCollection); not the migrated `tasks.JavaExec.javaVersion`
  - source: `		if (!isJavaVersionSupported(toolchain, toolchain.getJavaVersion())) {`
- line 51 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — reviewed at ToolchainPlugin.java:51: `getJavaVersion()` on `toolchain` needs no rewrite (receiver is not `tasks.JavaExec`, or the value is already consumed lazily/as a FileCollection); not the migrated `tasks.JavaExec.javaVersion`
  - source: `			configureTestToolchain(project, toolchain.getJavaVersion());`

### `gradle/plugins/cycle-detection-plugin/src/main/java/org/springframework/boot/build/cycledetection/CycleDetectionPlugin.java`
- line 91 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — reviewed at CycleDetectionPlugin.java:91: `getPath()` on `project1` needs no rewrite (receiver is not `descriptor.EarModule`, or the value is already consumed lazily/as a FileCollection); not the migrated `descriptor.EarModule.path`
  - source: `		Matcher matcher = layerPattern.matcher(project1.getPath());`

### `system-test/spring-boot-image-system-tests/build.gradle`
- line 41 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at build.gradle:41: `getVersion()` on `project` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		systemProperty "springBootVersion", project.getVersion()`

### `test-support/spring-boot-gradle-test-support/src/main/java/org/springframework/boot/testsupport/gradle/testkit/GradleBuild.java`
- line 100 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — reviewed at GradleBuild.java:100: `getExtension()` on `this.dsl` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.extension`
  - source: `		this.script = script.endsWith(this.dsl.getExtension()) ? script : script + this.dsl.getExtension();`
- line 100 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — reviewed at GradleBuild.java:100: `getExtension()` on `this.dsl` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.extension`
  - source: `		this.script = script.endsWith(this.dsl.getExtension()) ? script : script + this.dsl.getExtension();`
- line 150 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — reviewed at GradleBuild.java:150: `getOutput()` on `result` needs no rewrite (receiver is not `plugins.JacocoTaskExtension`, or the value is already consumed lazily/as a FileCollection); not the migrated `plugins.JacocoTaskExtension.output`
  - source: `				String buildOutput = result.getOutput();`
- line 175 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — reviewed at GradleBuild.java:175: `getExtension()` on `this.dsl` needs no rewrite (receiver is not `ivy.IvyArtifact`, or the value is already consumed lazily/as a FileCollection); not the migrated `ivy.IvyArtifact.extension`
  - source: `		copyTransformedScript(this.script, new File(this.projectDir, "build" + this.dsl.getExtension()));`

### `test-support/spring-boot-gradle-test-support/src/main/java/org/springframework/boot/testsupport/gradle/testkit/GradleVersions.java`
- line 40 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at GradleVersions.java:40: `getVersion()` on `GradleVersion.current()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `			return Arrays.asList("9.0.0", GradleVersion.current().getVersion());`
- line 42 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — reviewed at GradleVersions.java:42: `getVersion()` on `GradleVersion.current()` needs no rewrite (receiver is not `maven.MavenPublication`, or the value is already consumed lazily/as a FileCollection); not the migrated `maven.MavenPublication.version`
  - source: `		return Arrays.asList("8.14.3", "9.0.0", GradleVersion.current().getVersion());`

