# Migration Notes

After processing the scanner output, the `apply_migrations.py` deferrals that
still report as `[CONFIRMED]` on re-scan are all false positives driven by
method-name collisions between scanner-flagged Gradle types and non-Gradle or
user-defined receivers. Each entry below names the actual type at the call
site so future reviewers can verify without re-deriving it.

## Remaining scanner `[CONFIRMED]` entries after task 06

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/JavaPluginAction.java`
- line 123: `resolveMainClassName.setClasspath(classpath)` — receiver is the user-defined `ResolveMainClassName extends DefaultTask`, whose own `setClasspath(FileCollection)` overload matches; `AbstractCompile.classpath` is unrelated.
- line 151: `resolveMainClassName.setClasspath(classpath)` — same user-defined task, but invoked from `configureResolveBootTestMainClassName`; the Callable-typed `classpath` routes to `ResolveMainClassName.setClasspath(Object)`.
- line 366: `compile.getClasspath().getFiles()` — `JavaCompile.getClasspath()` now returns `ConfigurableFileCollection`, which still exposes `getFiles()`; no rewrite needed (the scanner confirms only because `AbstractCompile.classpath` has a `file_collection` kind).

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/plugin/ApplicationPluginAction.java`
- line 76: `javaApplication.getApplicationDefaultJvmArgs()` is passed directly to `BootRun.getJvmArguments().convention(Provider)`; the value is consumed as a `Provider<List<String>>`, which the new `ListProperty<String>` return already satisfies — no `.get()` insertion is appropriate here.

### `build-plugin/spring-boot-gradle-plugin/src/main/java/org/springframework/boot/gradle/tasks/run/BootRun.java`
- line 65: `getClasspath().getFiles()` is a **snapshot** of the current classpath used when re-assigning via `getClasspath().setFrom(...)`; the scanner CONFIRMS `JavaExec.classpath` but the `.getFiles()` call is legitimate on the new `ConfigurableFileCollection`.

### `buildSrc/src/main/java/org/springframework/boot/build/JavaConventions.java`
- line 361: `task.setClasspath(classpath)` — receiver is `CheckClasspathForProhibitedDependencies extends DefaultTask` with its own `setClasspath(Configuration)` setter defined in that task class; not a Gradle-owned classpath property.
- line 373: `task.setClasspath(main.getOutput().getClassesDirs())` — receiver is `CheckAotFactories extends CheckFactoriesFile extends DefaultTask`, and `CheckFactoriesFile` declares `setClasspath(Object)` directly.
- line 380: `task.setClasspath(main.getOutput().getClassesDirs())` — same story for `CheckSpringFactories`, sharing `CheckFactoriesFile`'s user-defined setter.
- line 366: `JavaPluginExtension.getSourceSets()` returns `SourceSetContainer` (not a Gradle-10 lazy `Property`); the scanner flags because `CodeQualityExtension.sourceSets` shares the method name.

### `buildSrc/src/main/java/org/springframework/boot/build/antora/ConsumableContentContribution.java`
- line 104: `Object version = getProject().getVersion()` — `Project.getVersion()` still returns `Object` in Gradle 10; `MavenPublication.version` is the unrelated scanner match.

### `buildSrc/src/main/java/org/springframework/boot/build/architecture/ArchitecturePlugin.java`
- line 49: `.flatMap((compile) -> compile.getDestinationDirectory())` — `JavaCompile.getDestinationDirectory()` already returned `DirectoryProperty` pre-migration; used here as a `Provider<Directory>` via `flatMap`, which is correct.
- line 55: `.flatMap((compile) -> compile.getDestinationDirectory())` — identical pattern but on `KotlinCompileTool`; the lambda yields `Provider<Directory>` and the surrounding `flatMap` unwraps it properly.

### `buildSrc/src/main/java/org/springframework/boot/build/bom/BomPlugin.java`
- line 177: `exclusion.getGroupId()` — `exclusion` is `ModuleDependency.getExcludeRules()` element (`ExcludeRule`), whose `getGroupId()` is a plain `String`; `MavenPublication.groupId` is a name collision.
- line 178: `exclusion.getArtifactId()` — same `ExcludeRule` receiver; `ExcludeRule.getModule()` pairs with this `getArtifactId()` as plain string accessors.
- line 257: `library.getVersion().getVersion()` (first call) — `library` is the spring-boot-local `Library` POJO with its own `getVersion()` returning a user-defined `LibraryVersion`; not `MavenPublication`.
- line 257: `library.getVersion().getVersion()` (second call) — the inner `.getVersion()` is on `LibraryVersion`, a POJO with a plain `String` getter; the `.toString()` tail call would be wrong if this were a lazy property.

### `buildSrc/src/main/java/org/springframework/boot/build/context/properties/ConfigurationPropertiesPlugin.java`
- line 119: `mainSourceSet.getJava().getDestinationDirectory().dir(...)` — receiver is `SourceDirectorySet`, whose `getDestinationDirectory()` already returned `DirectoryProperty` in Gradle 9; consumed as `Provider<Directory>` via `.dir(path)`.
- line 179: `.flatMap((javaCompile) -> javaCompile.getDestinationDirectory()...)` — `JavaCompile.getDestinationDirectory()` yields `DirectoryProperty` inside a `flatMap`, so the provider chaining is correct.

### `buildSrc/src/main/java/org/springframework/boot/build/mavenplugin/MavenPluginPlugin.java`
- line 295: `project.getVersion()` passed to `task.getInputs().property(...)` — `Project.getVersion()` still returns `Object`; registering it as an input property is unaffected by the migration.
- line 337: `project.getVersion().toString()` inside a string-replace helper — same `Project.getVersion()` `Object` contract; `.toString()` remains valid.
- line 436: `id.getName() + "-" + id.getVersion()` — `id` is `ModuleVersionIdentifier` (plain Gradle dependency coordinate), not any `MavenPublication`; both accessors are non-lazy `String` getters.
- line 464 (first): `identifier.getVersion()` for the leading `replace` argument — `identifier` is `ModuleVersionIdentifier`; the accessor is a plain `String` getter on a coordinate model.
- line 464 (second): `identifier.getVersion()` producing the `- <version>` midfix — same receiver; reused to build the replacement token, still a plain `String`.
- line 464 (third): `identifier.getVersion()` in the third argument (replacement value) — same `ModuleVersionIdentifier` `getVersion()` plain accessor.
- line 467: `identifier.getVersion()` embedded in a file path — same `ModuleVersionIdentifier` coordinate field, unaffected by `MavenPublication.version` becoming lazy.

### `buildSrc/src/main/java/org/springframework/boot/build/toolchain/ToolchainPlugin.java`
- line 40: `toolchain.getJavaVersion()` — receiver is the user-defined `ToolchainExtension` whose `getJavaVersion()` returns a plain `JavaLanguageVersion`; `Test.javaVersion` is an unrelated read-only name match.
- line 47: `toolchain.getJavaVersion()` in `isJavaVersionSupported(...)` — same `ToolchainExtension` plain accessor; no Gradle lazy property is involved.
- line 51: `configureTestToolchain(project, toolchain.getJavaVersion())` — third call site of the same user-defined `ToolchainExtension.getJavaVersion()` accessor.
