#
# Copyright (c) 2020~2999 - Cologler <skyoflw@gmail.com>
# ----------
# remove empty directories
# ----------

import os
import sys
from contextlib import suppress

assert sys.getdefaultencoding() == 'utf-8', 'encoding utf-8 is required.'

NT_CACHE_FILES = {
    'Thumbs.db'
}

CACHE_FILES = NT_CACHE_FILES

type Item = tuple[str, str]

def _listdir(path: str) -> list[Item]:
    return [(name, os.path.join(path, name)) for name in os.listdir(path)]

def _try_remove_file(path: str):
    with suppress(PermissionError):
        with suppress(FileNotFoundError):
            os.remove(path)
            print(f'removed {path}')
        return True
    return False

def try_remove_empty_directory(root: str, include_self: bool):
    '''
    try remove empty directory.
    '''

    # Syncthing requires this marker even when its directory is empty.
    if os.path.basename(os.path.abspath(root)) == '.stfolder':
        return False

    with suppress(PermissionError): # raise when call os.listdir(...)
        try:
            items = _listdir(root)
        except FileNotFoundError:
            return True

        has_linked = False
        dirs_items: list[Item] = []
        files_items: list[Item] = []
        for item in items:
            if os.path.islink(item[1]) or os.path.isjunction(item[1]):
                has_linked = True
            elif os.path.isfile(item[1]):
                files_items.append(item)
            elif os.path.isdir(item[1]):
                dirs_items.append(item)

        # clean child before any return
        if sum(int(not try_remove_empty_directory(x[1], True)) for x in dirs_items):
            return False

        if has_linked:
            return False # deny if any linked nodes exists.

        if files_items:
            files_names = {x[0] for x in files_items}
            if (CACHE_FILES & files_names) != files_names: # all files are cache files
                return False

            if sum(int(not _try_remove_file(x[1])) for x in files_items):
                return False

        if include_self and not os.listdir(root):
            try:
                with suppress(FileNotFoundError):
                    os.rmdir(root)
                    print(f'removed {root}')
                return True
            except OSError as e:
                print(f'removing {root} catch {e}')

    return False

def main(argv=None):
    if argv is None:
        argv = sys.argv

    args = argv[1:]

    if not args or args[0].lower() in ('--help', '-h', '-?'):
        # print help
        print(f'usage: {argv[0]} <directory>')

    elif len(args) > 1:
        # print error
        print('error: too many arguments.')
        return 1

    else:
        try_remove_empty_directory(args[0], False)

if __name__ == '__main__':
    sys.exit(main(sys.argv))
