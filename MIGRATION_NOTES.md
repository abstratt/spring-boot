# Migration Notes

Deferred hits logged by `apply_migrations.py`. Most entries were already handled by
the previous agent: code was migrated with `.get()` calls added to lazy Property
getters, and remaining entries were identified as false positives
(Project API, Configuration, SourceSet, Dependency — none of which are lazy-migrated).

## Processed summary

- **Real rewrites applied**: `getProperties()` → `getProperties().get()` in
  `SpringBootExtension.java`; `getJsonOutput()` → `getJsonOutput().get()` in
  `CyclonedxPluginAction.java`; `getPreserveFileTimestamps()` → `.get()` and
  `getMetadataCharset()` → `.get()` in `BootArchiveSupport.java`.
- **Already fixed by prior agent**: `getSourceSets().get()`,
  `getCompilerArgs().get()`, `getAnnotationProcessorPath().get()`,
  `getClasspath().get()`, `getOutputFile().get()`, `getVersion().get()`
  across dozens of files in `build-plugin/` and `buildSrc/`.
- **False positives skipped**: `IvyArtifact.name`, `Project.*`, `Configuration.*`,
  `Dependency.*`, `SourceSet.*`, `SourceDirectorySet.*`, custom type getters
  — none of these types are lazy-migrated so they need no changes.

## Remaining items

All deferred entries have been processed (fixed or identified as false positives).
No further changes are required for task 07/08.
