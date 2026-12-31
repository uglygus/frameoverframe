#!/usr/bin/env python3

"""
Thin a sequence by selecting every nth file in filename order.

For example, thin("frames", every=2) copies frame01.jpg and frame03.jpg
from a directory containing frame01.jpg through frame04.jpg. The copies
keep their names and go into a timestamped sibling directory by default.
"""
import logging
import os
import shutil
from datetime import datetime

import frameoverframe.utils as utils

log = logging.getLogger("frameoverframe")


def thin_shape():
    pass


def thin(src_dir, every, dst_dir=None, inplace=False):
    """
    Select files from one source directory without recursing into subdirectories.

    Sort files by name and keep the first file of each group of `every` files.
    By default, copy the selected frames to an existing dst_dir or create
    a timestamped directory next to src_dir. With inplace=True, supply a
    different dst_dir to move the selected frames. Omitting it uses src_dir
    itself. Unselected frames stay in place.

    The extension check removes .DS_Store and Thumbs.db from src_dir and
    rejects a mixture of file extensions.
    """

    log.debug(f"thin() {src_dir=}, {dst_dir=}, {inplace=}")

    #    src_dirs.sort()

    #    for one_src_dir in src_dirs:
    utils.test_one_extension(src_dir)

    file_list = []

    # collect only the files we want - could check file type or extensions here
    # for one_src_dir in src_dirs:
    for f in os.listdir(src_dir):
        if f == ".DS_Store":
            continue
        if os.path.isfile(os.path.join(src_dir, f)):
            file_list.append(os.path.join(src_dir, f))

    file_list.sort()
    log.debug(f"SORTED:   {file_list=}")

    files_orig = len(file_list)

    # Create destination directory as required
    if dst_dir is None:

        if inplace:
            dst_dir = src_dir
        else:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            thinned_dir_name = "{0}_{1}_{2}".format(os.path.basename(src_dir), "thinned", timestamp)
            dst_dir = os.path.join(os.path.dirname(src_dir), thinned_dir_name)
            if not os.path.exists(dst_dir):
                os.makedirs(dst_dir)

    log.debug(f"BEFORE:   {file_list=}")

    file_list = file_list[::every]

    log.debug(f"AFTER:    {file_list=}")

    file_name, ext = os.path.splitext(file_list[0])
    name_part, num_part = utils.split_name_number(file_name)

    files_moved = 0
    for f in file_list:
        src_dir, src_name = os.path.split(f)

        dst_name = src_name

        src = os.path.join(src_dir, src_name)
        dst = os.path.join(dst_dir, dst_name)

        if inplace:
            log.debug(f"moving file: {src} -> {dst}")
            shutil.move(src, dst)
        else:
            log.debug(f"copying file: {src} -> {dst}")
            shutil.copy2(src, dst)
        files_moved += 1

    log.info(f"Original files: {files_orig}")
    log.info(f"Moved files: {files_moved}")
    log.info(f"Destination: {dst_dir}")
