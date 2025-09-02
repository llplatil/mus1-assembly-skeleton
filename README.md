# mus1-assembly-skeleton

Minimal skeleton assembly plugin for MUS1, packaged as an external plugin.

Install (dev):

```bash
pip install -e /path/to/mus1-assembly-skeleton
```

Entry point:

```toml
[project.entry-points."mus1.plugins"]
AssemblySkeleton = "mus1_assembly_skeleton.assembly:AssemblySkeleton"
```

Use via CLI:

```bash
mus1 project import-supported-3rdparty /path/to/project --list
```


