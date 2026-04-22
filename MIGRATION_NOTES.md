# Migration Notes

Carry-over punch list for the Gradle 10 lazy property API migration. Tasks 07 and 08
will resolve the remaining items using the compiler output to pinpoint each call site.

## Summary of handled changes in this commit

- Applied all unambiguous Cat-A rewrites via `apply_migrations.py` (23 sites).
- Hand-applied the remaining Cat-A sites whose receiver was confirmed to be a
  Gradle-migrated type:
  - `BootRun#sourceResources` / `BootRun#exec`: `setClasspath(...)` and `setJvmArgs(...)`
    rewritten as `getClasspath().setFrom(...)` (with a `.getFiles()` snapshot for the
    circular reference) and `getJvmArgs().set(getJvmArgs().get())`.
  - `ProcessAot#exec` / `ProcessTestAot#exec`: `setArgs(args)` → `getArgs().set(args)`.
  - `AbstractAot#processorArgs`: `super.getArgs()` → `super.getArgs().get()`.
  - `BootArchiveSupport#createCopyAction`: `jar.isPreserveFileTimestamps()` and
    `jar.getMetadataCharset()` resolved with `.get()`.
  - `MavenExec` constructor: `setClasspath(...)` → `getClasspath().setFrom(...)`.
  - `JavaConventions#configureJavaConventions`: `getCompilerArgs()` / `setCompilerArgs`
    routed through the `ListProperty`.
  - `JavaConventions#configureCheckstyle`: `checkstyle.getToolVersion()` resolved with
    `.get()` before string concatenation.
  - `RepositoryTransformersExtension`: `repository.getUrl()` → `repository.getUrl().get()`
    at all three call sites (the getter now returns `Property<URI>`).
  - `ApplicationPluginAction#execute`: `javaApplication.getApplicationName() + "-boot"`
    → `getApplicationName().get() + "-boot"`.
- Cat-C (Groovy DSL operator mutations) rewritten across `core/**/build.gradle`,
  `module/**/build.gradle`, `integration-test/**/build.gradle`, and
  `loader/**/build.gradle`: `jvmArgs += "..."` → `jvmArgs.add("...")`,
  `options.compilerArgs << ...` → `options.compilerArgs.add(...)`, and
  `options.compilerArgs -= ['-Werror']` →
  `options.compilerArgs.set(options.compilerArgs.get() - ['-Werror'])`.

## Broken rewrites by `apply_migrations.py` that had to be reverted

The scanner's `[CONFIRMED]` marker is based on imports, not the actual receiver type at
the call site. Where the receiver was a non-migrated type but the property name
collided with a migrated one, `apply_migrations.py` applied an incorrect rewrite. The
following sites were reverted to their pre-migration form:

- `JavaConventions.java` line 291 — `Format.setEncoding("UTF-8")`: `Format` is the
  third-party `io.spring.javaformat.gradle.tasks.Format` class, not a Gradle-migrated
  type. Its `setEncoding(String)` method is unchanged.
- `JavaConventions.java` lines 372, 379 — `task.setSource(main.getResources())`: `task`
  is a `CheckAotFactories` / `CheckSpringFactories`, which extend the custom
  `CheckFactoriesFile` base class with its own `setSource(Object)` /
  `FileTree getSource()` pair; neither is lazy-migrated.
- `MavenPluginPlugin.java` lines 238, 290 — `task.setDestinationDir(...)`: `task` is a
  `Sync`. `Sync.setDestinationDir(File)` is inherited from `AbstractCopyTask` and is
  not in `migration-data.json`.

## Remaining CONFIRMED scan hits (judged non-applicable)

`scan_usages.py` still reports a handful of `[CONFIRMED]` hits after this pass. Each one
was walked through the receiver-type ladder in `tasks/06-migrate-build-scripts.md` and
determined to be a false positive where the actual receiver is not a migrated type:

- `JavaConventions.java` line 291 — `Format.setEncoding("UTF-8")`: see reverts above.
- `JavaConventions.java` line 361 — `task.setClasspath(classpath)`: `task` is
  `CheckClasspathForProhibitedDependencies`, a custom `DefaultTask` with its own
  `setClasspath(Configuration)`.
- `JavaConventions.java` lines 372, 373, 379, 380 — `task.setSource(...)` /
  `task.setClasspath(...)`: receivers are `CheckAotFactories` / `CheckSpringFactories`
  (custom `CheckFactoriesFile` subclasses).
- `JavaConventions.java` line 366 — `javaPluginExtension.getSourceSets()`:
  `JavaPluginExtension.getSourceSets()` returns `SourceSetContainer` and is not
  migrated; the collision is with `CodeQualityExtension.sourceSets`.
- `JavaPluginAction.java` line 362 —
  `compile.getOptions().getAnnotationProcessorPath().getFiles()`: `annotationProcessorPath`
  is now a `ConfigurableFileCollection`, which still exposes `.getFiles()`, so the
  call site compiles unchanged.
- `BootRun.java` line 65 — `getClasspath().getFiles()`: `getClasspath()` now returns
  `ConfigurableFileCollection`, and `.getFiles()` is inherited from `FileCollection`.
- `MavenPluginPlugin.java` lines 183, 238, 290 — `task.setDestinationDir(...)` on
  `Sync`: not a Gradle-migrated setter (see reverts above).
- `ConsumableContentContribution.java` line 104 — `getProject().getVersion()`:
  `Project.getVersion()` returns `Object` and is not migrated; the collision is with
  `MavenPublication.version`.
- `ApplicationPluginAction.java` lines 57, 76 — `JavaApplication.getApplicationName()` /
  `getApplicationDefaultJvmArgs()`: the first site was migrated with `.get()`; the
  second is passed directly to `Property.convention(Provider<T>)`, which accepts the
  new lazy return type.

## Expected follow-up in tasks 07 and 08

The bulk of the `[unconfirmed]` Cat-B scanner hits are property-name collisions on
non-migrated receiver types (`Configuration.getName()`, `Project.getConfigurations()`,
`SourceSet.getOutput()`, `Task.getName()`, `DependencyResolveDetails.getVersion()`,
`Project.getVersion()`, etc.). These do not produce compile errors under Gradle 10 and
were intentionally not rewritten.

Any additional Cat-B sites that do produce compile errors once the build runs (`.get()`
missing when the old plain type is used in arithmetic, string concatenation, or a
method that does not accept `Provider<T>`) will be fixed in tasks 07 and 08 using the
compiler's error output.
