# Gradle 10 Migration — Deferred/Skipped Hits

The scanner's CONFIRMED marker is heuristic (based only on file imports and the
accessor name). Every entry below was evaluated against the receiver-type
ladder in `tasks/06-migrate-build-scripts.md` and left unchanged because the
receiver is not an `org.gradle` type whose property is migrated — either a
user-defined class that happens to have the same accessor name, or a
third-party / non-Gradle class. No code change is required for Gradle 10.

## Category A (scanner-confirmed false positives)

### User-defined tasks whose own `setClasspath(...)` / `setSource(...)` is still valid

- `build-plugin/.../gradle/plugin/JavaPluginAction.java:121,148`
  `resolveMainClassName.setClasspath(classpath)` — receiver is
  `ResolveMainClassName` (user-defined `DefaultTask` in
  `org.springframework.boot.gradle.plugin`), declares its own
  `setClasspath(Object)` / `setClasspath(FileCollection)`.
- `build-plugin/.../gradle/plugin/ResolveMainClassName.java:89`
  `setClasspath((Object) classpath)` — self-call inside the user-defined
  `ResolveMainClassName` class.
- `buildSrc/.../build/JavaConventions.java:361`
  `CheckClasspathForProhibitedDependencies.class, (task) -> task.setClasspath(classpath)`
  — `CheckClasspathForProhibitedDependencies` is a user-defined `DefaultTask`
  with its own `setClasspath(Configuration)`.
- `buildSrc/.../build/JavaConventions.java:372,379` `task.setSource(...)`
  and `373,380` `task.setClasspath(...)` — task is
  `CheckAotFactories` / `CheckSpringFactories` (subclasses of user-defined
  `CheckFactoriesFile`), which declare their own `setSource(Object)` /
  `setClasspath(Object)`.
- `buildSrc/.../build/AntoraConventions.java:104,121`
  `task.setSource(project.files(ANTORA_SOURCE_DIR))` and
  `macrosTask.setClasspath(javadocMacros)` — receiver is `CheckJavadocMacros`
  (user-defined `DefaultTask` with its own setters).
- `buildSrc/.../build/antora/ConsumableContentContribution.java:88`,
  `SourceContribution.java:71` — `task.setSource(configuration)` on a
  user-defined task.
- `buildSrc/.../build/autoconfigure/AutoConfigurationPlugin.java:132,133,140,141`
  `task.setSource(...)` / `task.setClasspath(...)` on user-defined task types.
- `buildSrc/.../build/context/properties/ConfigurationPropertiesPlugin.java:157`
  `check.setSource(...)` on a user-defined task.
- `buildSrc/.../build/starters/StarterPlugin.java:80,87,95` `task.setClasspath(classpath)`
  on user-defined `CheckClasspathForConflicts` /
  `CheckClasspathForUnnecessaryExclusions` /
  `CheckClasspathForUnconstrainedDirectDependencies` tasks.
- `buildSrc/.../build/test/autoconfigure/TestAutoConfigurationPlugin.java:50,53`
  `task.setSource(...)` / `task.setClasspath(...)` on user-defined task.
- `buildSrc/.../build/EclipseConventions.java:68,79`
  `task.setOutputFile(project.file(...))` — task is a user-defined type.
- `build-plugin/.../gradle/plugin/SpringBootAotPlugin.java:218`
  `task.setClasspathRoots(testSourceSet.getOutput())` — user-defined setter
  on `ProcessTestAot`.

### Third-party plugin APIs (non-`org.gradle` package)

- `buildSrc/.../build/JavaConventions.java:291`
  `Format.setEncoding("UTF-8")` — `Format` is
  `io.spring.javaformat.gradle.tasks.Format` from the `spring-javaformat`
  plugin, not a Gradle-migrated type.
- `build-plugin/.../gradle/tasks/bundling/BootZipCopyAction.java:172`
  `zipOutputStream.setEncoding(this.encoding)` — `ZipArchiveOutputStream` is
  Apache Commons Compress.
- `build-plugin/.../gradle/tasks/bundling/BootZipCopyAction.java:590`
  `entry.setComment("UNPACK")` — `java.util.zip.ZipEntry`, JDK API.

### Non-migrated Gradle APIs whose accessor name collides with a migrated one

- `buildSrc/.../build/mavenplugin/MavenPluginPlugin.java:183,238,290`
  `task.setDestinationDir(...)` — receiver is `org.gradle.api.tasks.Sync`,
  whose `setDestinationDir(File)` is not part of `migration-data.json`
  (only `Javadoc` / `Groovydoc` / `ScalaDoc.destinationDir` migrated).
- `MavenPublishingConventions.java:71,72`, `MavenRepositoryPlugin.java:64,65`,
  `antora/ConsumableContentContribution.java:99`, `TestAutoConfigurationPlugin`,
  `SpringRepositoriesExtensionTests.java` — `setName(...)`, `setUrl(...)`,
  `setClassifier(...)` calls on `MavenArtifactRepository` /
  `MavenArtifactRepository` / `MavenArtifact` — these accessors are not
  migrated; their Gradle 10 signatures still accept the same arguments.
- `AbstractBootArchiveTests.java:111,148,158,221,233` and
  `BootBuildImageTests.java:76,87`, `BuildInfoTests.java:111`,
  `buildSrc/.../artifacts/ArtifactReleaseTests.java:36-87`
  `project.setVersion("...")` — `Project.setVersion(Object)` remains; the
  scanner matches against `MavenPublication.setVersion` / `DeploymentDescriptor.setVersion`.

## Category B (scanner-confirmed false positives)

All remaining Cat-B CONFIRMED hits are cases where the accessor call is valid
in Gradle 10:

- `.getFiles()` on `ConfigurableFileCollection` (e.g.
  `compile.getClasspath().getFiles()`, `BootRun.getClasspath().getFiles()`)
  — the scanner's `PROVIDER_CHAIN` allow-list doesn't include `.getFiles()`.
- `compile.getDestinationDirectory()` inside `.flatMap { ... }` chains in
  `ArchitecturePlugin` and `MavenMetadataVersionResolver` — the property is
  already a `DirectoryProperty` in both Gradle 9 and 10 (no migration needed).
- `project.getVersion()` — `Project.getVersion()` returns `Object` and is not
  migrated; collides by name with `MavenPublication.version`.
- `javaApplication.getApplicationDefaultJvmArgs()` passed directly to a
  `convention(...)` that accepts a `Provider` — now a `ListProperty` and
  therefore already a `Provider`; no `.get()` required.
- `javaPluginExtension.getSourceSets()` in `JavaConventions:366` — receiver is
  `JavaPluginExtension`, whose `getSourceSets()` is unaffected; the name
  collides with `CodeQualityExtension.sourceSets`.
- `toolchain.getJavaVersion()` in `ToolchainPlugin` — `toolchain` is the
  user-defined `ToolchainExtension`, not `Test` / `JavaExec`.
- Scanner lines in `RepositoryTransformersExtension` / `MavenMetadataVersionResolver`
  that were already migrated to `getUrl().get()` but whose source line number
  shifted under the pattern.
- Various `exclusion.getGroupId()` / `getArtifactId()` / `identifier.getVersion()`
  calls in `MavenPluginPlugin` and `BomExtension` where the receiver is a POM
  DOM helper (e.g. `groovy.util.Node`) or a Spring-owned `Library` /
  `DependencyIdentifier`, not `MavenPublication`.

## Category C

All Cat-C DSL operator mutations were resolved by rewriting `compilerArgs <<`,
`compilerArgs -=`, and `jvmArgs +=` in the build scripts; none remain.
