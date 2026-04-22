# Migration Notes

Deferred hits logged by `apply_migrations.py`. For each entry, look the class and property up in `migration-reference/migration-data.json`, apply the rule from `migration-reference/MIGRATION_RULES.md`, then remove the entry from this file.

## apply_migrations.py deferrals

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/dsl/SpringBootExtension.java`
- line 93 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			bootBuildInfo.configure((buildInfo) -> buildInfo.getProperties()`
- line 98 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.getSourceSets()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ApplicationPluginAction.java`
- line 57 [Cat-B]: `getApplicationName` on `org.gradle.api.plugins.JavaApplication.applicationName` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.convention((project.provider(() -> javaApplication.getApplicationName() + "-boot")));`
- line 76 [Cat-B]: `getApplicationDefaultJvmArgs` on `org.gradle.api.plugins.JavaApplication.applicationDefaultJvmArgs` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					(bootRun) -> bootRun.getJvmArguments().convention(javaApplication.getApplicationDefaultJvmArgs()));`
- line 87 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getConfigurations().all((configuration) -> {`
- line 88 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			if ("bootArchives".equals(configuration.getName())) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/CyclonedxPluginAction.java`
- line 73 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			SourceSet main = javaPluginExtension.getSourceSets().getByName(SourceSet.MAIN_SOURCE_SET_NAME);`
- line 77 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						(cycloneDxTask) -> cycloneDxTask.getJsonOutput().map((file) -> file.getAsFile().getName()));`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						(spec) -> spec.include((element) -> element.getName().equals(sbomFileName.get()))`
- line 114 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.map((cycloneDxTask) -> "META-INF/sbom/" + cycloneDxTask.getJsonOutput().get().getAsFile().getName());`
- line 124 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			if (task.getName().equals(name)) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/JavaPluginAction.java`
- line 119 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							.getOutput();`
- line 131 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						resolveMainClassName.getOutputFile()`
- line 144 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							return project.files(sourceSets.getByName(SourceSet.TEST_SOURCE_SET_NAME).getOutput(),`
- line 145 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `									sourceSets.getByName(SourceSet.MAIN_SOURCE_SET_NAME).getOutput());`
- line 148 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						resolveMainClassName.getOutputFile()`
- line 163 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		SourceSet mainSourceSet = javaPluginExtension(project).getSourceSets()`
- line 165 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 167 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 169 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 171 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 184 [Cat-B]: `getMainClass` on `org.gradle.process.JavaExecSpec.mainClass` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			bootJar.getMainClass()`
- line 207 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			SourceSet mainSourceSet = javaPluginExtension(project).getSourceSets()`
- line 223 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			SourceSet testSourceSet = javaPluginExtension(project).getSourceSets()`
- line 252 [Cat-B]: `getEncoding` on `org.gradle.api.tasks.WriteProperties.encoding` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		if (compile.getOptions().getEncoding() == null) {`
- line 253 [Cat-A]: `setEncoding` on `org.gradle.api.tasks.WriteProperties.encoding` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			compile.getOptions().setEncoding("UTF-8");`
- line 259 [Cat-B]: `getCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			List<String> compilerArgs = compile.getOptions().getCompilerArgs();`
- line 276 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.getSourceSets();`
- line 278 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.filter((candidate) -> candidate.getCompileJavaTaskName().equals(compile.getName()))`
- line 286 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 288 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 305 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 309 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 316 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 320 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 323 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration testImplementation = project.getConfigurations()`
- line 361 [Cat-B]: `getAnnotationProcessorPath` on `org.gradle.api.tasks.compile.CompileOptions.annotationProcessorPath` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			Set<File> files = (compile.getOptions().getAnnotationProcessorPath() != null)`
- line 362 [Cat-B]: `getAnnotationProcessorPath` on `org.gradle.api.tasks.compile.CompileOptions.annotationProcessorPath` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					? compile.getOptions().getAnnotationProcessorPath().getFiles() : compile.getClasspath().getFiles();`
- line 362 [Cat-B]: `getClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					? compile.getOptions().getAnnotationProcessorPath().getFiles() : compile.getClasspath().getFiles();`
- line 370 [Cat-B]: `getCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.getCompilerArgs()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/NativeImagePluginAction.java`
- line 56 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 70 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration nativeImageClasspath = project.getConfigurations().getByName("nativeImageClasspath");`
- line 81 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return !SpringBootPlugin.DEVELOPMENT_ONLY_CONFIGURATION_NAME.equals(configuration.getName())`
- line 82 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				&& !SpringBootPlugin.TEST_AND_DEVELOPMENT_ONLY_CONFIGURATION_NAME.equals(configuration.getName());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ProtobufPluginAction.java`
- line 67 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getConfigurations()`
- line 106 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		if ("null".equals(details.getRequested().getVersion())) {`
- line 136 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return target().group().equals(requested.getGroup()) && target().module().equals(requested.getName());`
- line 140 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return project.getConfigurations()`
- line 150 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.filter((id) -> id.getGroup().equals(source.group()) && id.getModule().equals(source.module()))`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ResolveMainClassName.java`
- line 89 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		setClasspath((Object) classpath);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SinglePublishedArtifact.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.currentArtifact = this.handler.add(this.configuration.getName(), artifact);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SpringBootAotPlugin.java`
- line 82 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 96 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 98 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			existingSourceSet.setRuntimeClasspath(existingSourceSet.getRuntimeClasspath().plus(sourceSet.getOutput()));`
- line 99 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			project.getConfigurations()`
- line 125 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 125 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 126 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration compileClasspath = project.getConfigurations()`
- line 131 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.dir("generated/" + aotSourceSet.getName() + "Resources");`
- line 137 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `				task.setClasspath(aotClasspath);`
- line 150 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.set(project.getLayout().getBuildDirectory().dir("generated/" + sourceSet.getName() + "Sources"));`
- line 153 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.set(project.getLayout().getBuildDirectory().dir("generated/" + sourceSet.getName() + "Classes"));`
- line 168 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration base = project.getConfigurations()`
- line 170 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return project.getConfigurations().create(taskName + "Classpath", (classpath) -> {`
- line 193 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.filter((configuration) -> !developmentOnlyConfigurationNames.contains(configuration.getName()));`
- line 208 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration compileClasspath = project.getConfigurations()`
- line 213 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.dir("generated/" + aotTestSourceSet.getName() + "Resources");`
- line 217 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `				task.setClasspath(aotClasspath);`
- line 218 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				task.setClasspathRoots(testSourceSet.getOutput());`
- line 222 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 222 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 223 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(testSourceSet.getOutput()));`
- line 223 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(testSourceSet.getOutput()));`
- line 249 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 250 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration compileClasspath = project.getConfigurations()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SpringBootPlugin.java`
- line 139 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration bootArchives = project.getConfigurations().create(BOOT_ARCHIVES_CONFIGURATION_NAME);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/WarPluginAction.java`
- line 73 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 75 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 77 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 82 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 102 [Cat-B]: `getMainClass` on `org.gradle.process.JavaExecSpec.mainClass` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				bootWar.getMainClass()`
- line 113 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/aot/AbstractAot.java`
- line 109 [Cat-B]: `getArgs` on `org.gradle.api.tasks.AbstractExecTask.args` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		args.addAll(super.getArgs());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/aot/ProcessAot.java`
- line 54 [Cat-A]: `setArgs` on `org.gradle.api.tasks.AbstractExecTask.args` — defer to task 07: multiple candidate Gradle types (2 matches) — pick the right one from compile errors
  - source: `		setArgs(args);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/aot/ProcessTestAot.java`
- line 93 [Cat-A]: `setArgs` on `org.gradle.api.tasks.AbstractExecTask.args` — defer to task 07: multiple candidate Gradle types (2 matches) — pick the right one from compile errors
  - source: `		setArgs(args);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/buildinfo/BuildInfo.java`
- line 52 [Cat-B]: `getExcludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.excludes` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.properties = getProject().getObjects().newInstance(BuildInfoProperties.class, getExcludes());`
- line 53 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getDestinationDir().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 85 [Cat-B]: `getDestinationDir` on `org.gradle.api.tasks.javadoc.Groovydoc.destinationDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			File outputFile = new File(getDestinationDir().getAsFile().get(), getFilename().get());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/buildinfo/BuildInfoProperties.java`
- line 57 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getVersion().convention(project.provider(() -> project.getVersion().toString()));`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootArchiveSupport.java`
- line 124 [Cat-A]: `isPreserveFileTimestamps` on `org.gradle.api.tasks.bundling.AbstractArchiveTask.preserveFileTimestamps` — isPreserveFileTimestamps() defer to task 07: isX() boolean read — decide between .get() and Provider based on surrounding use
  - source: `		boolean preserveFileTimestamps = jar.isPreserveFileTimestamps();`
- line 132 [Cat-B]: `getMetadataCharset` on `org.gradle.api.tasks.bundling.Zip.metadataCharset` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String encoding = jar.getMetadataCharset();`
- line 190 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		if (!isZip(details.getFile())) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootBuildImage.java`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.projectName = getProject().getName();`
- line 91 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.convention(project.provider(() -> project.getVersion().toString()));`
- line 109 [Cat-B]: `getEnvironment` on `org.gradle.process.ProcessForkOptions.environment` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getEffectiveEnvironment().putAll(getEnvironment());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootZipCopyAction.java`
- line 172 [Cat-A]: `setEncoding` on `org.gradle.api.tasks.WriteProperties.encoding` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			zipOutputStream.setEncoding(this.encoding);`
- line 327 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String name = location + library.getName();`
- line 346 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				if (FileUtils.isSignedJarFile(writtenLibrary.getFile())) {`
- line 369 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.find(entry.getValue().getFile());`
- line 590 [Cat-A]: `setComment` on `org.gradle.api.tasks.WriteProperties.comment` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `				entry.setComment("UNPACK");`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/DockerSpec.java`
- line 221 [Cat-B]: `getUrl` on `org.gradle.api.artifacts.repositories.UrlArtifactRepository.url` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return nonePresent(getUsername(), getPassword(), getUrl(), getEmail(), getToken());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LayerResolver.java`
- line 80 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File file = details.getFile();`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LayeredSpec.java`
- line 303 [Cat-B]: `getIncludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.includes` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			List<ContentFilter<Library>> includeFilters = getIncludes().stream()`
- line 309 [Cat-B]: `getExcludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.excludes` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			List<ContentFilter<Library>> excludeFilters = getExcludes().stream()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LoaderZipEntries.java`
- line 62 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				if (entry.isDirectory() && !entry.getName().equals("META-INF/")) {`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				else if (entry.getName().endsWith(".class") || entry.getName().startsWith("META-INF/services/")) {`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				else if (entry.getName().endsWith(".class") || entry.getName().startsWith("META-INF/services/")) {`
- line 116 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			this.directories.add(entry.getName());`
- line 120 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			this.files.add(entry.getName());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/ResolvedDependencies.java`
- line 73 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return LibraryCoordinates.of(Objects.toString(project.getGroup()), project.getName(),`
- line 74 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				Objects.toString(project.getVersion()));`
- line 102 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					LibraryCoordinates.of(moduleId.getGroup(), moduleId.getModule(), moduleId.getVersion()), false);`
- line 102 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					LibraryCoordinates.of(moduleId.getGroup(), moduleId.getModule(), moduleId.getVersion()), false);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/run/BootRun.java`
- line 60 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File resourcesDir = sourceSet.getOutput().getResourcesDir();`
- line 62 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: multiple candidate Gradle types (2 matches) — pick the right one from compile errors
  - source: `		setClasspath(getProject().files(srcDirs, getClasspath()).filter((file) -> !file.equals(resourcesDir)));`
- line 62 [Cat-B]: `getClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		setClasspath(getProject().files(srcDirs, getClasspath()).filter((file) -> !file.equals(resourcesDir)));`
- line 68 [Cat-A]: `setJvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: multi-line setter needs hand rewrite — handled against compile errors
  - source: `			setJvmArgs(getJvmArgs());`
- line 68 [Cat-B]: `getJvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			setJvmArgs(getJvmArgs());`

### `build-plugin/spring-boot-gradle-plugin/src/test/java/org/springframework/boot/gradle/tasks/buildinfo/BuildInfoTests.java`
- line 111 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		task.getProject().setVersion("1.2.3");`

### `build-plugin/spring-boot-gradle-plugin/src/test/java/org/springframework/boot/gradle/tasks/bundling/AbstractBootArchiveTests.java`
- line 148 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		this.project.setVersion("1.0.0");`
- line 158 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		this.project.setVersion("1.0.0");`
- line 221 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		this.task.setClasspath(this.task.getProject().files(jarFile("two.jar")));`
- line 233 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		this.task.setClasspath(jarFile("two.jar"));`

### `build-plugin/spring-boot-gradle-plugin/src/test/java/org/springframework/boot/gradle/tasks/bundling/BootBuildImageTests.java`
- line 76 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		this.project.setVersion("1.2.3");`
- line 87 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		this.project.setVersion("1.2.3");`

### `build-plugin/spring-boot-gradle-plugin/src/test/resources/org/springframework/boot/gradle/plugin/JavaPluginActionIntegrationTests-javaCompileTasksUseParametersAndAdditionalCompilerFlags.gradle`
- line 27 [Cat-C]: `compilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	options.compilerArgs << '-Xlint:all'`

### `buildSrc/src/main/java/org/springframework/boot/build/AntoraConventions.java`
- line 83 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration resolvedBom = project.getConfigurations().create("resolveBom");`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.add(resolvedBom.getName(), project.getDependencies()`
- line 104 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `					task.setSource(project.files(ANTORA_SOURCE_DIR));`
- line 105 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					task.getOutputDirectory().set(project.getLayout().getBuildDirectory().dir(task.getName()));`
- line 110 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.getSourceSets()`
- line 113 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			Configuration javadocMacros = project.getConfigurations().create("javadocMacros", (configuration) -> {`
- line 114 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				configuration.extendsFrom(project.getConfigurations().getByName(runtimeClasspathConfigurationName));`
- line 121 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			checkAntoraJavadocMacros.configure((macrosTask) -> macrosTask.setClasspath(javadocMacros));`
- line 128 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		generateAntoraPlaybookTask.getOutputFile()`

### `buildSrc/src/main/java/org/springframework/boot/build/DeployedPlugin.java`
- line 48 [Cat-A]: `isEnabled` on `org.gradle.caching.configuration.BuildCache.enabled` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			if (((Jar) project.getTasks().getByName(JavaPlugin.JAR_TASK_NAME)).isEnabled()) {`
- line 50 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.matching((component) -> component.getName().equals("java"))`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.matching((component) -> component.getName().equals("javaPlatform"))`

### `buildSrc/src/main/java/org/springframework/boot/build/EclipseConventions.java`
- line 68 [Cat-A]: `setOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			task.setOutputFile(project.file(".settings/org.eclipse.core.resources.prefs"));`
- line 79 [Cat-A]: `setOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			task.setOutputFile(project.file(".settings/org.eclipse.jdt.core.prefs"));`
- line 106 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			model.getJdt().setJavaRuntimeName("JavaSE-" + this.systemRequirements.getJava().getVersion());`
- line 111 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return (entry instanceof Library library) && isKotlinPluginContributedBuildDirectory(library.getPath())`

### `buildSrc/src/main/java/org/springframework/boot/build/ExtractResources.java`
- line 71 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					new FileWriter(getDestinationDirectory().file(resourceName).get().getAsFile()));`

### `buildSrc/src/main/java/org/springframework/boot/build/JavaConventions.java`
- line 171 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				task.getProperties().put("version", project.getVersion().toString());`
- line 184 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				attributes.put("Automatic-Module-Name", project.getName().replace("-", "."));`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				attributes.put("Build-Jdk-Spec", this.systemRequirements.getJava().getVersion());`
- line 190 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				attributes.put("Implementation-Version", project.getVersion());`
- line 198 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		if (sourceJarTaskNames.contains(jar.getName())) {`
- line 199 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return "Source for " + project.getName();`
- line 201 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		if (javadocJarTaskNames.contains(jar.getName())) {`
- line 202 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return "Javadoc for " + project.getName();`
- line 204 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return project.getDescription();`
- line 253 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			if (!javadoc.getName().contains("aggregated")) {`
- line 268 [Cat-B]: `getCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			Set<String> args = new LinkedHashSet<>(compile.getOptions().getCompilerArgs());`
- line 271 [Cat-A]: `setCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			compile.getOptions().setCompilerArgs(new ArrayList<>(args));`
- line 298 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		DependencySet checkstyleDependencies = project.getConfigurations().getByName("checkstyle").getDependencies();`
- line 300 [Cat-B]: `getToolVersion` on `org.gradle.api.plugins.quality.CodeQualityExtension.toolVersion` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.add(project.getDependencies().create("com.puppycrawl.tools:checkstyle:" + checkstyle.getToolVersion()));`
- line 312 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String path = StringUtils.cleanPath(candidate.getFile().getPath());`
- line 312 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String path = StringUtils.cleanPath(candidate.getFile().getPath());`
- line 317 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`
- line 324 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.matching((configuration) -> (configuration.getName().endsWith("Classpath")`
- line 325 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					|| JavaPlugin.ANNOTATION_PROCESSOR_CONFIGURATION_NAME.equals(configuration.getName()))`
- line 326 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					&& (!configuration.getName().contains("dokka")))`
- line 350 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`
- line 360 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForProhibitedDependencies"),`
- line 361 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: multiple candidate Gradle types (5 matches) — pick the right one from compile errors
  - source: `					CheckClasspathForProhibitedDependencies.class, (task) -> task.setClasspath(classpath));`
- line 366 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		SourceSetContainer sourceSets = project.getExtensions().getByType(JavaPluginExtension.class).getSourceSets();`
- line 367 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		sourceSets.matching((sourceSet) -> SourceSet.MAIN_SOURCE_SET_NAME.equals(sourceSet.getName()))`
- line 373 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: multiple candidate Gradle types (5 matches) — pick the right one from compile errors
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`
- line 373 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`
- line 380 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: multiple candidate Gradle types (5 matches) — pick the right one from compile errors
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`
- line 380 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`

### `buildSrc/src/main/java/org/springframework/boot/build/KotlinConventions.java`
- line 80 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			if (SourceSet.MAIN_SOURCE_SET_NAME.equals(sourceSet.getName())) {`
- line 82 [Cat-B]: `getClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				sourceSet.getClasspath()`
- line 86 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.getOutput());`
- line 111 [Cat-B]: `getTarget` on `org.gradle.api.tasks.ant.AntTarget.target` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.configureEach((task) -> task.getJvmTarget().set(JVM_TARGET.getTarget()));`

### `buildSrc/src/main/java/org/springframework/boot/build/MavenPublishingConventions.java`
- line 71 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `					mavenRepository.setUrl(project.property("deploymentRepository"));`
- line 72 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `					mavenRepository.setName("deployment");`
- line 158 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return "spring-boot-starter-parent".equals(project.getName())`
- line 159 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				|| "spring-boot-dependencies".equals(project.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/MavenRepositoryPlugin.java`
- line 64 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			mavenRepository.setName("project");`
- line 65 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			mavenRepository.setUrl(repositoryLocation.toURI());`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.matching((task) -> task.getName().equals(PUBLISH_TO_PROJECT_REPOSITORY_TASK_NAME))`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.matching((task) -> task.getName().equals("publishPluginMavenPublicationToProjectRepository"))`
- line 77 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration projectRepository = project.getConfigurations().create(MAVEN_REPOSITORY_CONFIGURATION_NAME);`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.add(projectRepository.getName(), repositoryLocation, (artifact) -> artifact.builtBy(publishTask));`
- line 97 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getConfigurations()`
- line 112 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getConfigurations()`
- line 118 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				return Category.REGULAR_PLATFORM.equals(category.getName());`
- line 122 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.create(dependency.getGroup() + ":" + dependency.getName() + ":" + dependency.getVersion());`
- line 122 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.create(dependency.getGroup() + ":" + dependency.getName() + ":" + dependency.getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/NoHttpConventions.java`
- line 42 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurableFileTree source = extension.getSource();`

### `buildSrc/src/main/java/org/springframework/boot/build/RepositoryTransformersExtension.java`
- line 60 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				String name = repository.getName();`
- line 61 [Cat-B]: `getUrl` on `org.gradle.api.artifacts.repositories.UrlArtifactRepository.url` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				URI url = repository.getUrl();`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				if (repository.getName().startsWith("spring-commercial-")) {`
- line 69 [Cat-B]: `getUrl` on `org.gradle.api.artifacts.repositories.UrlArtifactRepository.url` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					String host = repository.getUrl().getHost();`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		boolean snapshots = repository.getName().endsWith("-snapshot");`
- line 90 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		xml.append("%s\t<id>%s</id>%n".formatted(indent, repository.getName()));`
- line 91 [Cat-B]: `getUrl` on `org.gradle.api.artifacts.repositories.UrlArtifactRepository.url` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		xml.append("%s\t<url>%s</url>%n".formatted(indent, repository.getUrl()));`
- line 125 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Function<MavenArtifactRepository, Boolean> bySnapshots = (repository) -> repository.getName()`
- line 133 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return (repository.getName().startsWith("spring-"));`

### `buildSrc/src/main/java/org/springframework/boot/build/SyncAppSource.java`
- line 42 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getPluginVersion().convention(getProject().provider(() -> getProject().getVersion().toString()));`
- line 59 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			copySpec.into(getDestinationDirectory());`

### `buildSrc/src/main/java/org/springframework/boot/build/TestFixturesConventions.java`
- line 41 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`

### `buildSrc/src/main/java/org/springframework/boot/build/aggregation/AggregatorPlugin.java`
- line 42 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			NamedDomainObjectProvider<DependencyScopeConfiguration> dependencies = target.getConfigurations()`
- line 43 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.dependencyScope(aggregate.getName() + "Dependencies");`
- line 44 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			NamedDomainObjectProvider<ResolvableConfiguration> aggregated = target.getConfigurations()`
- line 45 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.resolvable(aggregate.getName(), (configuration) -> {`
- line 50 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.allprojects((project) -> target.getDependencies().add(dependencies.getName(), project));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/AntoraAsciidocAttributes.java`
- line 69 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.version = String.valueOf(project.getVersion());`
- line 75 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.projectProperties = project.getProperties();`
- line 159 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String value = library.getVersion().toString();`
- line 212 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		attributes.put("artifact-release-type", this.artifactRelease.getType());`
- line 214 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				this.buildType.toIdentifier() + "-" + this.artifactRelease.getType());`
- line 232 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			library.getLinks().forEach((name, links) -> links.forEach((link) -> {`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/CheckJavadocMacros.java`
- line 74 [Cat-B]: `getRootDir` on `org.gradle.vcs.VersionControlRepository.rootDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.projectRoot = getProject().getRootDir().toPath();`
- line 104 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.filter((file) -> file.getName().endsWith(".adoc"))`
- line 106 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/ConsumableContentContribution.java`
- line 53 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration configuration = createConfiguration(getName(),`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getProject().getArtifacts().add(configuration.getName(), producer);`
- line 61 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration configuration = createConfiguration(getName(), "Configuration for %s Antora %s content.");`
- line 65 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		dependencies.add(configuration.getName(),`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				getProject().provider(() -> projectDependency(path, configuration.getName())));`
- line 67 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Provider<Directory> outputDirectory = outputDirectory("content", getName());`
- line 69 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		TaskProvider<?> copyAntoraContent = tasks.register(taskName("copy", "%s", configuration.getName()),`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		configureAntora(addInputFrom(copyAntoraContent, configuration.getName()));`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				"Syncs the %s Antora %s content from %s.".formatted(getName(), toDescription(getType()), path));`
- line 87 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				"Syncs the %s Antora %s content from %s.".formatted(getName(), toDescription(getType()), path));`
- line 88 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		task.setSource(configuration);`
- line 93 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		task.getAntoraExtensions().getZipContentsCollector().getDependencies().add(getName());`
- line 97 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		if ("maven".equals(mavenPublication.getName())) {`
- line 98 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String classifier = "%s-%s-content".formatted(getName(), getType());`
- line 98 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String classifier = "%s-%s-content".formatted(getName(), getType());`
- line 99 [Cat-A]: `setClassifier` on `org.gradle.api.publish.ivy.IvyArtifact.classifier` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			mavenPublication.artifact(producer, (mavenArtifact) -> mavenArtifact.setClassifier(classifier));`
- line 104 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Object version = getProject().getVersion();`
- line 105 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return dir.file("spring-boot-docs-%s-%s-%s-content.zip".formatted(version, getName(), getType()));`
- line 105 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return dir.file("spring-boot-docs-%s-%s-%s-content.zip".formatted(version, getName(), getType()));`
- line 114 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.create(configurationName(name, "Antora%sContent", getType()),`
- line 115 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					(configuration) -> configuration.setDescription(description.formatted(getName(), getType())));`
- line 115 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					(configuration) -> configuration.setDescription(description.formatted(getName(), getType())));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/ContentContribution.java`
- line 48 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		TaskProvider<Zip> zipContent = tasks.register(taskName("zip", "%sAntora%sContent", getName(), this.type),`
- line 50 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					zip.getDestinationDirectory()`
- line 52 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					zip.getArchiveClassifier().set("%s-%s-content".formatted(getName(), this.type));`
- line 54 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					zip.setDescription("Creates a zip archive of the %s Antora %s content.".formatted(getName(),`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		configureAntora(addInputFrom(zipContent, zipContent.getName()));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/CopyAntoraContent.java`
- line 61 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Path target = getOutputFile().getAsFile().get().toPath();`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/GenerateAntoraPlaybook.java`
- line 79 [Cat-B]: `getRootDir` on `org.gradle.vcs.VersionControlRepository.rootDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.root = toRealPath(getProject().getRootDir().toPath());`
- line 82 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.version = getProject().getVersion().toString();`
- line 261 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				String locationName = project.getName() + "-${version}-${name}-${classifier}.zip";`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/LocalAggregateContentContribution.java`
- line 45 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.add(new AlwaysInclude(getName(), "local-aggregate-content"));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/SourceContribution.java`
- line 44 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration antoraSource = getProject().getConfigurations().create(CONFIGURATION_NAME);`
- line 51 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getProject().getArtifacts().add(antoraSource.getName(), antoraSourceZip);`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration configuration = createConfiguration(getName());`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		dependencies.add(configuration.getName(),`
- line 59 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Provider<Directory> outputDirectory = outputDirectory("source", getName());`
- line 61 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		TaskProvider<SyncAntoraSource> syncSource = tasks.register(taskName("sync", "%s", configuration.getName()),`
- line 63 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		configureAntora(addInputFrom(syncSource, configuration.getName()));`
- line 70 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		task.setDescription("Syncs the %s Antora source from %s.".formatted(getName(), path));`
- line 71 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		task.setSource(configuration);`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/SyncAntoraSource.java`
- line 68 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		sync.into(getOutputDirectory());`

### `buildSrc/src/main/java/org/springframework/boot/build/architecture/ArchitectureCheck.java`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 124 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/architecture/ArchitecturePlugin.java`
- line 45 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		for (SourceSet sourceSet : javaPluginExtension.getSourceSets()) {`
- line 49 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.flatMap((compile) -> compile.getDestinationDirectory()))));`
- line 55 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `								.flatMap((compile) -> compile.getDestinationDirectory())))));`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							+ StringUtils.capitalize(sourceSet.getName() + StringUtils.capitalize(language)),`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						task.getSourceSet().set(sourceSet.getName());`
- line 68 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						task.getResourcesDirectory().set(sourceSet.getOutput().getResourcesDir());`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `								+ sourceSet.getName() + " source set.");`

### `buildSrc/src/main/java/org/springframework/boot/build/artifacts/ArtifactRelease.java`
- line 54 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return forVersion(project.getVersion().toString());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationImportsTask.java`
- line 60 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File importsFile = getSource().getSingleFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationMetadata.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.moduleName = getProject().getName();`
- line 68 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getAutoConfigurationImports().set(new File(sourceSet.getOutput().getResourcesDir(),`
- line 70 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.classesDirectories = sourceSet.getOutput().getClassesDirs();`
- line 71 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		dependsOn(sourceSet.getOutput());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationPlugin.java`
- line 76 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.getSourceSets()`
- line 83 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			ConfigurationContainer configurations = this.project.getConfigurations();`
- line 114 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			this.project.getConfigurations()`
- line 124 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			task.getOutputFile()`
- line 127 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.add(AutoConfigurationPlugin.AUTO_CONFIGURATION_METADATA_CONFIGURATION_NAME, task.getOutputFile(),`
- line 132 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			task.setSource(this.main.getResources());`
- line 133 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`
- line 133 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`
- line 140 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			task.setSource(this.main.getResources());`
- line 141 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`
- line 141 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/CheckAutoConfigurationClasses.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 133 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/CheckAutoConfigurationImports.java`
- line 48 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 66 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File importsFile = getSource().getSingleFile();`
- line 85 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			File sortedOutputFile = getOutputDirectory().file("sorted-" + importsFile.getName()).get().getAsFile();`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			File sortedOutputFile = getOutputDirectory().file("sorted-" + importsFile.getName()).get().getAsFile();`
- line 91 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/DocumentAutoConfigurationClasses.java`
- line 70 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		FileSystemUtils.deleteRecursively(getOutputDir().getAsFile().get());`
- line 94 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File outputDir = getOutputDir().getAsFile().get();`
- line 121 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File outputDir = getOutputDir().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomExtension.java`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.id = "%s:%s:%s".formatted(project.getGroup(), project.getName(), project.getVersion());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.id = "%s:%s:%s".formatted(project.getGroup(), project.getName(), project.getVersion());`
- line 98 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.filter((library) -> library.getName().equals(name))`
- line 175 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			this.properties.put(versionProperty, library.getVersion().getVersion());`
- line 175 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			this.properties.put(versionProperty, library.getVersion().getVersion());`
- line 177 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		for (Group group : library.getGroups()) {`
- line 178 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			for (Module module : group.getModules()) {`
- line 189 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 189 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 189 [Cat-B]: `getClassifier` on `org.gradle.api.publish.ivy.IvyArtifact.classifier` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 190 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String constraint = createDependencyNotation(group.getId(), module.getName(),`
- line 190 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String constraint = createDependencyNotation(group.getId(), module.getName(),`
- line 191 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				library.getVersion().getVersion());`
- line 191 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				library.getVersion().getVersion());`
- line 197 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		putArtifactVersionProperty(group.getId(), bomImport, versionProperty);`
- line 198 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`
- line 198 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`
- line 198 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomPlugin.java`
- line 72 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration resolvedBomConfiguration = project.getConfigurations().create("resolvedBom");`
- line 74 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.add(resolvedBomConfiguration.getName(), createResolvedBom.map(CreateResolvedBom::getOutputFile),`
- line 80 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration apiEnforced = project.getConfigurations()`
- line 86 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getConfigurations()`
- line 89 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getConfigurations()`
- line 119 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				this.bom.getProperties().forEach(properties::appendNode);`
- line 169 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 170 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 171 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 172 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 177 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							node.appendNode("groupId", exclusion.getGroupId());`
- line 178 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							node.appendNode("artifactId", exclusion.getArtifactId());`
- line 192 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 193 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 194 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 195 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 221 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 222 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 223 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 224 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 249 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				for (Group group : library.getGroups()) {`
- line 253 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						plugin.appendNode("groupId", group.getId());`
- line 257 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `								: library.getVersion().getVersion().toString();`
- line 257 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `								: library.getVersion().getVersion().toString();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomResolver.java`
- line 83 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			for (Group group : library.getGroups()) {`
- line 84 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				for (Module module : group.getModules()) {`
- line 85 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 90 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 90 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 90 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 97 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			ResolvedLibrary resolvedLibrary = new ResolvedLibrary(library.getName(),`
- line 98 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					library.getVersion().getVersion().toString(), library.getVersionProperty(), managedDependencies,`
- line 98 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					library.getVersion().getVersion().toString(), library.getVersionProperty(), managedDependencies,`
- line 102 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String[] idComponents = bomExtension.getId().split(":");`
- line 124 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return artifacts.iterator().next().getFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CheckBom.java`
- line 75 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurationContainer configurations = getProject().getConfigurations();`
- line 108 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			errors.add(library.getName());`
- line 136 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			for (Group group : library.getGroups()) {`
- line 137 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				for (Module module : group.getModules()) {`
- line 139 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 139 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 139 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 148 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.detachedConfiguration(this.dependencies.create(groupId + ":" + module.getName() + ":" + version))`
- line 152 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.map((artifact) -> artifact.getModuleVersion().getId())`
- line 153 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.map((id) -> id.getGroup() + ":" + id.getModule().getName())`
- line 153 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.map((id) -> id.getGroup() + ":" + id.getModule().getName())`
- line 157 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.map((exclusion) -> exclusion.getGroupId() + ":" + exclusion.getArtifactId())`
- line 157 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.map((exclusion) -> exclusion.getGroupId() + ":" + exclusion.getArtifactId())`
- line 175 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				errors.add("Unnecessary exclusions on " + groupId + ":" + module.getName() + ": " + exclusions);`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			ArtifactVersion currentVersion = new DefaultArtifactVersion(library.getVersion().getVersion().toString());`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			ArtifactVersion currentVersion = new DefaultArtifactVersion(library.getVersion().getVersion().toString());`
- line 188 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				if (prohibited.isProhibited(library.getVersion().getVersion().toString())) {`
- line 188 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				if (prohibited.isProhibited(library.getVersion().getVersion().toString())) {`
- line 235 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				if (!alignedVersion.equals(library.getVersion().getVersion().toString())) {`
- line 235 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				if (!alignedVersion.equals(library.getVersion().getVersion().toString())) {`
- line 236 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					errors.add("Version " + library.getVersion().getVersion() + " is misaligned. It should be "`
- line 236 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					errors.add("Version " + library.getVersion().getVersion() + " is misaligned. It should be "`
- line 273 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.filter((candidate) -> candidate.name().equals(library.getName()))`
- line 276 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				throw new RuntimeException("Library '%s' not found in resolved bom".formatted(library.getName()));`
- line 299 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.resolveMavenBom(alignsWithBom.getCoordinates() + ":" + library.getVersion().getVersion());`
- line 299 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.resolveMavenBom(alignsWithBom.getCoordinates() + ":" + library.getVersion().getVersion());`
- line 393 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			for (Group group : library.getGroups()) {`
- line 395 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					if (importedBom.name().equals(bom.id().artifactId()) && group.getId().equals(bom.id().groupId())) {`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CheckLinks.java`
- line 60 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			library.getLinks().forEach((name, links) -> links.forEach((link) -> {`
- line 65 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					System.out.printf("[%3d] %s - %s (%s)%n", response.getStatusCode().value(), library.getName(), name,`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CreateResolvedBom.java`
- line 45 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.bomResolver = new BomResolver(getProject().getConfigurations(), getProject().getDependencies());`
- line 46 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getOutputFile().convention(getProject().getLayout().getBuildDirectory().file(getName() + "/resolved-bom.json"));`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/Library.java`
- line 172 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `	public Map<String, List<Link>> getLinks() {`
- line 182 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			throw new IllegalStateException("Expected a single '%s' link for %s".formatted(name, getName()));`
- line 435 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			Configuration alignmentConfiguration = project.getConfigurations()`
- line 506 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					for (Module module : group.getModules()) {`
- line 507 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						String version = versions.get(group.getId() + ":" + module.getName());`
- line 507 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						String version = versions.get(group.getId() + ":" + module.getName());`
- line 513 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						String version = versions.get(group.getId() + ":" + plugin);`
- line 530 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				versions.put(dependency.getFrom().getModuleVersion().getModule().toString(),`
- line 531 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						dependency.getFrom().getModuleVersion().getVersion());`
- line 540 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.of(this.project.getDependencies().create(this.from + ":" + fromLibrary.getVersion().getVersion()));`
- line 540 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.of(this.project.getDependencies().create(this.from + ":" + fromLibrary.getVersion().getVersion()));`
- line 554 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				for (Group group : library.getGroups()) {`
- line 555 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					for (Module module : group.getModules()) {`
- line 556 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						if (this.from.equals(group.getId() + ":" + module.getName())) {`
- line 556 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						if (this.from.equals(group.getId() + ":" + module.getName())) {`
- line 570 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.filter((candidate) -> this.managedBy.equals(candidate.getName()))`
- line 579 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return manager.getGroups()`
- line 584 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 584 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 584 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 662 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.filter((candidate) -> this.managedBy.equals(candidate.getName()))`
- line 668 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return manager.getGroups()`
- line 673 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 673 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 673 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 723 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return url(library.getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/InteractiveUpgradeResolver.java`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			librariesByName.put(library.getName(), library);`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			if (alignedVersion.equals(library.getVersion().getVersion())) {`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			if (alignedVersion.equals(library.getVersion().getVersion())) {`
- line 89 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return new VersionOption(library.getVersion().getVersion());`
- line 89 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return new VersionOption(library.getVersion().getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/MavenMetadataVersionResolver.java`
- line 83 [Cat-B]: `getUrl` on `org.gradle.api.artifacts.repositories.UrlArtifactRepository.url` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		URI url = UriComponentsBuilder.fromUri(repository.getUrl())`
- line 135 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.formatted(repository.getName(), repository.getUrl(), credentials));`
- line 135 [Cat-B]: `getUrl` on `org.gradle.api.artifacts.repositories.UrlArtifactRepository.url` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.formatted(repository.getName(), repository.getUrl(), credentials));`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/MoveToSnapshots.java`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String name = repository.getName();`
- line 97 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.filter((release) -> dependencyVersion.isSnapshotFor(release.getVersion()))`
- line 100 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						return new VersionOption.SnapshotVersionOption(versionOption.getVersion(),`
- line 101 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `								matches.get(0).getVersion());`
- line 106 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							library.getName(), milestone.getDueOn());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/UpgradeBom.java`
- line 52 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String name = repository.getName();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/UpgradeDependencies.java`
- line 185 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return " (supersedes #" + existingUpgradeIssue.getNumber() + " " + existingUpgradeIssue.getTitle() + ")";`
- line 217 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.filter((milestone) -> milestone.getName().equals(getMilestone().get()))`
- line 226 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		String toMatch = "Upgrade to " + upgrade.toRelease().getName();`
- line 228 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String title = existingUpgradeIssue.getTitle();`
- line 284 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return upgradePolicy.test(candidate, library.getVersion().getVersion());`
- line 284 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return upgradePolicy.test(candidate, library.getVersion().getVersion());`
- line 288 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return library.getVersion().getVersion().isUpgrade(candidate, this.movingToSnapshots);`
- line 288 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return library.getVersion().getVersion().isUpgrade(candidate, this.movingToSnapshots);`
- line 311 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return libraryPredicate.test(library.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForConflicts.java`
- line 81 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							classpathContents.add(entry.getName(), file.getAbsolutePath());`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForProhibitedDependencies.java`
- line 69 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.map((artifact) -> artifact.getModuleVersion().getId())`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.map((id) -> id.getGroup() + ":" + id.getName())`
- line 88 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return id.getGroup().equals("org.slf4j") && id.getName().equals("jcl-over-slf4j");`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForUnconstrainedDirectDependencies.java`
- line 62 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.map((selector) -> selector.getGroup() + ":" + selector.getModule())`
- line 70 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.map((selector) -> selector.getGroup() + ":" + selector.getModule())`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForUnnecessaryExclusions.java`
- line 72 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.configurations = getProject().getConfigurations();`
- line 159 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return dependency.getGroup() + ":" + dependency.getName();`
- line 163 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return rule.getGroup() + ":" + rule.getModule();`
- line 167 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return identifier.getGroup() + ":" + identifier.getModule();`

### `buildSrc/src/main/java/org/springframework/boot/build/cli/HomebrewFormula.java`
- line 63 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		MapProperty<String, Object> properties = getProperties();`
- line 66 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getProperties().put("version", project.getVersion().toString());`
- line 102 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			copy.into(getOutputDir());`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/CheckAdditionalSpringConfigurationMetadata.java`
- line 54 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return super.getSource();`
- line 59 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurationPropertiesAnalyzer analyzer = new ConfigurationPropertiesAnalyzer(getSource().getFiles());`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/CheckAggregatedSpringConfigurationMetadata.java`
- line 82 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				String replacement = deprecated.getDeprecation().replacement();`
- line 111 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.map((property) -> "\t" + property.getName() + " (replacement "`
- line 112 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `							+ property.getDeprecation().replacement() + ")")`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/ConfigurationMetadataPlugin.java`
- line 61 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.getSourceSets()`
- line 65 [Cat-B]: `getDestinationDir` on `org.gradle.api.tasks.javadoc.Groovydoc.destinationDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.map((processResources) -> new File(processResources.getDestinationDir(),`
- line 81 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getConfigurations()`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/ConfigurationPropertiesPlugin.java`
- line 85 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration annotationProcessors = project.getConfigurations()`
- line 95 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.getSourceSets()`
- line 99 [Cat-A]: `setIncremental` on `org.gradle.api.tasks.compile.CompileOptions.incremental` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			.configure((compileJava) -> compileJava.getOptions().setIncremental(false));`
- line 105 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.getSourceSets()`
- line 107 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		project.getConfigurations()`
- line 119 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.getDestinationDirectory()`
- line 135 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.getSourceSets()`
- line 138 [Cat-B]: `getCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.getCompilerArgs()`
- line 155 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.getSourceSets()`
- line 157 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			check.setSource(mainSourceSet.getResources());`
- line 175 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.getSourceSets()`
- line 179 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.flatMap((javaCompile) -> javaCompile.getDestinationDirectory()`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/DocumentConfigurationProperties.java`
- line 84 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		snippets.writeTo(getOutputDir().getAsFile().get().toPath());`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/Snippets.java`
- line 127 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Deprecation deprecation = property.getDeprecation();`
- line 137 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			asciidoc.appendln("== ", ((this.deprecated) ? "Deprecated " : "") + snippet.getTitle());`

### `buildSrc/src/main/java/org/springframework/boot/build/devtools/DocumentDevtoolsPropertyDefaults.java`
- line 99 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		try (PrintWriter writer = new PrintWriter(new FileWriter(getOutputFile().getAsFile().get()))) {`

### `buildSrc/src/main/java/org/springframework/boot/build/docs/ApplicationRunner.java`
- line 107 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File outputFile = getOutput().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/docs/DocumentVersionProperties.java`
- line 68 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File outputFile = getOutputFile().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/DocumentPluginGoals.java`
- line 68 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				new FileWriter(new File(getOutputDir().getAsFile().get(), "overview.adoc")))) {`
- line 75 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				writer.printf("| %s%n", mojo.getDescription());`
- line 84 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				new FileWriter(new File(getOutputDir().getAsFile().get(), mojo.getGoal() + ".adoc")))) {`
- line 88 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 88 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 88 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 90 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			writer.println(mojo.getDescription());`
- line 91 [Cat-B]: `getParameters` on `org.gradle.api.tasks.compile.GroovyCompileOptions.parameters` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			List<Parameter> parameters = mojo.getParameters().stream().filter(Parameter::isEditable).toList();`
- line 140 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String name = parameter.getName();`
- line 142 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			writer.printf("| `%s`%n", typeNameToJavadocLink(shortTypeName(parameter.getType()), parameter.getType()));`
- line 142 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			writer.printf("| `%s`%n", typeNameToJavadocLink(shortTypeName(parameter.getType()), parameter.getType()));`
- line 157 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			String name = parameter.getName();`
- line 162 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			writer.println(parameter.getDescription());`
- line 168 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			writeDetail(writer, "Type", typeNameToJavadocLink(parameter.getType()));`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/MavenExec.java`
- line 49 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: multiple candidate Gradle types (2 matches) — pick the right one from compile errors
  - source: `		setClasspath(mavenConfiguration(getProject()));`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			Path logFile = Files.createTempFile(getName(), ".log");`
- line 88 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration existing = project.getConfigurations().findByName("maven");`
- line 92 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return project.getConfigurations().create("maven", (maven) -> {`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/MavenPluginPlugin.java`
- line 135 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						project.getConfigurations().getByName(OptionalDependenciesPlugin.OPTIONAL_CONFIGURATION_NAME),`
- line 161 [Cat-A]: `setPackaging` on `org.gradle.api.publish.maven.MavenPom.packaging` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		mavenPublication.pom((pom) -> pom.setPackaging("maven-plugin"));`
- line 165 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration repositoryContents = project.getConfigurations().create("repositoryContents");`
- line 167 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				project.getConfigurations().getByName(JavaPlugin.RUNTIME_CLASSPATH_CONFIGURATION_NAME),`
- line 168 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				project.getConfigurations().getByName("mavenRepository"));`
- line 176 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						task.getOutputDir()`
- line 183 [Cat-A]: `setDestinationDir` on `org.gradle.api.tasks.javadoc.Groovydoc.destinationDir` — defer to task 07: multi-line setter needs hand rewrite — handled against compile errors
  - source: `				task.setDestinationDir(`
- line 200 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		copySpec.from(project.getConfigurations().getByName(MavenRepositoryPlugin.MAVEN_REPOSITORY_CONFIGURATION_NAME));`
- line 270 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		SourceSetContainer sourceSets = project.getExtensions().getByType(JavaPluginExtension.class).getSourceSets();`
- line 293 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			task.from(sourceSet.getOutput().getClassesDirs(), (sync) -> sync.into("target/classes"));`
- line 295 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			task.getInputs().property("version", project.getVersion());`
- line 322 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					(prepareMavenBinaries) -> prepareMavenBinaries.getOutputDir()`
- line 337 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return input.replace("{{version}}", project.getVersion().toString());`
- line 342 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			task.setResolvedBoms(project.getConfigurations().create("versionProperties"));`
- line 343 [Cat-B]: `getDestination` on `org.gradle.api.publish.ivy.tasks.GenerateIvyDescriptor.destination` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			task.getDestination()`
- line 382 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			Path relativePath = output.toPath().relativize(edit.getFile().toPath());`
- line 383 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			Path outputLocation = getOutputDir().getAsFile().get().toPath().resolve(relativePath);`
- line 435 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				ModuleVersionIdentifier id = context.getDetails().getId();`
- line 436 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				files.addFile(id.getName() + "-" + id.getVersion() + ".pom");`
- line 436 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				files.addFile(id.getName() + "-" + id.getVersion() + ".pom");`
- line 461 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				if (result.getId().getComponentIdentifier() instanceof ModuleComponentIdentifier identifier) {`
- line 462 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					String fileName = result.getFile()`
- line 463 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.getName()`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 465 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					File repositoryLocation = getOutputDir()`
- line 466 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						.dir(identifier.getGroup().replace('.', '/') + "/" + identifier.getModule() + "/"`
- line 467 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `								+ identifier.getVersion() + "/" + fileName)`
- line 472 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `						Files.copy(result.getFile().toPath(), repositoryLocation.toPath(),`
- line 509 [Cat-B]: `getDestination` on `org.gradle.api.publish.ivy.tasks.GenerateIvyDescriptor.destination` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			File outputFile = getDestination().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/PrepareMavenBinaries.java`
- line 53 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurationContainer configurations = getProject().getConfigurations();`
- line 72 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			sync.into(getOutputDir());`

### `buildSrc/src/main/java/org/springframework/boot/build/optional/OptionalDependenciesPlugin.java`
- line 43 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Configuration optional = project.getConfigurations().create("optional");`
- line 49 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				.getSourceSets();`
- line 51 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				project.getConfigurations()`
- line 54 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				project.getConfigurations()`

### `buildSrc/src/main/java/org/springframework/boot/build/properties/BuildProperties.java`
- line 30 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `	private static final String PROPERTY_NAME = BuildProperties.class.getName();`

### `buildSrc/src/main/java/org/springframework/boot/build/springframework/CheckFactoriesFile.java`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 95 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		getSource().forEach(this::check);`
- line 112 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/starters/DocumentStarters.java`
- line 56 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.starters = getProject().getConfigurations().create("starters");`
- line 61 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					dependency.put("path", project.getPath());`
- line 102 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File output = new File(getOutputDir().getAsFile().get(), name + ".adoc");`

### `buildSrc/src/main/java/org/springframework/boot/build/starters/StarterMetadata.java`
- line 85 [Cat-B]: `getDestination` on `org.gradle.api.publish.ivy.tasks.GenerateIvyDescriptor.destination` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		File destination = getDestination().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/starters/StarterPlugin.java`
- line 57 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForConflicts"),`
- line 80 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `					CheckClasspathForConflicts.class, (task) -> task.setClasspath(classpath));`
- line 86 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForUnnecessaryExclusions"),`
- line 87 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `					CheckClasspathForUnnecessaryExclusions.class, (task) -> task.setClasspath(classpath));`
- line 94 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForUnconstrainedDirectDependencies"),`
- line 95 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `					CheckClasspathForUnconstrainedDirectDependencies.class, (task) -> task.setClasspath(classpath));`

### `buildSrc/src/main/java/org/springframework/boot/build/test/autoconfigure/TestAutoConfigurationPlugin.java`
- line 50 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `					task.setSource(mainSourceSet.getResources());`
- line 53 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `					task.setClasspath(classpath);`

### `buildSrc/src/main/java/org/springframework/boot/build/testing/TestResultsOverview.java`
- line 67 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				System.err.println(task.getPath());`
- line 69 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `					.println("    " + failure.descriptor.getClassName() + " > " + failure.descriptor.getName()));`
- line 86 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				comparison = this.descriptor.getName().compareTo(other.descriptor.getName());`
- line 86 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				comparison = this.descriptor.getName().compareTo(other.descriptor.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/toolchain/ToolchainExtension.java`
- line 41 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			.convention(project.provider(() -> JavaLanguageVersion.of(systemRequirements.getJava().getVersion())));`

### `buildSrc/src/main/java/org/springframework/boot/build/toolchain/ToolchainPlugin.java`
- line 40 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		JavaLanguageVersion toolchainVersion = toolchain.getJavaVersion();`
- line 47 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		if (!isJavaVersionSupported(toolchain, toolchain.getJavaVersion())) {`
- line 51 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			configureTestToolchain(project, toolchain.getJavaVersion());`

### `buildSrc/src/test/java/org/springframework/boot/build/artifacts/ArtifactReleaseTests.java`
- line 36 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		project.setVersion("1.2.3-SNAPSHOT");`
- line 43 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		project.setVersion("1.2.3-M1");`
- line 50 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		project.setVersion("1.2.3-RC1");`
- line 57 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		project.setVersion("1.2.3");`
- line 64 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		project.setVersion("1.2.3-SNAPSHOT");`
- line 71 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		project.setVersion("4.0.0-M1");`
- line 79 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		project.setVersion("4.0.0-RC1");`
- line 87 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		project.setVersion("1.2.3");`

### `buildSrc/src/test/java/org/springframework/boot/build/groovyscripts/SpringRepositoriesExtensionTests.java`
- line 84 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(0)).setName("spring-oss-snapshot");`
- line 85 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(0)).setUrl("https://repo.spring.io/snapshot");`
- line 94 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(0)).setName("spring-commercial-release");`
- line 96 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			.setUrl("https://usw1.packages.broadcom.com/spring-enterprise-maven-prod-local");`
- line 98 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(1)).setName("spring-commercial-snapshot");`
- line 99 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(1)).setUrl("https://usw1.packages.broadcom.com/spring-enterprise-maven-dev-local");`
- line 101 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(2)).setName("spring-oss-snapshot");`
- line 102 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(2)).setUrl("https://repo.spring.io/snapshot");`
- line 118 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(0)).setName("spring-commercial-release");`
- line 120 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			.setUrl("https://usw1.packages.broadcom.com/spring-enterprise-maven-prod-local");`
- line 136 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(0)).setName("spring-commercial-release");`
- line 138 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `			.setUrl("https://usw1.packages.broadcom.com/spring-enterprise-maven-prod-local");`
- line 176 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(0)).setUrl("curl");`
- line 177 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(1)).setUrl("surl");`
- line 194 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(0)).setUrl("url");`
- line 195 [Cat-A]: `setUrl` on `org.gradle.caching.http.HttpBuildCache.url` — defer to task 07: receiver type not statically confirmable via imports — let compile errors disambiguate
  - source: `		verify(this.repositories.get(1)).setUrl("url");`

### `core/spring-boot-autoconfigure/build.gradle`
- line 58 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.net=ALL-UNNAMED"`

### `core/spring-boot-testcontainers/build.gradle`
- line 62 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.util.concurrent=ALL-UNNAMED"`

### `core/spring-boot/build.gradle`
- line 91 [Cat-C]: `compilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	options.compilerArgs << '-Alog4j.graalvm.groupId=org.springframework.boot'`
- line 92 [Cat-C]: `compilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	options.compilerArgs << '-Alog4j.graalvm.artifactId=spring-boot-log4j'`

### `gradle/plugins/cycle-detection-plugin/src/main/java/org/springframework/boot/build/cycledetection/CycleDetectionPlugin.java`
- line 91 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		Matcher matcher = layerPattern.matcher(project1.getPath());`

### `integration-test/spring-boot-integration-tests/build.gradle`
- line 43 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.net=ALL-UNNAMED"`

### `loader/spring-boot-loader-tools/build.gradle`
- line 82 [Cat-C]: `compilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	options.compilerArgs -= ['-Werror']`

### `module/spring-boot-jetty/build.gradle`
- line 63 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.net=ALL-UNNAMED"`

### `module/spring-boot-security/build.gradle`
- line 72 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.net=ALL-UNNAMED"`

### `module/spring-boot-servlet/build.gradle`
- line 48 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.net=ALL-UNNAMED"`

### `module/spring-boot-tomcat/build.gradle`
- line 85 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.net=ALL-UNNAMED"`

### `module/spring-boot-webflux/build.gradle`
- line 68 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.net=ALL-UNNAMED"`

### `module/spring-boot-websocket/build.gradle`
- line 50 [Cat-C]: `jvmArgs` on `org.gradle.api.tasks.compile.BaseForkOptions.jvmArgs` — defer to task 07: Groovy DSL lazy-property operator rewrite — verify against compile output
  - source: `	jvmArgs += "--add-opens=java.base/java.net=ALL-UNNAMED"`

### `system-test/spring-boot-image-system-tests/build.gradle`
- line 41 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		systemProperty "springBootVersion", project.getVersion()`

### `test-support/spring-boot-gradle-test-support/src/main/java/org/springframework/boot/testsupport/gradle/testkit/GradleBuild.java`
- line 100 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.script = script.endsWith(this.dsl.getExtension()) ? script : script + this.dsl.getExtension();`
- line 100 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		this.script = script.endsWith(this.dsl.getExtension()) ? script : script + this.dsl.getExtension();`
- line 150 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `				String buildOutput = result.getOutput();`
- line 175 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		copyTransformedScript(this.script, new File(this.projectDir, "build" + this.dsl.getExtension()));`

### `test-support/spring-boot-gradle-test-support/src/main/java/org/springframework/boot/testsupport/gradle/testkit/GradleVersions.java`
- line 40 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `			return Arrays.asList("9.0.0", GradleVersion.current().getVersion());`
- line 42 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — defer to task 07: Cat-B getter rewrite depends on downstream usage — apply .get() or lazy wiring based on compile errors
  - source: `		return Arrays.asList("8.14.3", "9.0.0", GradleVersion.current().getVersion());`

