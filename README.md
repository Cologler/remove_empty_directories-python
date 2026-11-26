# remove-empty-directories

Recursively removes empty directories. A directory containing only Windows
`Thumbs.db` cache files is treated as empty, while linked entries found during
traversal are left untouched. Syncthing's `.stfolder` directories are preserved
even when empty because Syncthing requires them as folder markers.

## Installation

``` shell
uv tool install git+https://github.com/Cologler/remove_empty_directories-python
```
