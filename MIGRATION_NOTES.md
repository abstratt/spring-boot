# Migration Notes

Reviewed deferrals from the Gradle 9→10 lazy-property migration. Each entry below was checked against the actual receiver type at the call site; all are **confirmed false positives** (or DSL Cat-B reads that need no change) — the scanner's `on Class.property` guess named a type that differs from the real receiver. Real migration sites were rewritten in place and removed from this file.

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/dsl/SpringBootExtension.java`
- line 93 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — SpringBootExtension: `bootBuildInfo.getProperties()` returns Spring Boot's own `BuildInfoProperties` from the `BuildInfo` task, not `WriteProperties.properties`
  - source: `			bootBuildInfo.configure((buildInfo) -> buildInfo.getProperties()`
- line 98 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — SpringBootExtension: receiver is `JavaPluginExtension.getSourceSets()` (a `SourceSetContainer`), which is not a migrated property
  - source: `				.getSourceSets()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ApplicationPluginAction.java`
- line 87 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — ApplicationPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (ConfigurationContainer), a Project method that is not migrated
  - source: `		project.getConfigurations().all((configuration) -> {`
- line 88 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ApplicationPluginAction: `configuration.getName()` is `Configuration.getName()`, not `IvyArtifact.name`
  - source: `			if ("bootArchives".equals(configuration.getName())) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/CyclonedxPluginAction.java`
- line 73 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — CyclonedxPluginAction: `javaPluginExtension.getSourceSets()` returns a `SourceSetContainer` from `JavaPluginExtension`, not a migrated property
  - source: `			SourceSet main = javaPluginExtension.getSourceSets().getByName(SourceSet.MAIN_SOURCE_SET_NAME);`
- line 77 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CyclonedxPluginAction: `file.getAsFile().getName()` is `java.io.File.getName()` (sbom file name), not `IvyArtifact.name`
  - source: `						(cycloneDxTask) -> cycloneDxTask.getJsonOutput().map((file) -> file.getAsFile().getName()));`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CyclonedxPluginAction: `element.getName()` is on a copy-spec `FileTreeElement` in an include filter, not `IvyArtifact.name`
  - source: `						(spec) -> spec.include((element) -> element.getName().equals(sbomFileName.get()))`
- line 114 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CyclonedxPluginAction: `getJsonOutput().get().getAsFile().getName()` resolves to `java.io.File.getName()`, not `IvyArtifact.name`
  - source: `			.map((cycloneDxTask) -> "META-INF/sbom/" + cycloneDxTask.getJsonOutput().get().getAsFile().getName());`
- line 124 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CyclonedxPluginAction: `task.getName()` is `Task.getName()`, not `IvyArtifact.name`
  - source: `			if (task.getName().equals(name)) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/JavaPluginAction.java`
- line 119 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — JavaPluginAction: `getByName(MAIN).getOutput()` is `SourceSet.getOutput()` (SourceSetOutput), not `JacocoTaskExtension.output`
  - source: `							.getOutput();`
- line 131 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — JavaPluginAction: `resolveMainClassName.getOutputFile()` is the custom `ResolveMainClassName` task's own `RegularFileProperty` (already a property, `.set()` valid), not `ConventionReportTask.outputFile`
  - source: `						resolveMainClassName.getOutputFile()`
- line 144 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — JavaPluginAction: `sourceSets.getByName(TEST).getOutput()` is `SourceSet.getOutput()`, not `JacocoTaskExtension.output`
  - source: `							return project.files(sourceSets.getByName(SourceSet.TEST_SOURCE_SET_NAME).getOutput(),`
- line 145 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — JavaPluginAction: `sourceSets.getByName(MAIN).getOutput()` is `SourceSet.getOutput()`, not `JacocoTaskExtension.output`
  - source: `									sourceSets.getByName(SourceSet.MAIN_SOURCE_SET_NAME).getOutput());`
- line 148 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — JavaPluginAction: `resolveMainClassName.getOutputFile()` (test-main task) is the custom `ResolveMainClassName.getOutputFile()` returning `RegularFileProperty`, not `ConventionReportTask.outputFile`
  - source: `						resolveMainClassName.getOutputFile()`
- line 163 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — JavaPluginAction: `javaPluginExtension(project).getSourceSets()` is `JavaPluginExtension.getSourceSets()`, not the migrated `CodeQualityExtension.sourceSets`
  - source: `		SourceSet mainSourceSet = javaPluginExtension(project).getSourceSets()`
- line 165 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (developmentOnly lookup), not an `AbstractDependencyReportTask` property
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 167 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (testAndDevelopmentOnly lookup), not migrated
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 169 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (productionRuntimeClasspath lookup), not migrated
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 171 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (runtimeClasspath lookup in configureBootJarTask), not migrated
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 184 [Cat-B]: `getMainClass` on `org.gradle.process.JavaExecSpec.mainClass` — JavaPluginAction: `bootJar.getMainClass()` is `BootJar`'s own `Property<String>`, not `JavaExecSpec.mainClass`
  - source: `			bootJar.getMainClass()`
- line 207 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — JavaPluginAction: `javaPluginExtension(project).getSourceSets()` (configureBootRunTask) is `JavaPluginExtension.getSourceSets()`, not migrated
  - source: `			SourceSet mainSourceSet = javaPluginExtension(project).getSourceSets()`
- line 223 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — JavaPluginAction: `javaPluginExtension(project).getSourceSets()` (configureBootTestRunTask) is `JavaPluginExtension.getSourceSets()`, not migrated
  - source: `			SourceSet testSourceSet = javaPluginExtension(project).getSourceSets()`
- line 278 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaPluginAction: `compile.getName()` is `Task.getName()` on a `JavaCompile`, not `IvyArtifact.name`
  - source: `			.filter((candidate) -> candidate.getCompileJavaTaskName().equals(compile.getName()))`
- line 286 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (productionRuntimeClasspath create), not migrated
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 288 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (runtimeClasspath in configureProductionRuntimeClasspathConfiguration), not migrated
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 305 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (developmentOnly create), not migrated
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 309 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (runtimeClasspath in configureDevelopmentOnlyConfiguration), not migrated
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 316 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (testAndDevelopmentOnly create), not migrated
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 320 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (runtimeClasspath in configureTestAndDevelopmentOnlyConfiguration), not migrated
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 323 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (testImplementation lookup), not migrated
  - source: `		Configuration testImplementation = project.getConfigurations()`
- line 361 [Cat-B]: `getAnnotationProcessorPath` on `org.gradle.api.tasks.compile.CompileOptions.annotationProcessorPath` — JavaPluginAction: `CompileOptions.annotationProcessorPath` migrates to `ConfigurableFileCollection`, but this site only does a `!= null` reference check and then calls `.getFiles()`, both of which remain valid on the new type, so no accessor change is needed
  - source: `			Set<File> files = (compile.getOptions().getAnnotationProcessorPath() != null)`
- line 362 [Cat-B]: `getAnnotationProcessorPath` on `org.gradle.api.tasks.compile.CompileOptions.annotationProcessorPath` — JavaPluginAction: `getAnnotationProcessorPath().getFiles()` reads via `getFiles()`, which `ConfigurableFileCollection` still exposes, so the return-type change requires no rewrite here
  - source: `					? compile.getOptions().getAnnotationProcessorPath().getFiles() : compile.getClasspath().getFiles();`
- line 362 [Cat-B]: `getClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — JavaPluginAction: receiver is `JavaCompile` (inheriting `AbstractCompile.classpath`); the new `ConfigurableFileCollection` still supports the `.getFiles()` call used here, so no rewrite is needed
  - source: `					? compile.getOptions().getAnnotationProcessorPath().getFiles() : compile.getClasspath().getFiles();`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/NativeImagePluginAction.java`
- line 56 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — NativeImagePluginAction: `javaPluginExtension.getSourceSets()` is `JavaPluginExtension.getSourceSets()` (SourceSetContainer), not migrated
  - source: `			SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 70 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — NativeImagePluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (nativeImageClasspath lookup), not migrated
  - source: `		Configuration nativeImageClasspath = project.getConfigurations().getByName("nativeImageClasspath");`
- line 81 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — NativeImagePluginAction: `configuration.getName()` is `Configuration.getName()` in isNotDevelopmentOnly, not `IvyArtifact.name`
  - source: `		return !SpringBootPlugin.DEVELOPMENT_ONLY_CONFIGURATION_NAME.equals(configuration.getName())`
- line 82 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — NativeImagePluginAction: `configuration.getName()` (TEST_AND_DEVELOPMENT_ONLY check) is `Configuration.getName()`, not `IvyArtifact.name`
  - source: `				&& !SpringBootPlugin.TEST_AND_DEVELOPMENT_ONLY_CONFIGURATION_NAME.equals(configuration.getName());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ProtobufPluginAction.java`
- line 67 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — ProtobufPluginAction: `project.getConfigurations()` is `Project.getConfigurations()`, a Project method not migrated
  - source: `		project.getConfigurations()`
- line 106 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ProtobufPluginAction: `details.getRequested().getVersion()` is `ModuleVersionSelector.getVersion()`, not `MavenPublication.version`
  - source: `		if ("null".equals(details.getRequested().getVersion())) {`
- line 136 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ProtobufPluginAction: `requested.getName()` is `ModuleVersionSelector.getName()`, not `IvyArtifact.name`
  - source: `			return target().group().equals(requested.getGroup()) && target().module().equals(requested.getName());`
- line 140 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — ProtobufPluginAction: `project.getConfigurations()` is `Project.getConfigurations()` (runtimeClasspath resolution), not migrated
  - source: `			return project.getConfigurations()`
- line 150 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — ProtobufPluginAction: `id.getModule()` is `ModuleComponentIdentifier.getModule()`, not `IvyPublication.module`
  - source: `				.filter((id) -> id.getGroup().equals(source.group()) && id.getModule().equals(source.module()))`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ResolveMainClassName.java`
- line 89 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — ResolveMainClassName: this calls the class's own overloaded `setClasspath(Object)` method (declared in this file), not `Checkstyle.setClasspath`
  - source: `		setClasspath((Object) classpath);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SinglePublishedArtifact.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SinglePublishedArtifact: `this.configuration.getName()` is `Configuration.getName()`, not `IvyArtifact.name`
  - source: `		this.currentArtifact = this.handler.add(this.configuration.getName(), artifact);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SpringBootAotPlugin.java`
- line 82 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — SpringBootAotPlugin: `javaPluginExtension.getSourceSets()` in apply() is `JavaPluginExtension.getSourceSets()`, not migrated
  - source: `			SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 96 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — SpringBootAotPlugin: `javaPluginExtension.getSourceSets()` in configureSourceSet() is `JavaPluginExtension.getSourceSets()`, not migrated
  - source: `		SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 98 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — SpringBootAotPlugin: `sourceSet.getOutput()` is `SourceSet.getOutput()` (SourceSetOutput), not `JacocoTaskExtension.output`
  - source: `			existingSourceSet.setRuntimeClasspath(existingSourceSet.getRuntimeClasspath().plus(sourceSet.getOutput()));`
- line 99 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — SpringBootAotPlugin: `project.getConfigurations()` (compileClasspath attributes) is `Project.getConfigurations()`, not migrated
  - source: `			project.getConfigurations()`
- line 125 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringBootAotPlugin: `aotClasspath.getName()` is `Configuration.getName()` (processAot dependency add), not `IvyArtifact.name`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 125 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — SpringBootAotPlugin: `mainSourceSet.getOutput()` (processAot dependency add) is `SourceSet.getOutput()`, not `JacocoTaskExtension.output`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 126 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — SpringBootAotPlugin: `project.getConfigurations()` (aot compileClasspath lookup) is `Project.getConfigurations()`, not migrated
  - source: `		Configuration compileClasspath = project.getConfigurations()`
- line 131 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringBootAotPlugin: `aotSourceSet.getName()` is `SourceSet.getName()` (resources dir name), not `IvyArtifact.name`
  - source: `			.dir("generated/" + aotSourceSet.getName() + "Resources");`
- line 150 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringBootAotPlugin: `sourceSet.getName()` is `SourceSet.getName()` (sources dir name in configureAotTask), not `IvyArtifact.name`
  - source: `			.set(project.getLayout().getBuildDirectory().dir("generated/" + sourceSet.getName() + "Sources"));`
- line 153 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringBootAotPlugin: `sourceSet.getName()` is `SourceSet.getName()` (classes dir name in configureAotTask), not `IvyArtifact.name`
  - source: `			.set(project.getLayout().getBuildDirectory().dir("generated/" + sourceSet.getName() + "Classes"));`
- line 168 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — SpringBootAotPlugin: `project.getConfigurations()` (base runtimeClasspath lookup in createAotProcessingClasspath) is `Project.getConfigurations()`, not migrated
  - source: `		Configuration base = project.getConfigurations()`
- line 170 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — SpringBootAotPlugin: `project.getConfigurations().create(...)` is `Project.getConfigurations()`, not migrated
  - source: `		return project.getConfigurations().create(taskName + "Classpath", (classpath) -> {`
- line 193 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringBootAotPlugin: `configuration.getName()` in removeDevelopmentOnly is `Configuration.getName()`, not `IvyArtifact.name`
  - source: `			.filter((configuration) -> !developmentOnlyConfigurationNames.contains(configuration.getName()));`
- line 208 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — SpringBootAotPlugin: `project.getConfigurations()` (aotTest compileClasspath lookup) is `Project.getConfigurations()`, not migrated
  - source: `		Configuration compileClasspath = project.getConfigurations()`
- line 213 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringBootAotPlugin: `aotTestSourceSet.getName()` is `SourceSet.getName()` (test resources dir name), not `IvyArtifact.name`
  - source: `			.dir("generated/" + aotTestSourceSet.getName() + "Resources");`
- line 218 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — SpringBootAotPlugin: `testSourceSet.getOutput()` is passed to `ProcessTestAot.setClasspathRoots` and is `SourceSet.getOutput()`, not `JacocoTaskExtension.output`
  - source: `				task.setClasspathRoots(testSourceSet.getOutput());`
- line 222 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringBootAotPlugin: `aotClasspath.getName()` (mainSourceSet dependency add in registerProcessTestAotTask) is `Configuration.getName()`, not `IvyArtifact.name`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 222 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — SpringBootAotPlugin: `mainSourceSet.getOutput()` (dependency add in registerProcessTestAotTask) is `SourceSet.getOutput()`, not `JacocoTaskExtension.output`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(mainSourceSet.getOutput()));`
- line 223 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringBootAotPlugin: `aotClasspath.getName()` (testSourceSet dependency add) is `Configuration.getName()`, not `IvyArtifact.name`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(testSourceSet.getOutput()));`
- line 223 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — SpringBootAotPlugin: `testSourceSet.getOutput()` (testSourceSet dependency add) is `SourceSet.getOutput()`, not `JacocoTaskExtension.output`
  - source: `		project.getDependencies().add(aotClasspath.getName(), project.files(testSourceSet.getOutput()));`
- line 249 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — SpringBootAotPlugin: `javaPluginExtension.getSourceSets()` in repairKotlinPluginDamage is `JavaPluginExtension.getSourceSets()`, not migrated
  - source: `		SourceSetContainer sourceSets = javaPluginExtension.getSourceSets();`
- line 250 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — SpringBootAotPlugin: `project.getConfigurations()` in repairKotlinPluginDamage is `Project.getConfigurations()`, not migrated
  - source: `		Configuration compileClasspath = project.getConfigurations()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/SpringBootPlugin.java`
- line 139 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — SpringBootPlugin: `project.getConfigurations().create(...)` is `Project.getConfigurations()`, a Project method not migrated
  - source: `		Configuration bootArchives = project.getConfigurations().create(BOOT_ARCHIVES_CONFIGURATION_NAME);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/WarPluginAction.java`
- line 73 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — WarPluginAction: `project.getConfigurations()` (developmentOnly) is `Project.getConfigurations()`, not migrated
  - source: `		Configuration developmentOnly = project.getConfigurations()`
- line 75 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — WarPluginAction: `project.getConfigurations()` (testAndDevelopmentOnly) is `Project.getConfigurations()`, not migrated
  - source: `		Configuration testAndDevelopmentOnly = project.getConfigurations()`
- line 77 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — WarPluginAction: `project.getConfigurations()` (productionRuntimeClasspath) is `Project.getConfigurations()`, not migrated
  - source: `		Configuration productionRuntimeClasspath = project.getConfigurations()`
- line 82 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — WarPluginAction: `project.getConfigurations()` (runtimeClasspath) is `Project.getConfigurations()`, not migrated
  - source: `		Configuration runtimeClasspath = project.getConfigurations()`
- line 102 [Cat-B]: `getMainClass` on `org.gradle.process.JavaExecSpec.mainClass` — WarPluginAction: `bootWar.getMainClass()` is `BootWar`'s own `Property<String>`, not `JavaExecSpec.mainClass`
  - source: `				bootWar.getMainClass()`
- line 113 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — WarPluginAction: `project.getConfigurations()` in providedRuntimeConfiguration is `Project.getConfigurations()`, not migrated
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/buildinfo/BuildInfo.java`
- line 52 [Cat-B]: `getExcludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.excludes` — BuildInfo: `getExcludes()` is this task's own abstract `SetProperty<String>` (already a property), not `JacocoTaskExtension.excludes`
  - source: `		this.properties = getProject().getObjects().newInstance(BuildInfoProperties.class, getExcludes());`
- line 53 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BuildInfo: `getName()` is `Task.getName()` used to derive the destination dir, not `IvyArtifact.name`
  - source: `		getDestinationDir().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 85 [Cat-B]: `getDestinationDir` on `org.gradle.api.tasks.javadoc.Groovydoc.destinationDir` — BuildInfo: `getDestinationDir()` is this task's own abstract `DirectoryProperty` (resolved via `.getAsFile().get()`), not `Groovydoc.destinationDir`
  - source: `			File outputFile = new File(getDestinationDir().getAsFile().get(), getFilename().get());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/buildinfo/BuildInfoProperties.java`
- line 57 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BuildInfoProperties: `project.getVersion()` is `Project.getVersion()`, a Project method not migrated
  - source: `		getVersion().convention(project.provider(() -> project.getVersion().toString()));`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootArchiveSupport.java`
- line 190 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — BootArchiveSupport: `details.getFile()` is `FileCopyDetails.getFile()`, not `PublicationArtifact.file`
  - source: `		if (!isZip(details.getFile())) {`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootBuildImage.java`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BootBuildImage: `getProject().getName()` is `Project.getName()`, not `IvyArtifact.name`
  - source: `		this.projectName = getProject().getName();`
- line 91 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BootBuildImage: `project.getVersion()` is `Project.getVersion()`, not `MavenPublication.version`
  - source: `			.convention(project.provider(() -> project.getVersion().toString()));`
- line 109 [Cat-B]: `getEnvironment` on `org.gradle.process.ProcessForkOptions.environment` — BootBuildImage: `getEnvironment()` is this task's own abstract `MapProperty<String, String>` (already supports `putAll`), not `ProcessForkOptions.environment`
  - source: `		getEffectiveEnvironment().putAll(getEnvironment());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/BootZipCopyAction.java`
- line 172 [Cat-A]: `setEncoding` on `org.gradle.api.tasks.WriteProperties.encoding` — BootZipCopyAction: `zipOutputStream` is a commons-compress `ZipArchiveOutputStream`, so `setEncoding` is its method, not `WriteProperties.encoding`
  - source: `			zipOutputStream.setEncoding(this.encoding);`
- line 327 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BootZipCopyAction: `library.getName()` is on a `JarModeLibrary`/`Library` domain object, not `IvyArtifact.name`
  - source: `			String name = location + library.getName();`
- line 346 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — BootZipCopyAction: `writtenLibrary.getFile()` is `FileCopyDetails.getFile()`, not `PublicationArtifact.file`
  - source: `				if (FileUtils.isSignedJarFile(writtenLibrary.getFile())) {`
- line 369 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — BootZipCopyAction: `entry.getValue().getFile()` is `FileCopyDetails.getFile()` from the writtenLibraries map, not `PublicationArtifact.file`
  - source: `					.find(entry.getValue().getFile());`
- line 590 [Cat-A]: `setComment` on `org.gradle.api.tasks.WriteProperties.comment` — BootZipCopyAction: `entry` is a commons-compress `ZipArchiveEntry`, so `setComment` is its method, not `WriteProperties.comment`
  - source: `				entry.setComment("UNPACK");`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/DockerSpec.java`
- line 221 [Cat-B]: `getUrl` on `org.gradle.api.artifacts.repositories.UrlArtifactRepository.url` — DockerSpec: `getUrl()` is the inner registry spec's own abstract `Property<String>` passed to `nonePresent(Property<?>...)`, not `UrlArtifactRepository.url`
  - source: `			return nonePresent(getUsername(), getPassword(), getUrl(), getEmail(), getToken());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LayerResolver.java`
- line 80 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — LayerResolver: `details.getFile()` is `FileCopyDetails.getFile()`, not `PublicationArtifact.file`
  - source: `		File file = details.getFile();`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LayeredSpec.java`
- line 303 [Cat-B]: `getIncludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.includes` — LayeredSpec: `getIncludes()` is `IntoLayerSpec`'s own `List<String>` getter, not `JacocoTaskExtension.includes`
  - source: `			List<ContentFilter<Library>> includeFilters = getIncludes().stream()`
- line 309 [Cat-B]: `getExcludes` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.excludes` — LayeredSpec: `getExcludes()` is `IntoLayerSpec`'s own `List<String>` getter, not `JacocoTaskExtension.excludes`
  - source: `			List<ContentFilter<Library>> excludeFilters = getExcludes().stream()`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/LoaderZipEntries.java`
- line 62 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — LoaderZipEntries: `entry.getName()` is `java.util.zip.ZipEntry.getName()`, not `IvyArtifact.name`
  - source: `				if (entry.isDirectory() && !entry.getName().equals("META-INF/")) {`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — LoaderZipEntries: `entry.getName().endsWith(".class")` is `java.util.zip.ZipEntry.getName()`, not `IvyArtifact.name`
  - source: `				else if (entry.getName().endsWith(".class") || entry.getName().startsWith("META-INF/services/")) {`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — LoaderZipEntries: `entry.getName().startsWith("META-INF/services/")` is `java.util.zip.ZipEntry.getName()`, not `IvyArtifact.name`
  - source: `				else if (entry.getName().endsWith(".class") || entry.getName().startsWith("META-INF/services/")) {`
- line 116 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — LoaderZipEntries: `entry.getName()` in WrittenEntries.addDirectory is `java.util.zip.ZipEntry.getName()`, not `IvyArtifact.name`
  - source: `			this.directories.add(entry.getName());`
- line 120 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — LoaderZipEntries: `entry.getName()` in WrittenEntries.addFile is `java.util.zip.ZipEntry.getName()`, not `IvyArtifact.name`
  - source: `			this.files.add(entry.getName());`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/bundling/ResolvedDependencies.java`
- line 73 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ResolvedDependencies: `project.getName()` is `Project.getName()`, not `IvyArtifact.name`
  - source: `		return LibraryCoordinates.of(Objects.toString(project.getGroup()), project.getName(),`
- line 74 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ResolvedDependencies: `project.getVersion()` is `Project.getVersion()`, not `MavenPublication.version`
  - source: `				Objects.toString(project.getVersion()));`
- line 102 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — ResolvedDependencies: `moduleId.getModule()` is `ModuleComponentIdentifier.getModule()`, not `IvyPublication.module`
  - source: `					LibraryCoordinates.of(moduleId.getGroup(), moduleId.getModule(), moduleId.getVersion()), false);`
- line 102 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ResolvedDependencies: `moduleId.getVersion()` is `ModuleComponentIdentifier.getVersion()`, not `MavenPublication.version`
  - source: `					LibraryCoordinates.of(moduleId.getGroup(), moduleId.getModule(), moduleId.getVersion()), false);`

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/run/BootRun.java`
- line 60 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — BootRun: `sourceSet.getOutput()` is `SourceSet.getOutput()` (SourceSetOutput), not `JacocoTaskExtension.output`
  - source: `		File resourcesDir = sourceSet.getOutput().getResourcesDir();`

### `build-plugin/spring-boot-gradle-plugin/src/test/java/org/springframework/boot/gradle/tasks/buildinfo/BuildInfoTests.java`
- line 111 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BuildInfoTests: `task.getProject().setVersion("1.2.3")` is `Project.setVersion()`, not `MavenPublication.version`
  - source: `		task.getProject().setVersion("1.2.3");`

### `build-plugin/spring-boot-gradle-plugin/src/test/java/org/springframework/boot/gradle/tasks/bundling/AbstractBootArchiveTests.java`
- line 148 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — AbstractBootArchiveTests: `this.project.setVersion("1.0.0")` (whenProjectVersionIsSet test) is `Project.setVersion()`, not `MavenPublication.version`
  - source: `		this.project.setVersion("1.0.0");`
- line 158 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — AbstractBootArchiveTests: `this.project.setVersion("1.0.0")` (whenImplementationVersionIsCustomized test) is `Project.setVersion()`, not `MavenPublication.version`
  - source: `		this.project.setVersion("1.0.0");`
- line 221 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — AbstractBootArchiveTests: `this.task` is `T extends Jar & BootArchive`, so `setClasspath(FileCollection)` is Spring Boot's own `BootArchive.setClasspath`, not `Checkstyle.classpath`
  - source: `		this.task.setClasspath(this.task.getProject().files(jarFile("two.jar")));`
- line 233 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — AbstractBootArchiveTests: `this.task.setClasspath(Object)` resolves to Spring Boot's own `BootArchive.setClasspath(Object)` overload, not `Checkstyle.classpath`
  - source: `		this.task.setClasspath(jarFile("two.jar"));`

### `build-plugin/spring-boot-gradle-plugin/src/test/java/org/springframework/boot/gradle/tasks/bundling/BootBuildImageTests.java`
- line 76 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BootBuildImageTests: `this.project.setVersion("1.2.3")` (whenProjectVersionIsSpecified test) is `Project.setVersion()`, not `MavenPublication.version`
  - source: `		this.project.setVersion("1.2.3");`
- line 87 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BootBuildImageTests: `this.project.setVersion("1.2.3")` (whenImageNameIsSpecified test) is `Project.setVersion()`, not `MavenPublication.version`
  - source: `		this.project.setVersion("1.2.3");`

### `gradle/plugins/cycle-detection-plugin/src/main/java/org/springframework/boot/build/cycledetection/CycleDetectionPlugin.java`
- line 91 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — CycleDetectionPlugin: `project1.getPath()` is `Project.getPath()`, not `EarModule.path`
  - source: `		Matcher matcher = layerPattern.matcher(project1.getPath());`

### `test-support/spring-boot-gradle-test-support/src/main/java/org/springframework/boot/testsupport/gradle/testkit/GradleBuild.java`
- line 100 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — GradleBuild: `this.dsl.getExtension()` (endsWith check) is on the custom `Dsl` type, not `IvyArtifact.extension`
  - source: `		this.script = script.endsWith(this.dsl.getExtension()) ? script : script + this.dsl.getExtension();`
- line 100 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — GradleBuild: `this.dsl.getExtension()` (concatenation) is on the custom `Dsl` type, not `IvyArtifact.extension`
  - source: `		this.script = script.endsWith(this.dsl.getExtension()) ? script : script + this.dsl.getExtension();`
- line 150 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — GradleBuild: `result.getOutput()` is the Gradle TestKit `BuildResult.getOutput()`, not `JacocoTaskExtension.output`
  - source: `				String buildOutput = result.getOutput();`
- line 175 [Cat-B]: `getExtension` on `org.gradle.api.publish.ivy.IvyArtifact.extension` — GradleBuild: `this.dsl.getExtension()` (copyTransformedScript) is on the custom `Dsl` type, not `IvyArtifact.extension`
  - source: `		copyTransformedScript(this.script, new File(this.projectDir, "build" + this.dsl.getExtension()));`

### `test-support/spring-boot-gradle-test-support/src/main/java/org/springframework/boot/testsupport/gradle/testkit/GradleVersions.java`
- line 40 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — GradleVersions: `GradleVersion.current().getVersion()` is `org.gradle.util.GradleVersion.getVersion()`, not `MavenPublication.version`
  - source: `			return Arrays.asList("9.0.0", GradleVersion.current().getVersion());`
- line 42 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — GradleVersions: `GradleVersion.current().getVersion()` is `org.gradle.util.GradleVersion.getVersion()`, not `MavenPublication.version`
  - source: `		return Arrays.asList("8.14.3", "9.0.0", GradleVersion.current().getVersion());`

### `system-test/spring-boot-image-system-tests/build.gradle`
- line 41 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — spring-boot-image-system-tests build.gradle: `project.getVersion()` is `Project.getVersion()` (Object), not `MavenPublication.version`
  - source: `		systemProperty "springBootVersion", project.getVersion()`

### `buildSrc/src/main/java/org/springframework/boot/build/AntoraConventions.java`
- line 83 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — AntoraConventions: receiver is the `project` (org.gradle.api.Project), whose getConfigurations() is not lazy-migrated
  - source: `		Configuration resolvedBom = project.getConfigurations().create("resolveBom");`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — AntoraConventions: `resolvedBom` is an org.gradle.api.artifacts.Configuration; Configuration.getName() returns a plain String and is unchanged
  - source: `			.add(resolvedBom.getName(), project.getDependencies()`
- line 104 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — AntoraConventions: `task` is the custom CheckJavadocMacros task whose setSource(FileCollection) is its own plain field setter, not a Javadoc options property
  - source: `					task.setSource(project.files(ANTORA_SOURCE_DIR));`
- line 105 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — AntoraConventions: `task` is the CheckJavadocMacros task; Task.getName() is unchanged
  - source: `					task.getOutputDirectory().set(project.getLayout().getBuildDirectory().dir(task.getName()));`
- line 110 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — AntoraConventions: receiver is JavaPluginExtension, whose getSourceSets() returns SourceSetContainer and is not migrated
  - source: `				.getSourceSets()`
- line 113 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — AntoraConventions: `project.getConfigurations().create("javadocMacros", ...)` is a Project call, not lazy-migrated
  - source: `			Configuration javadocMacros = project.getConfigurations().create("javadocMacros", (configuration) -> {`
- line 114 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — AntoraConventions: `project.getConfigurations().getByName(...)` extendsFrom lookup is a Project call, not migrated
  - source: `				configuration.extendsFrom(project.getConfigurations().getByName(runtimeClasspathConfigurationName));`
- line 121 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — AntoraConventions: `macrosTask` is CheckJavadocMacros, whose setClasspath(FileCollection) is its own plain field setter, not Checkstyle.classpath
  - source: `			checkAntoraJavadocMacros.configure((macrosTask) -> macrosTask.setClasspath(javadocMacros));`
- line 128 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — AntoraConventions: `generateAntoraPlaybookTask` is the custom GenerateAntoraPlaybook task; getOutputFile() is already a RegularFileProperty being set lazily
  - source: `		generateAntoraPlaybookTask.getOutputFile()`

### `buildSrc/src/main/java/org/springframework/boot/build/DeployedPlugin.java`
- line 48 [Cat-A]: `isEnabled` on `org.gradle.caching.configuration.BuildCache.enabled` — DeployedPlugin: receiver is a `Jar` task; Task.isEnabled() is a Task-only accessor that is not lazy-migrated
  - source: `			if (((Jar) project.getTasks().getByName(JavaPlugin.JAR_TASK_NAME)).isEnabled()) {`
- line 50 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — DeployedPlugin: `component` is a SoftwareComponent in the components matching predicate; getName() returns a plain String
  - source: `					.matching((component) -> component.getName().equals("java"))`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — DeployedPlugin: `component` is a SoftwareComponent (javaPlatform match); getName() is unchanged
  - source: `				.matching((component) -> component.getName().equals("javaPlatform"))`

### `buildSrc/src/main/java/org/springframework/boot/build/EclipseConventions.java`
- line 68 [Cat-A]: `setOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — EclipseConventions: `task` is EclipseSynchronizeResourceSettings extending org.gradle.plugins.ide.api.PropertiesGeneratorTask, whose setOutputFile(File) is not in the migrated ConventionReportTask hierarchy
  - source: `			task.setOutputFile(project.file(".settings/org.eclipse.core.resources.prefs"));`
- line 79 [Cat-A]: `setOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — EclipseConventions: `task` is EclipseSynchronizeJdtSettings (PropertiesGeneratorTask subclass); its setOutputFile(File) is GeneratorTask's, unrelated to ConventionReportTask
  - source: `			task.setOutputFile(project.file(".settings/org.eclipse.jdt.core.prefs"));`
- line 106 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — EclipseConventions: `getJava()` returns the custom SystemRequirementsExtension Java spec; getVersion() is its own String accessor, not a MavenPublication
  - source: `			model.getJdt().setJavaRuntimeName("JavaSE-" + this.systemRequirements.getJava().getVersion());`
- line 111 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — EclipseConventions: `library` is org.gradle.plugins.ide.eclipse.model.Library; getPath() returns a plain String and is not an EarModule
  - source: `		return (entry instanceof Library library) && isKotlinPluginContributedBuildDirectory(library.getPath())`

### `buildSrc/src/main/java/org/springframework/boot/build/ExtractResources.java`
- line 71 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — ExtractResources: getDestinationDirectory() is this task's own abstract DirectoryProperty (declared in this file), already lazy; not AbstractCompile
  - source: `					new FileWriter(getDestinationDirectory().file(resourceName).get().getAsFile()));`

### `buildSrc/src/main/java/org/springframework/boot/build/JavaConventions.java`
- line 171 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — JavaConventions: `project.getVersion()` is a Project accessor returning Object, not a MavenPublication property
  - source: `				task.getProperties().put("version", project.getVersion().toString());`
- line 184 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `project.getName()` is a Project accessor returning a String (Automatic-Module-Name attribute)
  - source: `				attributes.put("Automatic-Module-Name", project.getName().replace("-", "."));`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — JavaConventions: `getJava()` is the custom SystemRequirementsExtension Java spec; getVersion() is its own accessor (Build-Jdk-Spec)
  - source: `				attributes.put("Build-Jdk-Spec", this.systemRequirements.getJava().getVersion());`
- line 190 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — JavaConventions: `project.getVersion()` is a Project accessor (Implementation-Version attribute), not MavenPublication
  - source: `				attributes.put("Implementation-Version", project.getVersion());`
- line 198 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `jar` is a `Jar` task; Task.getName() is unchanged (sources-jar name check)
  - source: `		if (sourceJarTaskNames.contains(jar.getName())) {`
- line 199 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `project.getName()` is a Project accessor used to build the "Source for ..." title
  - source: `			return "Source for " + project.getName();`
- line 201 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `jar` is a `Jar` task; Task.getName() is unchanged (javadoc-jar name check)
  - source: `		if (javadocJarTaskNames.contains(jar.getName())) {`
- line 202 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `project.getName()` is a Project accessor used to build the "Javadoc for ..." title
  - source: `			return "Javadoc for " + project.getName();`
- line 204 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — JavaConventions: `project.getDescription()` is a Project accessor returning String, not a PluginDeclaration
  - source: `		return project.getDescription();`
- line 253 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `javadoc` is an org.gradle.api.tasks.javadoc.Javadoc task; Task.getName() is unchanged
  - source: `			if (!javadoc.getName().contains("aggregated")) {`
- line 312 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — JavaConventions: `candidate` is a FileTreeElement; getFile() returns java.io.File, not a PublicationArtifact
  - source: `		String path = StringUtils.cleanPath(candidate.getFile().getPath());`
- line 312 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — JavaConventions: getPath() here is java.io.File.getPath() on the FileTreeElement's file, not an EarModule
  - source: `		String path = StringUtils.cleanPath(candidate.getFile().getPath());`
- line 317 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaConventions: `project.getConfigurations()` (dependency-management setup) is a Project accessor, not migrated
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`
- line 324 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `configuration` is a Configuration in a matching predicate; getName() returns a plain String (Classpath suffix check)
  - source: `			.matching((configuration) -> (configuration.getName().endsWith("Classpath")`
- line 325 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `configuration` is a Configuration; getName() compared to ANNOTATION_PROCESSOR_CONFIGURATION_NAME, not IvyArtifact
  - source: `					|| JavaPlugin.ANNOTATION_PROCESSOR_CONFIGURATION_NAME.equals(configuration.getName()))`
- line 326 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `configuration` is a Configuration; getName() dokka substring check, not IvyArtifact
  - source: `					&& (!configuration.getName().contains("dokka")))`
- line 350 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — JavaConventions: `project.getConfigurations()` (prohibited-dependency checks) is a Project accessor, not migrated
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`
- line 360 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `classpath` is a Configuration; getName() builds the check task name, not IvyArtifact
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForProhibitedDependencies"),`
- line 361 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — JavaConventions: `task` is the custom CheckClasspathForProhibitedDependencies task whose setClasspath(Configuration) is its own method, not Checkstyle
  - source: `					CheckClasspathForProhibitedDependencies.class, (task) -> task.setClasspath(classpath));`
- line 366 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — JavaConventions: receiver is JavaPluginExtension; getSourceSets() returns SourceSetContainer and is not migrated
  - source: `		SourceSetContainer sourceSets = project.getExtensions().getByType(JavaPluginExtension.class).getSourceSets();`
- line 367 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — JavaConventions: `sourceSet` is a SourceSet in a matching predicate; getName() compared to MAIN_SOURCE_SET_NAME
  - source: `		sourceSets.matching((sourceSet) -> SourceSet.MAIN_SOURCE_SET_NAME.equals(sourceSet.getName()))`
- line 373 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — JavaConventions: `task` is CheckAotFactories (extends CheckFactoriesFile) whose setClasspath(Object) is its own method, not Checkstyle
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`
- line 373 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — JavaConventions: `main` is a SourceSet; getOutput() returns SourceSetOutput (feeding CheckAotFactories), not a JacocoTaskExtension
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`
- line 380 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — JavaConventions: `task` is CheckSpringFactories (extends CheckFactoriesFile) whose setClasspath(Object) is its own method, not Checkstyle
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`
- line 380 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — JavaConventions: `main` is a SourceSet; getOutput() returns SourceSetOutput (feeding CheckSpringFactories), not a JacocoTaskExtension
  - source: `						task.setClasspath(main.getOutput().getClassesDirs());`

### `buildSrc/src/main/java/org/springframework/boot/build/KotlinConventions.java`
- line 80 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — KotlinConventions: `sourceSet` is a Dokka source set (DokkaSourceSetSpec); getName() returns a plain String, not IvyArtifact
  - source: `			if (SourceSet.MAIN_SOURCE_SET_NAME.equals(sourceSet.getName())) {`
- line 82 [Cat-B]: `getClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — KotlinConventions: `sourceSet` is a Dokka source set; getClasspath() returns its own ConfigurableFileCollection (`.from(...)` appended), not Checkstyle.classpath
  - source: `				sourceSet.getClasspath()`
- line 86 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — KotlinConventions: receiver is a Gradle SourceSet from SourceSetContainer; getOutput() returns SourceSetOutput, not a JacocoTaskExtension
  - source: `						.getOutput());`
- line 111 [Cat-B]: `getTarget` on `org.gradle.api.tasks.ant.AntTarget.target` — KotlinConventions: `JVM_TARGET` is the Kotlin JvmTarget enum; getTarget() is its own accessor, not an AntTarget
  - source: `			.configureEach((task) -> task.getJvmTarget().set(JVM_TARGET.getTarget()));`

### `buildSrc/src/main/java/org/springframework/boot/build/MavenPublishingConventions.java`
- line 72 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenPublishingConventions: `mavenRepository` is a MavenArtifactRepository; its setName(String) is an ArtifactRepository accessor that is not lazy-migrated (no `name` property in the migration data)
  - source: `					mavenRepository.setName("deployment");`
- line 158 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenPublishingConventions: `project.getName()` is a Project accessor compared to "spring-boot-starter-parent"
  - source: `		return "spring-boot-starter-parent".equals(project.getName())`
- line 159 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenPublishingConventions: `project.getName()` is a Project accessor compared to "spring-boot-dependencies"
  - source: `				|| "spring-boot-dependencies".equals(project.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/MavenRepositoryPlugin.java`
- line 64 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenRepositoryPlugin: `mavenRepository` is a MavenArtifactRepository; setName(String) is an ArtifactRepository accessor with no lazy-property migration
  - source: `			mavenRepository.setName("project");`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenRepositoryPlugin: `task` is a Task in a matching predicate; Task.getName() compared to PUBLISH_TO_PROJECT_REPOSITORY_TASK_NAME
  - source: `			.matching((task) -> task.getName().equals(PUBLISH_TO_PROJECT_REPOSITORY_TASK_NAME))`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenRepositoryPlugin: `task` is a Task; Task.getName() compared to "publishPluginMavenPublicationToProjectRepository"
  - source: `			.matching((task) -> task.getName().equals("publishPluginMavenPublicationToProjectRepository"))`
- line 77 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenRepositoryPlugin: `project.getConfigurations().create(...)` is a Project accessor, not migrated
  - source: `		Configuration projectRepository = project.getConfigurations().create(MAVEN_REPOSITORY_CONFIGURATION_NAME);`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenRepositoryPlugin: `projectRepository` is a Configuration; getName() returns a plain String for the artifact registration
  - source: `			.add(projectRepository.getName(), repositoryLocation, (artifact) -> artifact.builtBy(publishTask));`
- line 97 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenRepositoryPlugin: `project.getConfigurations().getByName(...)` (project-dependency copy) is a Project accessor, not migrated
  - source: `		project.getConfigurations()`
- line 112 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenRepositoryPlugin: `project.getConfigurations().getByName(...)` (platform-dependency copy) is a Project accessor, not migrated
  - source: `		project.getConfigurations()`
- line 118 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenRepositoryPlugin: `category` is a Category attribute value; getName() compared to REGULAR_PLATFORM, not IvyArtifact
  - source: `				return Category.REGULAR_PLATFORM.equals(category.getName());`
- line 122 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenRepositoryPlugin: `dependency` is a ModuleDependency; getName() returns its module name String for the coordinate
  - source: `					.create(dependency.getGroup() + ":" + dependency.getName() + ":" + dependency.getVersion());`
- line 122 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MavenRepositoryPlugin: `dependency` is a ModuleDependency; getVersion() returns its version String, not a MavenPublication
  - source: `					.create(dependency.getGroup() + ":" + dependency.getName() + ":" + dependency.getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/NoHttpConventions.java`
- line 42 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — NoHttpConventions: `extension` is the third-party io.spring.nohttp NoHttpExtension; getSource() returns a ConfigurableFileTree, not Javadoc options
  - source: `		ConfigurableFileTree source = extension.getSource();`

### `buildSrc/src/main/java/org/springframework/boot/build/RepositoryTransformersExtension.java`
- line 60 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — RepositoryTransformersExtension: `repository` is a MavenArtifactRepository; its getName() returns a plain String and is not lazy-migrated
  - source: `				String name = repository.getName();`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — RepositoryTransformersExtension: `repository` is a MavenArtifactRepository; getName() startsWith("spring-commercial-") check, repository name not migrated
  - source: `				if (repository.getName().startsWith("spring-commercial-")) {`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — RepositoryTransformersExtension: `repository` is a MavenArtifactRepository; getName() endsWith("-snapshot") check, repository name not migrated
  - source: `		boolean snapshots = repository.getName().endsWith("-snapshot");`
- line 90 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — RepositoryTransformersExtension: `repository` is a MavenArtifactRepository; getName() emitted as the <id> XML value, repository name not migrated
  - source: `		xml.append("%s\t<id>%s</id>%n".formatted(indent, repository.getName()));`
- line 125 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — RepositoryTransformersExtension: `repository` is a MavenArtifactRepository in the snapshot sort comparator; getName() not migrated
  - source: `		Function<MavenArtifactRepository, Boolean> bySnapshots = (repository) -> repository.getName()`
- line 133 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — RepositoryTransformersExtension: `repository` is a MavenArtifactRepository in isSpringRepository; getName() startsWith("spring-") check, name not migrated
  - source: `		return (repository.getName().startsWith("spring-"));`

### `buildSrc/src/main/java/org/springframework/boot/build/SyncAppSource.java`
- line 42 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — SyncAppSource: `getProject().getVersion()` is a Project accessor returning Object, not a MavenPublication
  - source: `		getPluginVersion().convention(getProject().provider(() -> getProject().getVersion().toString()));`
- line 59 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — SyncAppSource: getDestinationDirectory() is this task's own abstract DirectoryProperty (declared in this file) passed to CopySpec.into, not AbstractCompile
  - source: `			copySpec.into(getDestinationDirectory());`

### `buildSrc/src/main/java/org/springframework/boot/build/TestFixturesConventions.java`
- line 41 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — TestFixturesConventions: `project.getConfigurations()` is a Project accessor used to look up the test-fixtures elements, not migrated
  - source: `		ConfigurationContainer configurations = project.getConfigurations();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomExtension.java`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomExtension: receiver is `project` (org.gradle.api.Project), whose getName() is a Project-own method not in the lazy-property set
  - source: `		this.id = "%s:%s:%s".formatted(project.getGroup(), project.getName(), project.getVersion());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomExtension: receiver is `project` (org.gradle.api.Project), whose getVersion() returns Object and is not migrated
  - source: `		this.id = "%s:%s:%s".formatted(project.getGroup(), project.getName(), project.getVersion());`
- line 98 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomExtension: receiver is Spring Boot's own `Library`, whose getName() returns plain String
  - source: `			.filter((library) -> library.getName().equals(name))`
- line 175 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomExtension: `library.getVersion()` returns Spring Boot `Library.LibraryVersion`, then `.getVersion()` returns DependencyVersion (addLibrary)
  - source: `			this.properties.put(versionProperty, library.getVersion().getVersion());`
- line 175 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomExtension: inner `LibraryVersion.getVersion()` returns DependencyVersion, a plain domain type (addLibrary properties.put)
  - source: `			this.properties.put(versionProperty, library.getVersion().getVersion());`
- line 177 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — BomExtension: `library.getGroups()` returns plain `List<Library.Group>`
  - source: `		for (Group group : library.getGroups()) {`
- line 178 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — BomExtension: `group.getModules()` returns plain `List<Library.Module>`
  - source: `			for (Module module : group.getModules()) {`
- line 189 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomExtension: `group.getId()` is Spring Boot `Library.Group`, returns plain String (putArtifactVersionProperty call)
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 189 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomExtension: `module.getName()` is Spring Boot `Library.Module`, returns plain String
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 189 [Cat-B]: `getClassifier` on `org.gradle.api.publish.ivy.IvyArtifact.classifier` — BomExtension: `module.getClassifier()` is Spring Boot `Library.Module`, returns plain String
  - source: `		putArtifactVersionProperty(group.getId(), module.getName(), module.getClassifier(), versionProperty);`
- line 190 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomExtension: `group.getId()` on Spring Boot `Library.Group` (createDependencyNotation call)
  - source: `		String constraint = createDependencyNotation(group.getId(), module.getName(),`
- line 190 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomExtension: `module.getName()` on Spring Boot `Library.Module` (createDependencyNotation arg)
  - source: `		String constraint = createDependencyNotation(group.getId(), module.getName(),`
- line 191 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomExtension: `library.getVersion()` is Spring Boot `Library.LibraryVersion` (addModule constraint)
  - source: `				library.getVersion().getVersion());`
- line 191 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomExtension: chained `LibraryVersion.getVersion()` returns DependencyVersion (addModule constraint)
  - source: `				library.getVersion().getVersion());`
- line 197 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomExtension: `group.getId()` on Spring Boot `Library.Group` (addBomImport putArtifactVersionProperty)
  - source: `		putArtifactVersionProperty(group.getId(), bomImport, versionProperty);`
- line 198 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomExtension: `group.getId()` on Spring Boot `Library.Group` (addBomImport createDependencyNotation)
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`
- line 198 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomExtension: `library.getVersion()` is Spring Boot `Library.LibraryVersion` (addBomImport)
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`
- line 198 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomExtension: chained `LibraryVersion.getVersion()` returns DependencyVersion (addBomImport bomDependency)
  - source: `		String bomDependency = createDependencyNotation(group.getId(), bomImport, library.getVersion().getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomPlugin.java`
- line 72 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — BomPlugin: receiver is `project` (org.gradle.api.Project), getConfigurations() is a Project-own method not migrated
  - source: `		Configuration resolvedBomConfiguration = project.getConfigurations().create("resolvedBom");`
- line 74 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomPlugin: `resolvedBomConfiguration.getName()` on org.gradle.api.artifacts.Configuration, whose getName() is not in the lazy-property set
  - source: `			.add(resolvedBomConfiguration.getName(), createResolvedBom.map(CreateResolvedBom::getOutputFile),`
- line 80 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — BomPlugin: receiver is `project` (org.gradle.api.Project), apiEnforced configuration lookup
  - source: `		Configuration apiEnforced = project.getConfigurations()`
- line 86 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — BomPlugin: receiver is `project` (org.gradle.api.Project), configureEach over configurations
  - source: `		project.getConfigurations()`
- line 89 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — BomPlugin: receiver is `project` (org.gradle.api.Project), second configurations container access
  - source: `		project.getConfigurations()`
- line 119 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — BomPlugin: `this.bom.getProperties()` on Spring Boot `BomExtension`, returns plain `Map<String, DependencyVersion>`
  - source: `				this.bom.getProperties().forEach(properties::appendNode);`
- line 169 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — BomPlugin: `library.getGroups()` on Spring Boot `Library` (addExclusionsToManagedDependencies)
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 170 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomPlugin: `group.getId()` on Spring Boot `Library.Group` (addExclusionsToManagedDependencies)
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 171 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — BomPlugin: `group.getModules()` on Spring Boot `Library.Group` (addExclusionsToManagedDependencies)
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 172 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomPlugin: `module.getName()` on Spring Boot `Library.Module` (addExclusionsToManagedDependencies)
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 177 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — BomPlugin: `exclusion.getGroupId()` on Spring Boot `Library.Exclusion`, returns plain String
  - source: `							node.appendNode("groupId", exclusion.getGroupId());`
- line 178 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — BomPlugin: `exclusion.getArtifactId()` on Spring Boot `Library.Exclusion`, returns plain String
  - source: `							node.appendNode("artifactId", exclusion.getArtifactId());`
- line 192 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — BomPlugin: `library.getGroups()` on Spring Boot `Library` (addTypesToManagedDependencies)
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 193 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomPlugin: `group.getId()` on Spring Boot `Library.Group` (addTypesToManagedDependencies)
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 194 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — BomPlugin: `group.getModules()` on Spring Boot `Library.Group` (addTypesToManagedDependencies)
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 195 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomPlugin: `module.getName()` on Spring Boot `Library.Module` (addTypesToManagedDependencies)
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 221 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — BomPlugin: `library.getGroups()` on Spring Boot `Library` (addClassifiedManagedDependencies)
  - source: `						.flatMap((library) -> library.getGroups().stream())`
- line 222 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomPlugin: `group.getId()` on Spring Boot `Library.Group` (addClassifiedManagedDependencies)
  - source: `						.filter((group) -> group.getId().equals(groupId))`
- line 223 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — BomPlugin: `group.getModules()` on Spring Boot `Library.Group` (addClassifiedManagedDependencies)
  - source: `						.flatMap((group) -> group.getModules().stream())`
- line 224 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomPlugin: `module.getName()` on Spring Boot `Library.Module` (addClassifiedManagedDependencies)
  - source: `						.filter((module) -> module.getName().equals(artifactId))`
- line 249 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — BomPlugin: `library.getGroups()` on Spring Boot `Library` (addPluginManagement loop)
  - source: `				for (Group group : library.getGroups()) {`
- line 253 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomPlugin: `group.getId()` on Spring Boot `Library.Group` (addPluginManagement appendNode)
  - source: `						plugin.appendNode("groupId", group.getId());`
- line 257 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomPlugin: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (addPluginManagement)
  - source: `								: library.getVersion().getVersion().toString();`
- line 257 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomPlugin: chained `LibraryVersion.getVersion()` returns DependencyVersion (addPluginManagement value)
  - source: `								: library.getVersion().getVersion().toString();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomResolver.java`
- line 83 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — BomResolver: `library.getGroups()` on Spring Boot `Library` (resolve loop)
  - source: `			for (Group group : library.getGroups()) {`
- line 84 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — BomResolver: `group.getModules()` on Spring Boot `Library.Group` (resolve loop)
  - source: `				for (Module module : group.getModules()) {`
- line 85 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomResolver: `group.getId()` on Spring Boot `Library.Group` (new Id construction)
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomResolver: `module.getName()` on Spring Boot `Library.Module` (new Id construction)
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomResolver: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (new Id construction)
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomResolver: chained `LibraryVersion.getVersion()` returns DependencyVersion (new Id construction)
  - source: `					Id id = new Id(group.getId(), module.getName(), library.getVersion().getVersion().toString());`
- line 90 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomResolver: `group.getId()` on Spring Boot `Library.Group` (bom coordinate formatting)
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 90 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomResolver: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (bom coordinate formatting)
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 90 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomResolver: chained `LibraryVersion.getVersion()` returns DependencyVersion (bom coordinate formatting)
  - source: `							"%s:%s:%s".formatted(group.getId(), imported.name(), library.getVersion().getVersion())));`
- line 97 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BomResolver: `library.getName()` on Spring Boot `Library` (ResolvedLibrary construction)
  - source: `			ResolvedLibrary resolvedLibrary = new ResolvedLibrary(library.getName(),`
- line 98 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomResolver: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (ResolvedLibrary construction)
  - source: `					library.getVersion().getVersion().toString(), library.getVersionProperty(), managedDependencies,`
- line 98 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — BomResolver: chained `LibraryVersion.getVersion()` returns DependencyVersion (ResolvedLibrary construction)
  - source: `					library.getVersion().getVersion().toString(), library.getVersionProperty(), managedDependencies,`
- line 102 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — BomResolver: `bomExtension.getId()` on Spring Boot `BomExtension`, returns plain String
  - source: `		String[] idComponents = bomExtension.getId().split(":");`
- line 124 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — BomResolver: receiver is org.gradle.api.artifacts.ResolvedArtifact, whose getFile() is not in the lazy-property set
  - source: `		return artifacts.iterator().next().getFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CheckBom.java`
- line 75 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — CheckBom: receiver is `getProject()` (org.gradle.api.Project), getConfigurations() is a Project-own method not migrated
  - source: `		ConfigurationContainer configurations = getProject().getConfigurations();`
- line 108 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckBom: `library.getName()` on Spring Boot `Library` (checkLibrary error)
  - source: `			errors.add(library.getName());`
- line 136 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — CheckBom: `library.getGroups()` on Spring Boot `Library` (CheckExclusions)
  - source: `			for (Group group : library.getGroups()) {`
- line 137 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — CheckBom: `group.getModules()` on Spring Boot `Library.Group` (CheckExclusions)
  - source: `				for (Module module : group.getModules()) {`
- line 139 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — CheckBom: `group.getId()` on Spring Boot `Library.Group` (checkExclusions call)
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 139 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (checkExclusions call)
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 139 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: chained `LibraryVersion.getVersion()` returns DependencyVersion (checkExclusions call)
  - source: `						checkExclusions(group.getId(), module, library.getVersion().getVersion(), errors);`
- line 148 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckBom: `module.getName()` on Spring Boot `Library.Module` (detachedConfiguration notation)
  - source: `				.detachedConfiguration(this.dependencies.create(groupId + ":" + module.getName() + ":" + version))`
- line 152 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — CheckBom: `artifact.getModuleVersion().getId()` on org.gradle.api.artifacts.ResolvedModuleVersion, returns ModuleVersionIdentifier (not migrated)
  - source: `				.map((artifact) -> artifact.getModuleVersion().getId())`
- line 153 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — CheckBom: `id.getModule()` on org.gradle.api.artifacts.ModuleVersionIdentifier, returns ModuleIdentifier (not migrated)
  - source: `				.map((id) -> id.getGroup() + ":" + id.getModule().getName())`
- line 153 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckBom: `getModule().getName()` on org.gradle.api.artifacts.ModuleIdentifier, returns plain String (not migrated)
  - source: `				.map((id) -> id.getGroup() + ":" + id.getModule().getName())`
- line 157 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — CheckBom: `exclusion.getGroupId()` on Spring Boot `Library.Exclusion`, returns plain String
  - source: `				.map((exclusion) -> exclusion.getGroupId() + ":" + exclusion.getArtifactId())`
- line 157 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — CheckBom: `exclusion.getArtifactId()` on Spring Boot `Library.Exclusion`, returns plain String
  - source: `				.map((exclusion) -> exclusion.getGroupId() + ":" + exclusion.getArtifactId())`
- line 175 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckBom: `module.getName()` on Spring Boot `Library.Module` (unnecessary-exclusions error)
  - source: `				errors.add("Unnecessary exclusions on " + groupId + ":" + module.getName() + ": " + exclusions);`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (CheckProhibitedVersions currentVersion)
  - source: `			ArtifactVersion currentVersion = new DefaultArtifactVersion(library.getVersion().getVersion().toString());`
- line 186 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: chained `LibraryVersion.getVersion()` returns DependencyVersion (CheckProhibitedVersions currentVersion)
  - source: `			ArtifactVersion currentVersion = new DefaultArtifactVersion(library.getVersion().getVersion().toString());`
- line 188 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (isProhibited check)
  - source: `				if (prohibited.isProhibited(library.getVersion().getVersion().toString())) {`
- line 188 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: chained `LibraryVersion.getVersion()` returns DependencyVersion (isProhibited check)
  - source: `				if (prohibited.isProhibited(library.getVersion().getVersion().toString())) {`
- line 235 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (alignment equals check)
  - source: `				if (!alignedVersion.equals(library.getVersion().getVersion().toString())) {`
- line 235 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: chained `LibraryVersion.getVersion()` returns DependencyVersion (alignment equals check)
  - source: `				if (!alignedVersion.equals(library.getVersion().getVersion().toString())) {`
- line 236 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (misalignment error message)
  - source: `					errors.add("Version " + library.getVersion().getVersion() + " is misaligned. It should be "`
- line 236 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: chained `LibraryVersion.getVersion()` returns DependencyVersion (misalignment error message)
  - source: `					errors.add("Version " + library.getVersion().getVersion() + " is misaligned. It should be "`
- line 273 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckBom: `library.getName()` on Spring Boot `Library` (getResolvedLibrary filter)
  - source: `				.filter((candidate) -> candidate.name().equals(library.getName()))`
- line 276 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckBom: `library.getName()` on Spring Boot `Library` (not-found exception)
  - source: `				throw new RuntimeException("Library '%s' not found in resolved bom".formatted(library.getName()));`
- line 299 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: `library.getVersion()` on Spring Boot `Library` returns LibraryVersion (resolveMavenBom coordinates)
  - source: `					.resolveMavenBom(alignsWithBom.getCoordinates() + ":" + library.getVersion().getVersion());`
- line 299 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — CheckBom: chained `LibraryVersion.getVersion()` returns DependencyVersion (resolveMavenBom coordinates)
  - source: `					.resolveMavenBom(alignsWithBom.getCoordinates() + ":" + library.getVersion().getVersion());`
- line 393 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — CheckBom: `library.getGroups()` on Spring Boot `Library` (findPermittedDependencies)
  - source: `			for (Group group : library.getGroups()) {`
- line 395 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — CheckBom: `group.getId()` on Spring Boot `Library.Group` (findPermittedDependencies groupId match)
  - source: `					if (importedBom.name().equals(bom.id().artifactId()) && group.getId().equals(bom.id().groupId())) {`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CheckLinks.java`
- line 60 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — CheckLinks: `library.getLinks()` on Spring Boot `Library`, returns plain `Map<String, List<Library.Link>>`
  - source: `			library.getLinks().forEach((name, links) -> links.forEach((link) -> {`
- line 65 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckLinks: `library.getName()` on Spring Boot `Library` (printf output)
  - source: `					System.out.printf("[%3d] %s - %s (%s)%n", response.getStatusCode().value(), library.getName(), name,`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/CreateResolvedBom.java`
- line 45 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — CreateResolvedBom: receiver is `getProject()` (org.gradle.api.Project), getConfigurations() is a Project-own method not migrated
  - source: `		this.bomResolver = new BomResolver(getProject().getConfigurations(), getProject().getDependencies());`
- line 46 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CreateResolvedBom: `getName()` is the task's own org.gradle.api.Task.getName(), not in the lazy-property set
  - source: `		getOutputFile().convention(getProject().getLayout().getBuildDirectory().file(getName() + "/resolved-bom.json"));`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/Library.java`
- line 172 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — Library: this is Library's own getLinks() declaration, returning plain `Map<String, List<Link>>`
  - source: `	public Map<String, List<Link>> getLinks() {`
- line 182 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — Library: this is Library's own getName() returning plain String (getLinkUrl exception)
  - source: `			throw new IllegalStateException("Expected a single '%s' link for %s".formatted(name, getName()));`
- line 435 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — Library: receiver is `project` (org.gradle.api.Project), getConfigurations() is a Project-own method not migrated
  - source: `			Configuration alignmentConfiguration = project.getConfigurations()`
- line 506 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — Library: `group.getModules()` on Library's own `Group` (DependencyVersionAlignment.resolve)
  - source: `					for (Module module : group.getModules()) {`
- line 507 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — Library: `group.getId()` on Library's own `Group` (resolve module key)
  - source: `						String version = versions.get(group.getId() + ":" + module.getName());`
- line 507 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — Library: `module.getName()` on Library's own `Module` (resolve module key)
  - source: `						String version = versions.get(group.getId() + ":" + module.getName());`
- line 513 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — Library: `group.getId()` on Library's own `Group` (resolve plugin key)
  - source: `						String version = versions.get(group.getId() + ":" + plugin);`
- line 530 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — Library: `getModuleVersion().getModule()` on org.gradle.api.artifacts.ModuleVersionIdentifier, returns ModuleIdentifier (not migrated)
  - source: `				versions.put(dependency.getFrom().getModuleVersion().getModule().toString(),`
- line 531 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — Library: `getModuleVersion().getVersion()` on org.gradle.api.artifacts.ModuleVersionIdentifier, returns plain String (not migrated)
  - source: `						dependency.getFrom().getModuleVersion().getVersion());`
- line 540 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — Library: `fromLibrary.getVersion()` on Library's own type returns LibraryVersion (getAligningDependencies)
  - source: `					.of(this.project.getDependencies().create(this.from + ":" + fromLibrary.getVersion().getVersion()));`
- line 540 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — Library: chained `LibraryVersion.getVersion()` returns DependencyVersion (getAligningDependencies)
  - source: `					.of(this.project.getDependencies().create(this.from + ":" + fromLibrary.getVersion().getVersion()));`
- line 554 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — Library: `library.getGroups()` on Library's own type (findFromLibrary)
  - source: `				for (Group group : library.getGroups()) {`
- line 555 [Cat-B]: `getModules` on `org.gradle.plugins.ear.descriptor.DeploymentDescriptor.modules` — Library: `group.getModules()` on Library's own `Group` (findFromLibrary)
  - source: `					for (Module module : group.getModules()) {`
- line 556 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — Library: `group.getId()` on Library's own `Group` (findFromLibrary match)
  - source: `						if (this.from.equals(group.getId() + ":" + module.getName())) {`
- line 556 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — Library: `module.getName()` on Library's own `Module` (findFromLibrary match)
  - source: `						if (this.from.equals(group.getId() + ":" + module.getName())) {`
- line 570 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — Library: `candidate.getName()` on Library's own type (findManagingLibrary filter, DependencyVersionAlignment)
  - source: `				.filter((candidate) -> this.managedBy.equals(candidate.getName()))`
- line 579 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — Library: `manager.getGroups()` on Library's own type (getBomDependencies, DependencyVersionAlignment)
  - source: `			return manager.getGroups()`
- line 584 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — Library: `group.getId()` on Library's own `Group` (getBomDependencies platform, DependencyVersionAlignment)
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 584 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — Library: `manager.getVersion()` on Library's own type returns LibraryVersion (getBomDependencies, DependencyVersionAlignment)
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 584 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — Library: chained `LibraryVersion.getVersion()` returns DependencyVersion (getBomDependencies, DependencyVersionAlignment)
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 662 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — Library: `candidate.getName()` on Library's own type (findManagingLibrary filter, PomPropertyVersionAlignment)
  - source: `				.filter((candidate) -> this.managedBy.equals(candidate.getName()))`
- line 668 [Cat-B]: `getGroups` on `org.gradle.external.javadoc.StandardJavadocDocletOptions.groups` — Library: `manager.getGroups()` on Library's own type (getBomDependencies, PomPropertyVersionAlignment)
  - source: `			return manager.getGroups()`
- line 673 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — Library: `group.getId()` on Library's own `Group` (getBomDependencies platform, PomPropertyVersionAlignment)
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 673 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — Library: `manager.getVersion()` on Library's own type returns LibraryVersion (getBomDependencies, PomPropertyVersionAlignment)
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 673 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — Library: chained `LibraryVersion.getVersion()` returns DependencyVersion (getBomDependencies, PomPropertyVersionAlignment)
  - source: `						.platform(group.getId() + ":" + bom.name() + ":" + manager.getVersion().getVersion())))`
- line 723 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — Library: `library.getVersion()` on Library's own type returns LibraryVersion (Link.url)
  - source: `			return url(library.getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationImportsTask.java`
- line 60 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — AutoConfigurationImportsTask: `getSource()` is this DefaultTask subclass's own locally declared `FileTree getSource()` method, not the Javadoc options property
  - source: `		File importsFile = getSource().getSingleFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationMetadata.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — AutoConfigurationMetadata: `getProject().getName()` is `Project.getName()`, which is not lazy-migrated
  - source: `		this.moduleName = getProject().getName();`
- line 68 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — AutoConfigurationMetadata: receiver is `SourceSet`, whose `getOutput()` (SourceSetOutput) is unrelated to the Jacoco extension property
  - source: `		getAutoConfigurationImports().set(new File(sourceSet.getOutput().getResourcesDir(),`
- line 70 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — AutoConfigurationMetadata: `sourceSet.getOutput().getClassesDirs()` is SourceSet output, not the Jacoco extension
  - source: `		this.classesDirectories = sourceSet.getOutput().getClassesDirs();`
- line 71 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — AutoConfigurationMetadata: `dependsOn(sourceSet.getOutput())` passes a SourceSetOutput buildable, unrelated to Jacoco
  - source: `		dependsOn(sourceSet.getOutput());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/AutoConfigurationPlugin.java`
- line 76 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — AutoConfigurationPlugin: receiver is `JavaPluginExtension`, whose `getSourceSets()` is not lazy-migrated
  - source: `				.getSourceSets()`
- line 83 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — AutoConfigurationPlugin: `project.getConfigurations()` is `Project.getConfigurations()`, not the report task property
  - source: `			ConfigurationContainer configurations = this.project.getConfigurations();`
- line 114 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — AutoConfigurationPlugin: `project.getConfigurations()` chained for configuration creation, a Project method
  - source: `			this.project.getConfigurations()`
- line 124 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — AutoConfigurationPlugin: `task` is `AutoConfigurationMetadata` whose `getOutputFile()` is its own RegularFileProperty, not the report task property
  - source: `			task.getOutputFile()`
- line 127 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — AutoConfigurationPlugin: same `AutoConfigurationMetadata.getOutputFile()` property passed to the artifacts handler
  - source: `				.add(AutoConfigurationPlugin.AUTO_CONFIGURATION_METADATA_CONFIGURATION_NAME, task.getOutputFile(),`
- line 132 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — AutoConfigurationPlugin: `task` is `CheckAutoConfigurationImports`; `setSource(Object)` is the locally declared method inherited from AutoConfigurationImportsTask, not the Javadoc options setter
  - source: `			task.setSource(this.main.getResources());`
- line 133 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — AutoConfigurationPlugin: `task` is `CheckAutoConfigurationImports` whose `setClasspath(Object)` is its own declared method, not the Checkstyle property
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`
- line 133 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — AutoConfigurationPlugin: `this.main.getOutput()` is SourceSet output for the imports check, unrelated to Jacoco
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`
- line 140 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — AutoConfigurationPlugin: `task` is `CheckAutoConfigurationClasses`; `setSource(Object)` is the inherited AutoConfigurationImportsTask method, not Javadoc options
  - source: `			task.setSource(this.main.getResources());`
- line 141 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — AutoConfigurationPlugin: `task` is `CheckAutoConfigurationClasses` whose `setClasspath(Object)` is its own declared method, not the Checkstyle property
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`
- line 141 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — AutoConfigurationPlugin: `this.main.getOutput()` is SourceSet output for the classes check, unrelated to Jacoco
  - source: `			task.setClasspath(this.main.getOutput().getClassesDirs());`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/CheckAutoConfigurationClasses.java`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckAutoConfigurationClasses: `getName()` is `Task.getName()`, not lazy-migrated
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 133 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — CheckAutoConfigurationClasses: `getOutputDirectory()` is this task's own abstract `DirectoryProperty`, already lazy and unrelated to AntlrTask
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/CheckAutoConfigurationImports.java`
- line 48 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckAutoConfigurationImports: `getName()` is `Task.getName()`, not lazy-migrated
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 66 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — CheckAutoConfigurationImports: `getSource()` is inherited from AutoConfigurationImportsTask (returns FileTree), not Javadoc options
  - source: `		File importsFile = getSource().getSingleFile();`
- line 85 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — CheckAutoConfigurationImports: `getOutputDirectory()` is this task's own abstract `DirectoryProperty`, unrelated to AntlrTask
  - source: `			File sortedOutputFile = getOutputDirectory().file("sorted-" + importsFile.getName()).get().getAsFile();`
- line 85 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckAutoConfigurationImports: `importsFile.getName()` is `java.io.File.getName()`, not a Gradle property
  - source: `			File sortedOutputFile = getOutputDirectory().file("sorted-" + importsFile.getName()).get().getAsFile();`
- line 91 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — CheckAutoConfigurationImports: failure-report path built from this task's own `getOutputDirectory()` DirectoryProperty, not AntlrTask
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/autoconfigure/DocumentAutoConfigurationClasses.java`
- line 70 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — DocumentAutoConfigurationClasses: `getOutputDir()` is this DefaultTask subclass's own abstract `DirectoryProperty`, not CreateStartScripts
  - source: `		FileSystemUtils.deleteRecursively(getOutputDir().getAsFile().get());`
- line 94 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — DocumentAutoConfigurationClasses: same locally declared `getOutputDir()` DirectoryProperty used to resolve the output dir
  - source: `		File outputDir = getOutputDir().getAsFile().get();`
- line 121 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — DocumentAutoConfigurationClasses: same own `getOutputDir()` DirectoryProperty, second resolution site
  - source: `		File outputDir = getOutputDir().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/InteractiveUpgradeResolver.java`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — InteractiveUpgradeResolver: `library` is Spring Boot's own `Library` domain type, whose `getName()` is unrelated to Gradle
  - source: `			librariesByName.put(library.getName(), library);`
- line 85 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — InteractiveUpgradeResolver: `library.getVersion()` returns Spring Boot's `LibraryVersion`, not a Gradle publication
  - source: `			if (alignedVersion.equals(library.getVersion().getVersion())) {`
- line 89 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — InteractiveUpgradeResolver: `library.getVersion().getVersion()` chains Spring Boot domain types into a VersionOption, no Gradle property
  - source: `		return new VersionOption(library.getVersion().getVersion());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/MoveToSnapshots.java`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MoveToSnapshots: `repository` is a `MavenArtifactRepository`; `getName()` on ArtifactRepository is not in the migration set
  - source: `			String name = repository.getName();`
- line 97 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MoveToSnapshots: `release.getVersion()` is on a GitHub/domain release object, not a Gradle publication
  - source: `						.filter((release) -> dependencyVersion.isSnapshotFor(release.getVersion()))`
- line 100 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MoveToSnapshots: `versionOption.getVersion()` reads a Spring Boot VersionOption, unrelated to Gradle
  - source: `						return new VersionOption.SnapshotVersionOption(versionOption.getVersion(),`
- line 101 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MoveToSnapshots: `matches.get(0).getVersion()` reads a domain match element, not a publication
  - source: `								matches.get(0).getVersion());`
- line 106 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MoveToSnapshots: `library.getName()` is Spring Boot's `Library` domain accessor
  - source: `							library.getName(), milestone.getDueOn());`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/UpgradeBom.java`
- line 52 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — UpgradeBom: `repository` is a `MavenArtifactRepository`; `getName()` on ArtifactRepository is not lazy-migrated
  - source: `			String name = repository.getName();`

### `buildSrc/src/main/java/org/springframework/boot/build/bom/bomr/UpgradeDependencies.java`
- line 185 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — UpgradeDependencies: `existingUpgradeIssue.getTitle()` is on a GitHub Issue domain object, not the Javadoc task
  - source: `		return " (supersedes #" + existingUpgradeIssue.getNumber() + " " + existingUpgradeIssue.getTitle() + ")";`
- line 217 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — UpgradeDependencies: `milestone.getName()` is on a GitHub Milestone domain object, unrelated to Gradle
  - source: `			.filter((milestone) -> milestone.getName().equals(getMilestone().get()))`
- line 226 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — UpgradeDependencies: `upgrade.toRelease().getName()` reads a release domain object's name, not an IvyArtifact
  - source: `		String toMatch = "Upgrade to " + upgrade.toRelease().getName();`
- line 228 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — UpgradeDependencies: second `existingUpgradeIssue.getTitle()` on a GitHub Issue, not the Javadoc task
  - source: `			String title = existingUpgradeIssue.getTitle();`
- line 284 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — UpgradeDependencies: `library.getVersion().getVersion()` chains Spring Boot Library/LibraryVersion domain types
  - source: `		return upgradePolicy.test(candidate, library.getVersion().getVersion());`
- line 288 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — UpgradeDependencies: `library.getVersion().getVersion().isUpgrade(...)` operates on Spring Boot domain versions, not a publication
  - source: `		return library.getVersion().getVersion().isUpgrade(candidate, this.movingToSnapshots);`
- line 311 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — UpgradeDependencies: `library.getName()` is Spring Boot's `Library` domain accessor passed to a predicate
  - source: `		return libraryPredicate.test(library.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/aggregation/AggregatorPlugin.java`
- line 42 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — AggregatorPlugin: receiver is `target` (a Project); `Project.getConfigurations()` is not lazy-migrated
  - source: `			NamedDomainObjectProvider<DependencyScopeConfiguration> dependencies = target.getConfigurations()`
- line 43 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — AggregatorPlugin: `aggregate` is the Aggregate config DSL object, not an IvyArtifact; read-only name accessor
  - source: `				.dependencyScope(aggregate.getName() + "Dependencies");`
- line 44 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — AggregatorPlugin: second `target.getConfigurations()` call producing a ResolvableConfiguration; Project accessor, not migrated
  - source: `			NamedDomainObjectProvider<ResolvableConfiguration> aggregated = target.getConfigurations()`
- line 45 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — AggregatorPlugin: `aggregate.getName()` on the Aggregate DSL object inside resolvable() call, not an IvyArtifact
  - source: `				.resolvable(aggregate.getName(), (configuration) -> {`
- line 50 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — AggregatorPlugin: `dependencies.getName()` reads the NamedDomainObjectProvider<DependencyScopeConfiguration> name, not an IvyArtifact
  - source: `				.allprojects((project) -> target.getDependencies().add(dependencies.getName(), project));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/AntoraAsciidocAttributes.java`
- line 69 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — AntoraAsciidocAttributes: receiver is `project` (Project); `Project.getVersion()` returns Object and is not lazy-migrated
  - source: `		this.version = String.valueOf(project.getVersion());`
- line 75 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — AntoraAsciidocAttributes: `project.getProperties()` is the Project property map, not a WriteProperties task
  - source: `		this.projectProperties = project.getProperties();`
- line 159 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — AntoraAsciidocAttributes: `library` is a Spring Boot Library domain object; getVersion() is its own accessor, not MavenPublication
  - source: `			String value = library.getVersion().toString();`
- line 212 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — AntoraAsciidocAttributes: `this.artifactRelease` is the local ArtifactRelease helper; getType() is its own method, not IvyArtifact
  - source: `		attributes.put("artifact-release-type", this.artifactRelease.getType());`
- line 214 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — AntoraAsciidocAttributes: second ArtifactRelease.getType() read concatenated with buildType identifier, not an IvyArtifact
  - source: `				this.buildType.toIdentifier() + "-" + this.artifactRelease.getType());`
- line 232 [Cat-B]: `getLinks` on `org.gradle.api.tasks.javadoc.Groovydoc.links` — AntoraAsciidocAttributes: `library` is a Spring Boot Library domain object; getLinks() returns its own link map, not Groovydoc
  - source: `			library.getLinks().forEach((name, links) -> links.forEach((link) -> {`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/CheckJavadocMacros.java`
- line 74 [Cat-B]: `getRootDir` on `org.gradle.vcs.VersionControlRepository.rootDir` — CheckJavadocMacros: `getProject().getRootDir()` is the Project root directory, not a VersionControlRepository
  - source: `		this.projectRoot = getProject().getRootDir().toPath();`
- line 104 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckJavadocMacros: `file` is a java.io.File in the stream filter; File.getName(), not IvyArtifact
  - source: `			.filter((file) -> file.getName().endsWith(".adoc"))`
- line 106 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — CheckJavadocMacros: this task's own getOutputDirectory() DirectoryProperty, already lazy; not an AntlrTask
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/ConsumableContentContribution.java`
- line 53 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: `getName()` is the Contribution superclass accessor passed to createConfiguration, not IvyArtifact
  - source: `		Configuration configuration = createConfiguration(getName(),`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: `configuration.getName()` reads a Configuration name in the artifacts.add call, not IvyArtifact
  - source: `		getProject().getArtifacts().add(configuration.getName(), producer);`
- line 61 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: Contribution.getName() passed to createConfiguration within consumeFrom, not IvyArtifact
  - source: `		Configuration configuration = createConfiguration(getName(), "Configuration for %s Antora %s content.");`
- line 65 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: `configuration.getName()` is the resolvable Configuration name used as dependency key, not IvyArtifact
  - source: `		dependencies.add(configuration.getName(),`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: `configuration.getName()` inside the projectDependency provider lambda, a Configuration name not IvyArtifact
  - source: `				getProject().provider(() -> projectDependency(path, configuration.getName())));`
- line 67 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: Contribution.getName() passed to outputDirectory(...) helper, not IvyArtifact
  - source: `		Provider<Directory> outputDirectory = outputDirectory("content", getName());`
- line 69 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: `configuration.getName()` supplies the task name suffix in tasks.register, a Configuration name not IvyArtifact
  - source: `		TaskProvider<?> copyAntoraContent = tasks.register(taskName("copy", "%s", configuration.getName()),`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: `configuration.getName()` passed to addInputFrom, a Configuration name not IvyArtifact
  - source: `		configureAntora(addInputFrom(copyAntoraContent, configuration.getName()));`
- line 87 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: Contribution.getName() in the description format string, not IvyArtifact
  - source: `				"Syncs the %s Antora %s content from %s.".formatted(getName(), toDescription(getType()), path));`
- line 87 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — ConsumableContentContribution: Contribution.getType() formatted into the description, not IvyArtifact
  - source: `				"Syncs the %s Antora %s content from %s.".formatted(getName(), toDescription(getType()), path));`
- line 88 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — ConsumableContentContribution: `task` is CopyAntoraContent, whose `setSource(FileCollection)` is a locally declared method, not the migrated MinimalJavadocOptions property
  - source: `		task.setSource(configuration);`
- line 93 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: Contribution.getName() added to the zip-contents collector dependency list, not IvyArtifact
  - source: `		task.getAntoraExtensions().getZipContentsCollector().getDependencies().add(getName());`
- line 97 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: `mavenPublication.getName()` is a MavenPublication name compared to "maven", not IvyArtifact
  - source: `		if ("maven".equals(mavenPublication.getName())) {`
- line 98 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: Contribution.getName() in the classifier format string, not IvyArtifact
  - source: `			String classifier = "%s-%s-content".formatted(getName(), getType());`
- line 98 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — ConsumableContentContribution: Contribution.getType() in the classifier format string, not IvyArtifact
  - source: `			String classifier = "%s-%s-content".formatted(getName(), getType());`
- line 104 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ConsumableContentContribution: `getProject().getVersion()` is the Project version Object, not MavenPublication
  - source: `		Object version = getProject().getVersion();`
- line 105 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: Contribution.getName() in the content-zip file name format, not IvyArtifact
  - source: `		return dir.file("spring-boot-docs-%s-%s-%s-content.zip".formatted(version, getName(), getType()));`
- line 105 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — ConsumableContentContribution: Contribution.getType() in the content-zip file name format, not IvyArtifact
  - source: `		return dir.file("spring-boot-docs-%s-%s-%s-content.zip".formatted(version, getName(), getType()));`
- line 114 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — ConsumableContentContribution: Contribution.getType() supplies the configuration-name format inside createConfiguration, not IvyArtifact
  - source: `			.create(configurationName(name, "Antora%sContent", getType()),`
- line 115 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ConsumableContentContribution: Contribution.getName() in the Configuration description lambda, not IvyArtifact
  - source: `					(configuration) -> configuration.setDescription(description.formatted(getName(), getType())));`
- line 115 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — ConsumableContentContribution: Contribution.getType() in the Configuration description lambda, not IvyArtifact
  - source: `					(configuration) -> configuration.setDescription(description.formatted(getName(), getType())));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/ContentContribution.java`
- line 48 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ContentContribution: `getName()` is this Contribution's own accessor building the zip task name, not IvyArtifact
  - source: `		TaskProvider<Zip> zipContent = tasks.register(taskName("zip", "%sAntora%sContent", getName(), this.type),`
- line 50 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — ContentContribution: `zip` is a Zip task; getDestinationDirectory() is AbstractArchiveTask's DirectoryProperty, not AbstractCompile
  - source: `					zip.getDestinationDirectory()`
- line 52 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ContentContribution: Contribution.getName() in the archive classifier format, not IvyArtifact
  - source: `					zip.getArchiveClassifier().set("%s-%s-content".formatted(getName(), this.type));`
- line 54 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ContentContribution: Contribution.getName() in the zip task description, not IvyArtifact
  - source: `					zip.setDescription("Creates a zip archive of the %s Antora %s content.".formatted(getName(),`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ContentContribution: `zipContent.getName()` reads the TaskProvider/Zip task name passed to addInputFrom, not IvyArtifact
  - source: `		configureAntora(addInputFrom(zipContent, zipContent.getName()));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/CopyAntoraContent.java`
- line 61 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — CopyAntoraContent: this task's own abstract getOutputFile() RegularFileProperty, already lazy; not a ConventionReportTask
  - source: `		Path target = getOutputFile().getAsFile().get().toPath();`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/GenerateAntoraPlaybook.java`
- line 79 [Cat-B]: `getRootDir` on `org.gradle.vcs.VersionControlRepository.rootDir` — GenerateAntoraPlaybook: `getProject().getRootDir()` is the Project root directory, not a VersionControlRepository
  - source: `		this.root = toRealPath(getProject().getRootDir().toPath());`
- line 82 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — GenerateAntoraPlaybook: `getProject().getVersion()` is the Project version Object, not MavenPublication
  - source: `		this.version = getProject().getVersion().toString();`
- line 261 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — GenerateAntoraPlaybook: `project.getName()` builds a location-name template string, a Project accessor not IvyArtifact
  - source: `				String locationName = project.getName() + "-${version}-${name}-${classifier}.zip";`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/LocalAggregateContentContribution.java`
- line 45 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — LocalAggregateContentContribution: `getName()` is the Contribution superclass accessor passed to the AlwaysInclude constructor, not IvyArtifact
  - source: `			.add(new AlwaysInclude(getName(), "local-aggregate-content"));`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/SourceContribution.java`
- line 44 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — SourceContribution: `getProject().getConfigurations()` is the Project ConfigurationContainer, not lazy-migrated
  - source: `		Configuration antoraSource = getProject().getConfigurations().create(CONFIGURATION_NAME);`
- line 51 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SourceContribution: `antoraSource.getName()` reads the Configuration name in artifacts.add, not IvyArtifact
  - source: `		getProject().getArtifacts().add(antoraSource.getName(), antoraSourceZip);`
- line 55 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SourceContribution: Contribution.getName() passed to createConfiguration, not IvyArtifact
  - source: `		Configuration configuration = createConfiguration(getName());`
- line 57 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SourceContribution: `configuration.getName()` is the resolvable Configuration name used as dependency key, not IvyArtifact
  - source: `		dependencies.add(configuration.getName(),`
- line 59 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SourceContribution: Contribution.getName() passed to outputDirectory("source", ...) helper, not IvyArtifact
  - source: `		Provider<Directory> outputDirectory = outputDirectory("source", getName());`
- line 61 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SourceContribution: `configuration.getName()` supplies the sync task name suffix in tasks.register, a Configuration name not IvyArtifact
  - source: `		TaskProvider<SyncAntoraSource> syncSource = tasks.register(taskName("sync", "%s", configuration.getName()),`
- line 63 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SourceContribution: `configuration.getName()` passed to addInputFrom, a Configuration name not IvyArtifact
  - source: `		configureAntora(addInputFrom(syncSource, configuration.getName()));`
- line 70 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SourceContribution: Contribution.getName() in the sync task description format string, not IvyArtifact
  - source: `		task.setDescription("Syncs the %s Antora source from %s.".formatted(getName(), path));`
- line 71 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — SourceContribution: `task` is SyncAntoraSource, whose `setSource(FileCollection)` is a locally declared method, not the migrated MinimalJavadocOptions property
  - source: `		task.setSource(configuration);`

### `buildSrc/src/main/java/org/springframework/boot/build/antora/SyncAntoraSource.java`
- line 68 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — SyncAntoraSource: this task's own abstract getOutputDirectory() DirectoryProperty, already lazy; not an AntlrTask
  - source: `		sync.into(getOutputDirectory());`

### `buildSrc/src/main/java/org/springframework/boot/build/architecture/ArchitectureCheck.java`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ArchitectureCheck: `getName()` is this task's own Task name used to build the convention output dir, not IvyArtifact
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 124 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — ArchitectureCheck: this task's own getOutputDirectory() DirectoryProperty, already lazy; not an AntlrTask
  - source: `			File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/architecture/ArchitecturePlugin.java`
- line 45 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — ArchitecturePlugin: `javaPluginExtension.getSourceSets()` is JavaPluginExtension's SourceSetContainer, not CodeQualityExtension
  - source: `		for (SourceSet sourceSet : javaPluginExtension.getSourceSets()) {`
- line 49 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — ArchitecturePlugin: flatMap over a compile task's getDestinationDirectory() DirectoryProperty, already a Provider; consumed lazily
  - source: `					.flatMap((compile) -> compile.getDestinationDirectory()))));`
- line 55 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — ArchitecturePlugin: second flatMap over a compile task's getDestinationDirectory() DirectoryProperty, already a Provider
  - source: `								.flatMap((compile) -> compile.getDestinationDirectory())))));`
- line 64 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ArchitecturePlugin: `sourceSet.getName()` builds a capitalized task name, a SourceSet accessor not IvyArtifact
  - source: `							+ StringUtils.capitalize(sourceSet.getName() + StringUtils.capitalize(language)),`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ArchitecturePlugin: `sourceSet.getName()` wired into the task's getSourceSet() property, a SourceSet name not IvyArtifact
  - source: `						task.getSourceSet().set(sourceSet.getName());`
- line 68 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — ArchitecturePlugin: `sourceSet.getOutput()` is the SourceSet output, not a JacocoTaskExtension
  - source: `						task.getResourcesDirectory().set(sourceSet.getOutput().getResourcesDir());`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — ArchitecturePlugin: `sourceSet.getName()` in the task description string, a SourceSet name not IvyArtifact
  - source: `								+ sourceSet.getName() + " source set.");`

### `buildSrc/src/main/java/org/springframework/boot/build/artifacts/ArtifactRelease.java`
- line 54 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactRelease: `project.getVersion()` is the Project version Object, not MavenPublication
  - source: `		return forVersion(project.getVersion().toString());`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/CheckAdditionalSpringConfigurationMetadata.java`
- line 54 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — CheckAdditionalSpringConfigurationMetadata: this `super.getSource()` is `org.gradle.api.tasks.SourceTask.getSource()` (the class extends SourceTask) returning FileTree, not MinimalJavadocOptions; SourceTask.source is not lazy-migrated
  - source: `		return super.getSource();`
- line 59 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — CheckAdditionalSpringConfigurationMetadata: `getSource()` resolves to the inherited SourceTask FileTree accessor, unchanged in Gradle 10
  - source: `		ConfigurationPropertiesAnalyzer analyzer = new ConfigurationPropertiesAnalyzer(getSource().getFiles());`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/CheckAggregatedSpringConfigurationMetadata.java`
- line 82 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — CheckAggregatedSpringConfigurationMetadata: `deprecated` is a local `ConfigurationProperty`; `getDeprecation()` is a Spring Boot domain accessor, not CompileOptions
  - source: `				String replacement = deprecated.getDeprecation().replacement();`
- line 111 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckAggregatedSpringConfigurationMetadata: `property` is a `ConfigurationProperty` domain object; `getName()` is its own method, not IvyArtifact
  - source: `					.map((property) -> "\t" + property.getName() + " (replacement "`
- line 112 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — CheckAggregatedSpringConfigurationMetadata: `property.getDeprecation()` on a `ConfigurationProperty`, distinct from any Gradle CompileOptions property
  - source: `							+ property.getDeprecation().replacement() + ")")`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/ConfigurationMetadataPlugin.java`
- line 61 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — ConfigurationMetadataPlugin: receiver is `JavaPluginExtension` (via getByType(JavaPluginExtension.class)); its getSourceSets() returns SourceSetContainer and is not lazy-migrated
  - source: `			.getSourceSets()`
- line 65 [Cat-B]: `getDestinationDir` on `org.gradle.api.tasks.javadoc.Groovydoc.destinationDir` — ConfigurationMetadataPlugin: `processResources` is a `ProcessResources`/Copy task, whose getDestinationDir() is unchanged; not the Groovydoc accessor
  - source: `			.map((processResources) -> new File(processResources.getDestinationDir(),`
- line 81 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — ConfigurationMetadataPlugin: receiver is `Project`; Project.getConfigurations() is not a migrated property
  - source: `		project.getConfigurations()`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/ConfigurationPropertiesPlugin.java`
- line 85 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — ConfigurationPropertiesPlugin: receiver is `Project`; Project.getConfigurations() is not migrated
  - source: `		Configuration annotationProcessors = project.getConfigurations()`
- line 95 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — ConfigurationPropertiesPlugin: chained off `JavaPluginExtension`, whose getSourceSets() returns a SourceSetContainer and is unchanged
  - source: `			.getSourceSets()`
- line 105 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — ConfigurationPropertiesPlugin: `addMetadataArtifact` resolves getSourceSets() on JavaPluginExtension, not CodeQualityExtension
  - source: `			.getSourceSets()`
- line 107 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — ConfigurationPropertiesPlugin: `project.getConfigurations().consumable(...)` on Project, not a report task
  - source: `		project.getConfigurations()`
- line 119 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — ConfigurationPropertiesPlugin: receiver is `mainSourceSet.getJava()` (a SourceDirectorySet); its getDestinationDirectory() already returns DirectoryProperty and is used via `.dir(...)`, no change needed
  - source: `						.getDestinationDirectory()`
- line 135 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — ConfigurationPropertiesPlugin: `configureAdditionalMetadataLocationsCompilerArgument` resolves getSourceSets() on JavaPluginExtension
  - source: `			.getSourceSets()`
- line 138 [Cat-B]: `getCompilerArgs` on `org.gradle.api.tasks.compile.CompileOptions.compilerArgs` — ConfigurationPropertiesPlugin: getCompilerArgs() on CompileOptions returns the still-mutable List and is used here only with `.add(...)`, which remains valid
  - source: `			.getCompilerArgs()`
- line 157 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — ConfigurationPropertiesPlugin: `check` is `CheckAdditionalSpringConfigurationMetadata` extending SourceTask; SourceTask.setSource(Object) is not lazy-migrated (not MinimalJavadocOptions)
  - source: `			check.setSource(mainSourceSet.getResources());`
- line 175 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — ConfigurationPropertiesPlugin: `registerCheckMetadataTask` resolves getSourceSets() on JavaPluginExtension
  - source: `				.getSourceSets()`
- line 179 [Cat-B]: `getDestinationDirectory` on `org.gradle.api.tasks.compile.AbstractCompile.destinationDirectory` — ConfigurationPropertiesPlugin: `javaCompile` is a JavaCompile whose getDestinationDirectory() already returns DirectoryProperty and is consumed lazily via flatMap/`.file(...)`
  - source: `				.flatMap((javaCompile) -> javaCompile.getDestinationDirectory()`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/DocumentConfigurationProperties.java`
- line 84 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — DocumentConfigurationProperties: getOutputDir() is this task's own abstract DirectoryProperty, not CreateStartScripts; already used as a property via `.getAsFile().get()`
  - source: `		snippets.writeTo(getOutputDir().getAsFile().get().toPath());`

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/Snippets.java`
- line 127 [Cat-B]: `getDeprecation` on `org.gradle.api.tasks.compile.CompileOptions.deprecation` — Snippets: `property` is a `ConfigurationProperty` domain object; getDeprecation() is its own accessor, unrelated to CompileOptions
  - source: `		Deprecation deprecation = property.getDeprecation();`
- line 137 [Cat-B]: `getTitle` on `org.gradle.api.tasks.javadoc.Javadoc.title` — Snippets: `snippet` is the local `Snippet` type; getTitle() is its own method, not Javadoc
  - source: `			asciidoc.appendln("== ", ((this.deprecated) ? "Deprecated " : "") + snippet.getTitle());`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/DocumentPluginGoals.java`
- line 68 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — DocumentPluginGoals: getOutputDir() is this task's own abstract DirectoryProperty (writeOverview), not CreateStartScripts
  - source: `				new FileWriter(new File(getOutputDir().getAsFile().get(), "overview.adoc")))) {`
- line 75 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — DocumentPluginGoals: `mojo` is a `PluginXmlParser.Mojo` POJO; getDescription() is its own field accessor
  - source: `				writer.printf("| %s%n", mojo.getDescription());`
- line 84 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — DocumentPluginGoals: getOutputDir() in documentMojo is this task's own DirectoryProperty
  - source: `				new FileWriter(new File(getOutputDir().getAsFile().get(), mojo.getGoal() + ".adoc")))) {`
- line 88 [Cat-B]: `getGroupId` on `org.gradle.api.publish.maven.MavenPublication.groupId` — DocumentPluginGoals: `plugin` is a `PluginXmlParser.Plugin` POJO; getGroupId() reads parsed XML, not a MavenPublication
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 88 [Cat-B]: `getArtifactId` on `org.gradle.api.publish.maven.MavenPublication.artifactId` — DocumentPluginGoals: `plugin.getArtifactId()` on the parsed `PluginXmlParser.Plugin` POJO, not MavenPublication
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 88 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — DocumentPluginGoals: `plugin.getVersion()` on the parsed `PluginXmlParser.Plugin` POJO, not MavenPublication
  - source: `			writer.printf("`%s:%s:%s`%n", plugin.getGroupId(), plugin.getArtifactId(), plugin.getVersion());`
- line 90 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — DocumentPluginGoals: `mojo.getDescription()` on a `PluginXmlParser.Mojo` POJO, not PluginDeclaration
  - source: `			writer.println(mojo.getDescription());`
- line 91 [Cat-B]: `getParameters` on `org.gradle.api.tasks.compile.GroovyCompileOptions.parameters` — DocumentPluginGoals: `mojo.getParameters()` returns a `List<PluginXmlParser.Parameter>` from parsed XML, not GroovyCompileOptions
  - source: `			List<Parameter> parameters = mojo.getParameters().stream().filter(Parameter::isEditable).toList();`
- line 140 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — DocumentPluginGoals: `parameter` is a `PluginXmlParser.Parameter` POJO; getName() is its own field, not IvyArtifact
  - source: `			String name = parameter.getName();`
- line 142 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — DocumentPluginGoals: `parameter.getType()` on a `PluginXmlParser.Parameter` POJO (shortTypeName arg), not IvyArtifact
  - source: `			writer.printf("| `%s`%n", typeNameToJavadocLink(shortTypeName(parameter.getType()), parameter.getType()));`
- line 142 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — DocumentPluginGoals: second `parameter.getType()` call on the same Parameter POJO (typeNameToJavadocLink arg), not IvyArtifact
  - source: `			writer.printf("| `%s`%n", typeNameToJavadocLink(shortTypeName(parameter.getType()), parameter.getType()));`
- line 157 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — DocumentPluginGoals: `parameter.getName()` in writeParameterDetails on a `PluginXmlParser.Parameter` POJO, not IvyArtifact
  - source: `			String name = parameter.getName();`
- line 162 [Cat-B]: `getDescription` on `org.gradle.plugin.devel.PluginDeclaration.description` — DocumentPluginGoals: `parameter.getDescription()` on a `PluginXmlParser.Parameter` POJO, not PluginDeclaration
  - source: `			writer.println(parameter.getDescription());`
- line 168 [Cat-B]: `getType` on `org.gradle.api.publish.ivy.IvyArtifact.type` — DocumentPluginGoals: `parameter.getType()` in writeDetail on a `PluginXmlParser.Parameter` POJO, not IvyArtifact
  - source: `			writeDetail(writer, "Type", typeNameToJavadocLink(parameter.getType()));`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/MavenExec.java`
- line 68 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenExec: getName() is the inherited `org.gradle.api.Task.getName()`, which is not lazy-migrated
  - source: `			Path logFile = Files.createTempFile(getName(), ".log");`
- line 88 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenExec: receiver is `Project`; Project.getConfigurations() is not migrated
  - source: `		Configuration existing = project.getConfigurations().findByName("maven");`
- line 92 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenExec: `project.getConfigurations().create(...)` on Project, not a report task
  - source: `		return project.getConfigurations().create("maven", (maven) -> {`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/MavenPluginPlugin.java`
- line 135 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenPluginPlugin: receiver is `Project`; Project.getConfigurations() is not migrated
  - source: `						project.getConfigurations().getByName(OptionalDependenciesPlugin.OPTIONAL_CONFIGURATION_NAME),`
- line 165 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenPluginPlugin: `project.getConfigurations().create("repositoryContents")` on Project
  - source: `		Configuration repositoryContents = project.getConfigurations().create("repositoryContents");`
- line 167 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenPluginPlugin: getByName(RUNTIME_CLASSPATH...) on Project's ConfigurationContainer
  - source: `				project.getConfigurations().getByName(JavaPlugin.RUNTIME_CLASSPATH_CONFIGURATION_NAME),`
- line 168 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenPluginPlugin: getByName("mavenRepository") on Project's ConfigurationContainer
  - source: `				project.getConfigurations().getByName("mavenRepository"));`
- line 175 [Cat-A]: `setConfiguration` on `org.gradle.api.tasks.diagnostics.DependencyInsightReportTask.configuration` — MavenPluginPlugin: `task` is the local `ResolvedConfigurationMavenRepository` (DefaultTask) which declares its own `setConfiguration(Configuration)`; not the Gradle DependencyInsightReportTask property
  - source: `						task.setConfiguration(repositoryContents);`
- line 176 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — MavenPluginPlugin: `task.getOutputDir()` is the local ResolvedConfigurationMavenRepository's own DirectoryProperty, used here with `.set(...)`
  - source: `						task.getOutputDir()`
- line 183 [Cat-A]: `setDestinationDir` on `org.gradle.api.tasks.javadoc.Groovydoc.destinationDir` — MavenPluginPlugin: `task` is a `Sync` task; AbstractCopyTask.setDestinationDir(File) is not lazy-migrated (only Groovydoc/Javadoc/ScalaDoc.destinationDir are)
  - source: `				task.setDestinationDir(`
- line 200 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenPluginPlugin: `copySpec.from(project.getConfigurations().getByName(...))` on Project
  - source: `		copySpec.from(project.getConfigurations().getByName(MavenRepositoryPlugin.MAVEN_REPOSITORY_CONFIGURATION_NAME));`
- line 270 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — MavenPluginPlugin: getSourceSets() on `JavaPluginExtension`, returning SourceSetContainer; not CodeQualityExtension
  - source: `		SourceSetContainer sourceSets = project.getExtensions().getByType(JavaPluginExtension.class).getSourceSets();`
- line 293 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — MavenPluginPlugin: `sourceSet.getOutput()` is `SourceSet.getOutput()` (SourceSetOutput), not the Jacoco extension property
  - source: `			task.from(sourceSet.getOutput().getClassesDirs(), (sync) -> sync.into("target/classes"));`
- line 295 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MavenPluginPlugin: `project.getVersion()` is `Project.getVersion()` (Object), not a MavenPublication property
  - source: `			task.getInputs().property("version", project.getVersion());`
- line 322 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — MavenPluginPlugin: `prepareMavenBinaries.getOutputDir()` is the PrepareMavenBinaries task's own DirectoryProperty, set lazily via `.set(...)`
  - source: `					(prepareMavenBinaries) -> prepareMavenBinaries.getOutputDir()`
- line 337 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MavenPluginPlugin: `project.getVersion().toString()` on `Project`, not MavenPublication
  - source: `		return input.replace("{{version}}", project.getVersion().toString());`
- line 342 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — MavenPluginPlugin: `project.getConfigurations().create("versionProperties")` on Project
  - source: `			task.setResolvedBoms(project.getConfigurations().create("versionProperties"));`
- line 343 [Cat-B]: `getDestination` on `org.gradle.api.publish.ivy.tasks.GenerateIvyDescriptor.destination` — MavenPluginPlugin: `task.getDestination()` is the local ExtractVersionProperties task's own RegularFileProperty, set via `.set(...)`; not GenerateIvyDescriptor
  - source: `			task.getDestination()`
- line 382 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — MavenPluginPlugin: `edit` is a `io.spring.javaformat.formatter.FileEdit`; getFile() returns a java.io.File, not a PublicationArtifact
  - source: `			Path relativePath = output.toPath().relativize(edit.getFile().toPath());`
- line 383 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — MavenPluginPlugin: getOutputDir() in FormatHelpMojoSource.save is that nested task's own DirectoryProperty
  - source: `			Path outputLocation = getOutputDir().getAsFile().get().toPath().resolve(relativePath);`
- line 435 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — MavenPluginPlugin: `context.getDetails().getId()` returns a `ModuleVersionIdentifier`, not PluginDeclaration
  - source: `				ModuleVersionIdentifier id = context.getDetails().getId();`
- line 436 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenPluginPlugin: `id` is a `ModuleVersionIdentifier`; getName() is its own coordinate accessor, not IvyArtifact
  - source: `				files.addFile(id.getName() + "-" + id.getVersion() + ".pom");`
- line 436 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MavenPluginPlugin: `id.getVersion()` on a `ModuleVersionIdentifier`, not MavenPublication
  - source: `				files.addFile(id.getName() + "-" + id.getVersion() + ".pom");`
- line 461 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — MavenPluginPlugin: `result.getId()` on a `ResolvedArtifactResult` returns a ComponentArtifactIdentifier, not PluginDeclaration
  - source: `				if (result.getId().getComponentIdentifier() instanceof ModuleComponentIdentifier identifier) {`
- line 462 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — MavenPluginPlugin: `result.getFile()` on a `ResolvedArtifactResult` returns java.io.File, not a PublicationArtifact
  - source: `					String fileName = result.getFile()`
- line 463 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — MavenPluginPlugin: `.getName()` chained off the resolved artifact's java.io.File, not IvyArtifact
  - source: `						.getName()`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MavenPluginPlugin: `identifier.getVersion()` on a `ModuleComponentIdentifier` (first use in replace), not MavenPublication
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MavenPluginPlugin: `identifier.getVersion()` on a `ModuleComponentIdentifier` (second use in replace), not MavenPublication
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 464 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MavenPluginPlugin: `identifier.getVersion()` on a `ModuleComponentIdentifier` (replacement-string argument), not MavenPublication
  - source: `						.replace(identifier.getVersion() + "-" + identifier.getVersion(), identifier.getVersion());`
- line 465 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — MavenPluginPlugin: getOutputDir() in ResolvedConfigurationMavenRepository.createRepository is that task's own DirectoryProperty
  - source: `					File repositoryLocation = getOutputDir()`
- line 466 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — MavenPluginPlugin: `identifier.getModule()` on a `ModuleComponentIdentifier`, not IvyPublication
  - source: `						.dir(identifier.getGroup().replace('.', '/') + "/" + identifier.getModule() + "/"`
- line 467 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — MavenPluginPlugin: `identifier.getVersion()` on a `ModuleComponentIdentifier` building the repo path, not MavenPublication
  - source: `								+ identifier.getVersion() + "/" + fileName)`
- line 472 [Cat-B]: `getFile` on `org.gradle.api.publish.PublicationArtifact.file` — MavenPluginPlugin: `result.getFile()` on a `ResolvedArtifactResult` returns java.io.File for the Files.copy source, not a PublicationArtifact
  - source: `						Files.copy(result.getFile().toPath(), repositoryLocation.toPath(),`
- line 509 [Cat-B]: `getDestination` on `org.gradle.api.publish.ivy.tasks.GenerateIvyDescriptor.destination` — MavenPluginPlugin: getDestination() in ExtractVersionProperties.writeProperties is that task's own RegularFileProperty, already used as `.getAsFile().get()`
  - source: `			File outputFile = getDestination().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/PrepareMavenBinaries.java`
- line 53 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — PrepareMavenBinaries: `getProject().getConfigurations()` on Project; not a report task
  - source: `		ConfigurationContainer configurations = getProject().getConfigurations();`
- line 72 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — PrepareMavenBinaries: getOutputDir() is this task's own abstract DirectoryProperty, passed to `sync.into(...)` directly
  - source: `			sync.into(getOutputDir());`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForConflicts.java`
- line 81 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckClasspathForConflicts: `entry` is a `java.util.jar.JarEntry`; `getName()` is JDK API, not a Gradle property accessor.
  - source: `							classpathContents.add(entry.getName(), file.getAbsolutePath());`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForProhibitedDependencies.java`
- line 69 [Cat-B]: `getId` on `org.gradle.plugin.devel.PluginDeclaration.id` — CheckClasspathForProhibitedDependencies: receiver is `ResolvedDependencyResult.getModuleVersion()` returning `ResolvedModuleVersion`; `getId()` is not on PluginDeclaration.
  - source: `			.map((artifact) -> artifact.getModuleVersion().getId())`
- line 71 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckClasspathForProhibitedDependencies: `id` is `org.gradle.api.artifacts.ModuleVersionIdentifier`; its `getName()` is unchanged, not the IvyArtifact property.
  - source: `			.map((id) -> id.getGroup() + ":" + id.getName())`
- line 88 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckClasspathForProhibitedDependencies: `id` is a `ModuleVersionIdentifier` parameter in `prohibitedSlf4j`, distinct from the IvyArtifact name property.
  - source: `		return id.getGroup().equals("org.slf4j") && id.getName().equals("jcl-over-slf4j");`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForUnconstrainedDirectDependencies.java`
- line 62 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — CheckClasspathForUnconstrainedDirectDependencies: `selector` is `org.gradle.api.artifacts.component.ModuleComponentSelector` (unconstrained-dependencies stream); not IvyPublication.
  - source: `			.map((selector) -> selector.getGroup() + ":" + selector.getModule())`
- line 70 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — CheckClasspathForUnconstrainedDirectDependencies: `selector` is a `ModuleComponentSelector` in the constraints stream; same non-Gradle-property accessor as line 62.
  - source: `			.map((selector) -> selector.getGroup() + ":" + selector.getModule())`

### `buildSrc/src/main/java/org/springframework/boot/build/classpath/CheckClasspathForUnnecessaryExclusions.java`
- line 72 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — CheckClasspathForUnnecessaryExclusions: `getProject().getConfigurations()` is `org.gradle.api.Project.getConfigurations()`, which is not lazy-migrated.
  - source: `		this.configurations = getProject().getConfigurations();`
- line 159 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckClasspathForUnnecessaryExclusions: `dependency` is `org.gradle.api.artifacts.ModuleDependency`; `getName()` returns the module name, not the IvyArtifact property.
  - source: `		return dependency.getGroup() + ":" + dependency.getName();`
- line 163 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — CheckClasspathForUnnecessaryExclusions: `rule` is `org.gradle.api.artifacts.ExcludeRule`; its `getModule()` is unrelated to IvyPublication.
  - source: `		return rule.getGroup() + ":" + rule.getModule();`
- line 167 [Cat-B]: `getModule` on `org.gradle.api.publish.ivy.IvyPublication.module` — CheckClasspathForUnnecessaryExclusions: `identifier` is `org.gradle.api.artifacts.component.ModuleComponentIdentifier`; `getModule()` here is the identifier's module name.
  - source: `		return identifier.getGroup() + ":" + identifier.getModule();`

### `buildSrc/src/main/java/org/springframework/boot/build/cli/HomebrewFormula.java`
- line 63 [Cat-B]: `getProperties` on `org.gradle.api.tasks.WriteProperties.properties` — HomebrewFormula: `getProperties()` is this task's own `abstract MapProperty<String,Object>` getter, already lazy; not WriteProperties.
  - source: `		MapProperty<String, Object> properties = getProperties();`
- line 66 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — HomebrewFormula: `project.getVersion()` is `org.gradle.api.Project.getVersion()`, which is not lazy-migrated.
  - source: `		getProperties().put("version", project.getVersion().toString());`
- line 102 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — HomebrewFormula: `getOutputDir()` is this task's own `abstract DirectoryProperty`; not CreateStartScripts.
  - source: `			copy.into(getOutputDir());`

### `buildSrc/src/main/java/org/springframework/boot/build/devtools/DocumentDevtoolsPropertyDefaults.java`
- line 99 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — DocumentDevtoolsPropertyDefaults: `getOutputFile()` is this task's own `abstract RegularFileProperty`; already lazy, not ConventionReportTask.
  - source: `		try (PrintWriter writer = new PrintWriter(new FileWriter(getOutputFile().getAsFile().get()))) {`

### `buildSrc/src/main/java/org/springframework/boot/build/docs/ApplicationRunner.java`
- line 107 [Cat-B]: `getOutput` on `org.gradle.testing.jacoco.plugins.JacocoTaskExtension.output` — ApplicationRunner: `getOutput()` is this task's own `abstract RegularFileProperty`; not the Jacoco extension output.
  - source: `		File outputFile = getOutput().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/docs/DocumentVersionProperties.java`
- line 68 [Cat-B]: `getOutputFile` on `org.gradle.api.tasks.diagnostics.ConventionReportTask.outputFile` — DocumentVersionProperties: `getOutputFile()` is this task's own `abstract RegularFileProperty`; already lazy, not ConventionReportTask.
  - source: `		File outputFile = getOutputFile().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/optional/OptionalDependenciesPlugin.java`
- line 43 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — OptionalDependenciesPlugin: `project.getConfigurations()` is `org.gradle.api.Project.getConfigurations()`, not lazy-migrated.
  - source: `		Configuration optional = project.getConfigurations().create("optional");`
- line 49 [Cat-B]: `getSourceSets` on `org.gradle.api.plugins.quality.CodeQualityExtension.sourceSets` — OptionalDependenciesPlugin: `getSourceSets()` is on `org.gradle.api.plugins.JavaPluginExtension`, not CodeQualityExtension.
  - source: `				.getSourceSets();`
- line 51 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — OptionalDependenciesPlugin: `project.getConfigurations()` (implementation extendsFrom wiring) is Project's own accessor, not lazy-migrated.
  - source: `				project.getConfigurations()`
- line 54 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — OptionalDependenciesPlugin: `project.getConfigurations()` (annotationProcessor wiring) is Project's own accessor, not lazy-migrated.
  - source: `				project.getConfigurations()`

### `buildSrc/src/main/java/org/springframework/boot/build/properties/BuildProperties.java`
- line 30 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — BuildProperties: `BuildProperties.class.getName()` is `java.lang.Class.getName()`, not a Gradle property accessor.
  - source: `	private static final String PROPERTY_NAME = BuildProperties.class.getName();`

### `buildSrc/src/main/java/org/springframework/boot/build/springframework/CheckFactoriesFile.java`
- line 66 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — CheckFactoriesFile: `getName()` is `org.gradle.api.Task.getName()` (the task name), not the IvyArtifact property.
  - source: `		getOutputDirectory().convention(getProject().getLayout().getBuildDirectory().dir(getName()));`
- line 95 [Cat-B]: `getSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — CheckFactoriesFile: `getSource()` is this task's own method returning `FileTree`, not the Javadoc options source.
  - source: `		getSource().forEach(this::check);`
- line 112 [Cat-B]: `getOutputDirectory` on `org.gradle.api.plugins.antlr.AntlrTask.outputDirectory` — CheckFactoriesFile: `getOutputDirectory()` is this task's own `abstract DirectoryProperty`; not AntlrTask.
  - source: `		File outputFile = getOutputDirectory().file("failure-report.txt").get().getAsFile();`

### `buildSrc/src/main/java/org/springframework/boot/build/starters/DocumentStarters.java`
- line 56 [Cat-B]: `getConfigurations` on `org.gradle.api.tasks.diagnostics.AbstractDependencyReportTask.configurations` — DocumentStarters: `getProject().getConfigurations()` is `org.gradle.api.Project.getConfigurations()`, not lazy-migrated.
  - source: `		this.starters = getProject().getConfigurations().create("starters");`
- line 61 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — DocumentStarters: `project.getPath()` is `org.gradle.api.Project.getPath()`, not the EarModule path.
  - source: `					dependency.put("path", project.getPath());`
- line 102 [Cat-B]: `getOutputDir` on `org.gradle.jvm.application.tasks.CreateStartScripts.outputDir` — DocumentStarters: `getOutputDir()` is this task's own `abstract DirectoryProperty`; not CreateStartScripts.
  - source: `		File output = new File(getOutputDir().getAsFile().get(), name + ".adoc");`

### `buildSrc/src/main/java/org/springframework/boot/build/starters/StarterMetadata.java`
- line 85 [Cat-B]: `getDestination` on `org.gradle.api.publish.ivy.tasks.GenerateIvyDescriptor.destination` — StarterMetadata: `getDestination()` is this task's own `abstract RegularFileProperty`; not GenerateIvyDescriptor.
  - source: `		File destination = getDestination().getAsFile().get();`

### `buildSrc/src/main/java/org/springframework/boot/build/starters/StarterPlugin.java`
- line 79 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — StarterPlugin: `classpath` is `org.gradle.api.artifacts.Configuration`; `getName()` is the configuration name, not IvyArtifact (ForConflicts task name).
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForConflicts"),`
- line 80 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — StarterPlugin: `task` is the custom `CheckClasspathForConflicts`, which declares its own `setClasspath(FileCollection)`; not Checkstyle.
  - source: `					CheckClasspathForConflicts.class, (task) -> task.setClasspath(classpath));`
- line 86 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — StarterPlugin: `classpath.getName()` is the `Configuration` name used for the ForUnnecessaryExclusions task name; not IvyArtifact.
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForUnnecessaryExclusions"),`
- line 87 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — StarterPlugin: `task` is the custom `CheckClasspathForUnnecessaryExclusions`, which declares its own `setClasspath(Configuration)`; not Checkstyle.
  - source: `					CheckClasspathForUnnecessaryExclusions.class, (task) -> task.setClasspath(classpath));`
- line 94 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — StarterPlugin: `classpath.getName()` is the `Configuration` name used for the ForUnconstrainedDirectDependencies task name; not IvyArtifact.
  - source: `			.register("check" + StringUtils.capitalize(classpath.getName() + "ForUnconstrainedDirectDependencies"),`
- line 95 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — StarterPlugin: `task` is the custom `CheckClasspathForUnconstrainedDirectDependencies`, which declares its own `setClasspath(Configuration)`; not Checkstyle.
  - source: `					CheckClasspathForUnconstrainedDirectDependencies.class, (task) -> task.setClasspath(classpath));`

### `buildSrc/src/main/java/org/springframework/boot/build/test/autoconfigure/TestAutoConfigurationPlugin.java`
- line 50 [Cat-A]: `setSource` on `org.gradle.external.javadoc.MinimalJavadocOptions.source` — TestAutoConfigurationPlugin: `task` is the custom `CheckAutoConfigureImports`; it declares its own `setSource(...)`, not the Javadoc options source.
  - source: `					task.setSource(mainSourceSet.getResources());`
- line 53 [Cat-A]: `setClasspath` on `org.gradle.api.plugins.quality.Checkstyle.classpath` — TestAutoConfigurationPlugin: `task` is the custom `CheckAutoConfigureImports`; it declares its own `setClasspath(...)`, not Checkstyle.
  - source: `					task.setClasspath(classpath);`

### `buildSrc/src/main/java/org/springframework/boot/build/testing/TestResultsOverview.java`
- line 67 [Cat-B]: `getPath` on `org.gradle.plugins.ear.descriptor.EarModule.path` — TestResultsOverview: `task` is a Gradle `Test`/`DefaultTask`; `getPath()` is `org.gradle.api.Task.getPath()`, not the EarModule path.
  - source: `				System.err.println(task.getPath());`
- line 69 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — TestResultsOverview: `failure.descriptor` is `org.gradle.api.tasks.testing.TestDescriptor`; `getName()` is the test descriptor name, not IvyArtifact.
  - source: `					.println("    " + failure.descriptor.getClassName() + " > " + failure.descriptor.getName()));`
- line 86 [Cat-B]: `getName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — TestResultsOverview: `this.descriptor` is a `TestDescriptor` field in the comparator; its `getName()` is the descriptor name, unrelated to IvyArtifact.
  - source: `				comparison = this.descriptor.getName().compareTo(other.descriptor.getName());`

### `buildSrc/src/main/java/org/springframework/boot/build/toolchain/ToolchainExtension.java`
- line 41 [Cat-B]: `getVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ToolchainExtension: `systemRequirements.getJava().getVersion()` resolves on `SystemRequirementsExtension`'s Java requirement, returning a version String; not MavenPublication.
  - source: `			.convention(project.provider(() -> JavaLanguageVersion.of(systemRequirements.getJava().getVersion())));`

### `buildSrc/src/main/java/org/springframework/boot/build/toolchain/ToolchainPlugin.java`
- line 40 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — ToolchainPlugin: `toolchain` is the local `ToolchainExtension`; `getJavaVersion()` is its own method returning plain `JavaLanguageVersion`, not JavaExec.
  - source: `		JavaLanguageVersion toolchainVersion = toolchain.getJavaVersion();`
- line 47 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — ToolchainPlugin: `toolchain.getJavaVersion()` in `configure` is the same `ToolchainExtension` accessor as line 40, not JavaExec.
  - source: `		if (!isJavaVersionSupported(toolchain, toolchain.getJavaVersion())) {`
- line 51 [Cat-B]: `getJavaVersion` on `org.gradle.api.tasks.JavaExec.javaVersion` — ToolchainPlugin: `toolchain.getJavaVersion()` passed to `configureTestToolchain` is the `ToolchainExtension` accessor, not JavaExec.
  - source: `			configureTestToolchain(project, toolchain.getJavaVersion());`

### `buildSrc/src/test/java/org/springframework/boot/build/artifacts/ArtifactReleaseTests.java`
- line 36 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactReleaseTests: `project` is `org.gradle.api.Project` (ProjectBuilder); `setVersion` is Project's own method, not lazy-migrated (snapshot case).
  - source: `		project.setVersion("1.2.3-SNAPSHOT");`
- line 43 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactReleaseTests: same `Project.setVersion` call for the milestone (M1) test case; not MavenPublication.
  - source: `		project.setVersion("1.2.3-M1");`
- line 50 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactReleaseTests: same `Project.setVersion` call for the release-candidate (RC1) test case; not MavenPublication.
  - source: `		project.setVersion("1.2.3-RC1");`
- line 57 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactReleaseTests: same `Project.setVersion` call for the release test case; not MavenPublication.
  - source: `		project.setVersion("1.2.3");`
- line 64 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactReleaseTests: same `Project.setVersion` call for the snapshot-repository test case; not MavenPublication.
  - source: `		project.setVersion("1.2.3-SNAPSHOT");`
- line 71 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactReleaseTests: same `Project.setVersion` call for the 4.0.0-M1 test case; not MavenPublication.
  - source: `		project.setVersion("4.0.0-M1");`
- line 79 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactReleaseTests: same `Project.setVersion` call for the 4.0.0-RC1 test case; not MavenPublication.
  - source: `		project.setVersion("4.0.0-RC1");`
- line 87 [Cat-A]: `setVersion` on `org.gradle.api.publish.maven.MavenPublication.version` — ArtifactReleaseTests: same `Project.setVersion` call for the final release test case; not MavenPublication.
  - source: `		project.setVersion("1.2.3");`

### `buildSrc/src/test/java/org/springframework/boot/build/groovyscripts/SpringRepositoriesExtensionTests.java`
- line 84 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringRepositoriesExtensionTests: Mockito `verify` on a `MavenArtifactRepository` mock; `MavenArtifactRepository.setName` is not in the migration data (only IvyArtifact.name was migrated).
  - source: `		verify(this.repositories.get(0)).setName("spring-oss-snapshot");`
- line 94 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringRepositoriesExtensionTests: `verify` on the commercial-release `MavenArtifactRepository` mock; not the migrated IvyArtifact setter.
  - source: `		verify(this.repositories.get(0)).setName("spring-commercial-release");`
- line 98 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringRepositoriesExtensionTests: `verify` on the commercial-snapshot `MavenArtifactRepository` mock (index 1); not IvyArtifact.
  - source: `		verify(this.repositories.get(1)).setName("spring-commercial-snapshot");`
- line 101 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringRepositoriesExtensionTests: `verify` on the oss-snapshot `MavenArtifactRepository` mock (index 2); not IvyArtifact.
  - source: `		verify(this.repositories.get(2)).setName("spring-oss-snapshot");`
- line 118 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringRepositoriesExtensionTests: `verify` on the commercial-milestone `MavenArtifactRepository` mock; not the migrated IvyArtifact setter.
  - source: `		verify(this.repositories.get(0)).setName("spring-commercial-release");`
- line 136 [Cat-A]: `setName` on `org.gradle.api.publish.ivy.IvyArtifact.name` — SpringRepositoriesExtensionTests: `verify` on the commercial-release `MavenArtifactRepository` mock in the release test; not IvyArtifact.
  - source: `		verify(this.repositories.get(0)).setName("spring-commercial-release");`
